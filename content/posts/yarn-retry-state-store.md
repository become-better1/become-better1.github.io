> 本文介绍自定义 YARN 补丁中的 retryStateStore 命令，并非原生 Hadoop 通用命令。客户端与 RM 都需要包含本次改动。当前验证以 MemoryRMStateStore 故障注入和回归测试为主，尚未完成真实 ZooKeeper 集群故障验证。

本文源码基于 **Hadoop 3.6.0-SNAPSHOT**，基线提交为 `40433c51b48`。两次本地提交分别为 `8a8af1745ad`（CLI、RPC、权限与事件入口）和 `697ed7c94a1`（失败保存记录与恢复实现）。下文以第二次提交为准。补丁尚未提交上游，公开代码链接待补充。

## 1. 本次改动解决什么问题

在 **RM 进程持续运行、非 HA、未开启 fail-fast** 的条件下，StateStore 长时间不可用，终态保存操作重试耗尽后返回异常。由于没有发送保存成功事件，App 或 Attempt 可能留在 `FINAL_SAVING`，正常结束流程无法继续。

此前讨论过的方案是：在异常中间状态处理 `KILL`，让状态回流到 `RUNNING`，然后复用正常 Kill 流程，最终统一清理为 `KILLED`。旧补丁本次未提供，具体事件重投递、字段覆盖等细节未核实。

新方案：**保留原始终止意图与待保存数据，人工触发失败保存操作重试，真正保存成功后继续原状态机。** 不回退 `RUNNING`，不伪造保存成功事件，也不统一改成 `KILLED`。

```text
原始结束/失败/Kill 事件
→ 进入 FINAL_SAVING，提交终态保存
→ 保存明确失败：保留该操作
→ 运维执行 retryStateStore
→ 重试原保存数据
→ 保存成功：发送原来的保存完成事件
→ 原状态机执行原有后续转换
```

以上为根据源码重建的流程示意。

## 2. App 与 Attempt 是两层状态机

| 对象 | 类 | 含义 |
| --- | --- | --- |
| Application | RMAppImpl | 一次应用提交的完整生命周期 |
| ApplicationAttempt | RMAppAttemptImpl | 应用的一次 AM 运行尝试 |

一个 App 可以启动多个 Attempt。Attempt `FAILED` 不意味着 App 必须 `FAILED`，App 仍可能允许下一次尝试。

状态名纠正：本次源码中是 `FINAL_SAVING` 和 `FINISHING`，不存在讨论中曾写到的 `FINISHING-SAVING`。

### 2.1 正常注销：最终 FINISHED

以下以普通、由 YARN 管理 AM 的应用为主，Unmanaged AM 有跳过 FINISHING 的特殊路径。

```text
Attempt：
RUNNING
  -- UNREGISTERED --> FINAL_SAVING
  -- ATTEMPT_UPDATE_SAVED --> FINISHING
  -- AM容器 CONTAINER_FINISHED 或 EXPIRE --> FINISHED

App：
RUNNING
  -- ATTEMPT_UNREGISTERED --> FINAL_SAVING
  -- APP_UPDATE_SAVED --> FINISHING
  -- ATTEMPT_FINISHED --> FINISHED
```

AM 注销时，Attempt 提交自身保存，同时通知 App 开始保存；两层异步推进。不是等 Attempt 完整结束后，App 才保存。

**内存下一步状态与持久化状态可能不同**：正常结束时，内存下一步可能是 `FINISHING`，但写入 StateStore 的状态已经是 `FINISHED`。不能直接把 `targetedFinalState` 当作要写入的数据。

保存期间先收到 AM 容器退出或 Attempt 完成事件，原实现会调整待执行的后续转换；保存成功后可能直接到 `FINISHED`。

`FINISHED` 是生命周期状态；业务成功与否还要看 `FinalApplicationStatus`。例如 AM 主动注销并上报 FAILED，可以表现为 App `FINISHED`、最终业务结果 `FAILED`。

### 2.2 用户 Kill：最终 KILLED

```text
App：RUNNING -- KILL --> KILLING
                         │ 向当前Attempt发送KILL
Attempt：RUNNING -- KILL --> FINAL_SAVING
        -- ATTEMPT_UPDATE_SAVED --> KILLED
                         │ 通知App：ATTEMPT_KILLED
App：KILLING --> FINAL_SAVING -- APP_UPDATE_SAVED --> KILLED
```

App 有 `KILLING` 状态，Attempt 的这条正常 Kill 路线没有 `KILLING`。

### 2.3 Attempt 失败：不一定导致 App 失败

```text
Attempt：RUNNING
  -- FAIL / EXPIRE / AM容器异常退出 --> FINAL_SAVING
  -- ATTEMPT_UPDATE_SAVED --> FAILED
  → 通知App：ATTEMPT_FAILED

App 收到 ATTEMPT_FAILED：
  还允许重试 → ACCEPTED → 创建并启动新Attempt → RUNNING
  不再重试   → FINAL_SAVING -- APP_UPDATE_SAVED --> FAILED
```

普通任务容器退出，不应直接等同于 AM 容器异常导致 Attempt 失败。具体失败计数还受到失败原因、最大尝试次数和有效时间窗口等因素影响。

## 3. 保存失败时，究竟卡在哪一层

以下假设保存已重试耗尽，RM 没有退出或切换：

| 场景 | App 状态 | 当前 Attempt 状态 |
| --- | --- | --- |
| AM 正常注销，两层保存都失败 | FINAL_SAVING | FINAL_SAVING |
| 正常结束，App 保存失败，Attempt 已保存 | FINAL_SAVING | FINISHING，之后可能 FINISHED |
| 正常结束，App 已保存，Attempt 保存失败 | FINISHING | FINAL_SAVING |
| 用户 Kill，Attempt 保存失败 | KILLING | FINAL_SAVING |
| 用户 Kill，Attempt 已保存，App 保存失败 | FINAL_SAVING | KILLED |
| Attempt 运行失败，但失败状态未保存成功 | RUNNING | FINAL_SAVING |
| Attempt 已 FAILED，不再重试，但 App 保存失败 | FINAL_SAVING | FAILED |

仅 ZK 异常但还没触发相关状态保存时，两层也可能暂时保持 RUNNING。

### Flink HA 与 RM StateStore 的区别

- 只有 Flink HA 的 ZK 受影响、RM StateStore 正常：如果最终导致 AM 异常退出，YARN 可以保存 Attempt FAILED，再判断重试还是应用失败。
- 两者同时受故障影响：Attempt 的 FAILED 也保存不了，典型组合是 App RUNNING、Attempt FINAL_SAVING。此时还没有向 App 发出 ATTEMPT_FAILED，尚未进入 App 重试次数判断。
- Flink AM 主动注销并上报业务失败，则走注销路径，不能机械地套用 AM 崩溃路线。

## 4. 两类重试次数，不能混淆

| 机制 | 含义 |
| --- | --- |
| ZK 操作重试次数 | 一笔持久化操作遇到连接等问题时重试多少次 |
| App 最大 Attempt 次数 | AM 运行失败后，应用还能启动多少次尝试 |

本地源码中的旧参数及通用参数映射：

| 旧参数 | 映射后的通用参数 | 默认值 |
| --- | --- | --- |
| yarn.resourcemanager.zk-num-retries | hadoop.zk.num-retries | 1000 |
| yarn.resourcemanager.zk-retry-interval-ms | hadoop.zk.retry-interval-ms | 1000 毫秒 |

`ZKCuratorManager` 使用 `RetryNTimes(numRetries, zkRetryInterval)`。这是 ZK 操作重试策略，不只是建立连接的重试。

`yarn.resourcemanager.zk-timeout-ms` 是另一项配置，在相关实现中用于 session timeout；不能与重试间隔混用，也不能仅凭 session 已过期就断定没有旧回调。次数乘间隔也不是故障返回时间的精确上限。

## 5. 为什么升级旧方案

| 旧方案需要处理的问题 | 新方案的处理方式 |
| --- | --- |
| 回到 RUNNING 后还需要新的 KILL 事件 | 不回流；重新提交原保存操作 |
| App 的 Attempt 已 FAILED，忽略后续 KILL | 继续 App 原来的失败保存，不依赖已终止 Attempt 再发 Killed |
| 正常完成、失败都被改成 KILLED | 保留原数据及原始状态机转换 |
| 判断 ZK 可连接后仍可能立刻断开 | 不把连接检查当成功证明，以真实保存结果为准 |
| 旧操作仍在重试时重复发起保存 | 只记录已明确返回失败的操作，重试在同一 Store 队列中串行执行 |
| 重复命令重复执行收尾逻辑 | 保存成功后移除失败记录；后续命令找不到该失败操作，不重放 |

新方案继续使用 App／Attempt 已保存的 `transitionTodo`、`targetedFinalState`、`eventCausingFinalSaving` 等原有上下文。不是直接设置终态，也不是重新猜测应该走哪条分支。

## 6. 命令与完整调用链

```bash
yarn application -retryStateStore application_xxx
```

```text
ApplicationCLI
→ YarnClientImpl.retryApplicationStateStore
→ ApplicationClientProtocol / protobuf RPC
→ ClientRMService：校验 ApplicationId 和 MODIFY_APP 权限
→ RMAppEvent(RETRY_STATE_STORE)
→ RMAppImpl.RetryStateStoreTransition
→ RMStateStore.retryFailedApplicationUpdates(appId)
→ 入队 RMStateStoreRetryAppEvent(RETRY_APP_UPDATES)
→ RetryAppUpdatesTransition
→ 重试该App失败的Attempt终态保存，再重试失败的App终态保存
→ 成功后发送 ATTEMPT_UPDATE_SAVED / APP_UPDATE_SAVED
→ 原状态机继续推进
```

命令返回只表示**异步请求已提交**，不表示 ZK 已恢复或应用已经结束。应结合状态查询及 RM 日志观察结果。客户端与 RM 都需要运行包含本次改动的版本；Router 转发未实现。

## 7. StateStore 实现细节

### 7.1 缓存什么

RMStateStore 增加两个仅存内存的 Map：

```java
Map<ApplicationId, RMStateUpdateAppEvent> failedAppUpdates;
Map<ApplicationAttemptId, RMStateUpdateAppAttemptEvent> failedAttemptUpdates;
```

- App：只保留终态 FINISHED／FAILED／KILLED、需要通知 App、且没有同步结果 Future 的失败更新。
- Attempt：只保留终态 FINISHED／FAILED／KILLED 的失败更新。
- 不覆盖新建 App／Attempt 保存、普通元数据更新、令牌、删除等所有 StateStore 操作的恢复。
- 在已有异常处理路径记录失败，原来的故障通知行为保留。

缓存的是原保存事件及其数据，不重新用当前状态构造终态。因此可以保留诊断信息、最终业务结果等字段，也避免混淆内存 FINISHING 与落盘 FINISHED。

### 7.2 如何重试

重试事件进入原 StateStore 队列，使用已有写锁和状态机执行，复用 `UpdateAppAttemptTransition` 和 `UpdateAppTransition`。

```text
遍历快照：找出属于指定App的失败Attempt更新
→ 重试Attempt更新
→ 再查找并重试该App的失败更新
```

成功时删除对应失败记录并发送正常成功回调；再次失败时保留记录，仍不发送成功回调，之后可再次执行命令。成功删除 App／Attempt 时也清理对应失败记录。

这里的“先 Attempt 后 App”指已记录的失败操作；Attempt 回调可能异步触发新的 App 保存。如果这笔新保存又失败，可再次执行命令。不是承诺一次命令会等到所有后续流程结束。

### 7.3 并发与重复调用

- 原保存仍在执行时，没有对应失败记录，不复制一份在途保存。
- 重试请求与保存操作走同一 Store 队列；执行时重新查看失败记录。
- 保存成功后移除记录，排在后面的重复命令不会重放已成功操作。
- 数据已经写入但响应丢失时，允许再次执行原更新，等真正成功返回后再发回调；已用 MemoryRMStateStore 故障注入覆盖此场景，真实 ZK 仍需验证。

## 8. 验证结果

2026-12-03 的隔离构建记录中，下列测试全部通过，总计 **66 项**：

| 测试类 | 数量 | 验证重点 |
| --- | --- | --- |
| TestApplicationStateStoreRecovery | 8 | 实际 App／Attempt 状态推进与保存失败注入 |
| TestRetryApplicationStateStore | 3 | 权限、事件投递、PB 数据转换及状态拓扑 |
| TestYarnCLI 的两个指定测试 | 2 | 命令解析、帮助文本与缺失参数 |
| TestRMAppTransitions | 52 | 现有 App 状态机回归 |
| TestMemoryRMStateStore | 1 | 现有内存 StateStore 回归 |

8 项恢复测试分别覆盖：

1. Kill：Attempt 保存失败，恢复后 App 保存又失败，最终到 KILLED；重复命令不增加成功保存次数。
2. Attempt 失败且次数耗尽：两层恢复后 App FAILED。
3. Attempt 失败但仍能重试：App ACCEPTED 并创建第二次 Attempt。
4. 正常完成：两层保存失败，含写入成功后响应丢失，恢复后 FINISHED。
5. 健康 RUNNING 应用收到命令：没有失败操作，不改状态、不增加写入。
6. 保存仍在执行时多次发命令：不重放已经成功的在途保存。
7. fail-fast、HA、FENCED 条件：不执行手动重试；测试中的配置切换用于验证守卫，并非完整 HA 集群验证。
8. 业务 FAILED 的主动注销，且容器提前退出：App 生命周期 FINISHED，FinalApplicationStatus 仍是 FAILED，诊断信息保留。

“66 项通过”为 2026-12-03 本地验证记录所记载的当次结果，本文不提供完整测试日志，也不代表真实 ZooKeeper 集群验证。

## 9. 明确边界与后续验证

当前支持：

- RM 持续运行，尚未重启。
- 非 HA，关闭 fail-fast，StateStore 未进入 FENCED。
- 本次实现已记录的终态更新失败。
- 人工触发，不自动周期重试。

尚未覆盖或不在本次范围：

- RM 重启后恢复内存失败记录；当前实现不覆盖。
- HA 切换、接管或绕过 fencing。
- 新建 App／Attempt 等其他保存操作的恢复。
- Router／Federation 对新命令的转发。
- 真实 ZooKeeper 集群故障、长时间断连、session 变化和实际 ZK 写入幂等场景验证。
- 生产部署、压测与线上效果指标。

建议后续真实环境按“正常完成、用户Kill、AM异常失败”分别断开 ZK，等待操作真正失败，恢复 ZK 后执行命令，核对日志、App／Attempt 状态、ZK 中记录和资源清理情况。

