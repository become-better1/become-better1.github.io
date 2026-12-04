> 本文由 2021-10-20 的 CSDN 笔记整理，2026-12-04 校订。为避免将不同年代的锁和队列实现混在一起，下文明确以 Apache Hadoop `rel/release-2.8.0` 为源码阅读基线；不将这些内部实现直接推广到当前所有版本。文中讨论的是已有社区机制，不是作者新增的补丁。

## 1. 为什么关注全量块汇报

DataNode 需要让 NameNode 知道自己保存了哪些块副本。全量块汇报（Full Block Report，FBR）提供一个存储上的块清单；增量块汇报则反映收到、删除等块变化。心跳还承担节点状态、容量和命令交互等职责。

大规模集群中，多个 DataNode 集中发送较大的 FBR，可能给 NameNode 的 RPC、块元数据处理与锁竞争带来压力。如果观察到增量汇报处理延迟或文件关闭变慢，FBR 是值得检查的一条线索，但不能只凭现象就断定根因。

优化需要分别回答两个问题：一笔报告是否过大，以及同时进来的报告是否过多。

## 2. 从 DataNode 到 NameNode 的处理链

```text
DataNode
  BPServiceActor.offerService
    ├─ 通过心跳申请全量汇报 lease
    └─ blockReport：生成存储报告并发起 RPC
           ↓
NameNodeRpcServer.blockReport
  遍历 StorageBlockReport
    → BlockManager.runBlockOp
    → BlockManager.processReport
           ↓
NameNode 更新块与存储节点的关系
           ↓
可选的 DatanodeCommand 返回客户端处理
```

DataNode 的 `BPServiceActor` 面向一个具体的 NameNode 地址。它不只是发送心跳，也参与块汇报与返回命令的处理。关于这层线程关系，可以先看 [DataNode 启动分析](/posts/hdfs-datanode-startup/)。

在 2.8.0 的 NameNode 端，`runBlockOp` 把操作包装成 FutureTask 入队，并等待执行结果。`BlockReportProcessingThread` 从队列取任务，在 NameNode 写锁下批量执行；该基线还设置了批次锁持有时间的检查。因而 RPC 已收到、任务已入队和元数据已处理完成是三个不同的观察点。旧笔记省略了锁持有时间检查，迁移版不再照搬那段不完整代码，也不将这一锁模型推广到所有版本。

## 3. processReport 在比较什么

普通周期性报告会将上报清单与 NameNode 内存记录进行比较，形成待处理集合。理解集合用途比逐行复述循环更有帮助：

| 集合 | 要解决的问题 |
| --- | --- |
| `toAdd` | 需要补入 NameNode 块位置记录的副本 |
| `toRemove` | 内存中有关联、但本次清单未报告的副本 |
| `toInvalidate` | 需要安排失效处理的上报副本 |
| `toCorrupt` | 元信息检查发现异常、需要标记损坏的副本 |
| `toUC` | 需要按正在构建状态处理的副本 |

具体归类还受块状态、generation stamp 等判断影响。不能仅以“时间戳和长度相同”概括所有 `toAdd` 分支。首次报告与正常周期性报告也应分别阅读。

## 4. 优化一：按 Storage 拆分报告

[HDFS-5153](https://issues.apache.org/jira/browse/HDFS-5153) 的方向是按存储拆分 FBR。在本文基线的 `BPServiceActor.blockReport` 中：

```text
totalBlockCount < blockReportSplitThreshold
  → 所有 StorageBlockReport 使用一次 RPC
否则
  → 每个 StorageBlockReport 单独发送一次 RPC
```

`BlockReportContext` 携带同一次逻辑汇报的上下文，例如总 RPC 数、当前 RPC 序号、report ID 和 lease ID，使接收方能够理解拆分报告。

这里拆的是存储报告，并不意味着每个 Storage 内任意数量的块都会继续切成固定大小的块批次。单个存储本身很大时，也不能仅凭“已启用拆分”判断单次处理压力已经消失。

## 5. 优化二：通过心跳申请汇报资格

[HDFS-7923](https://issues.apache.org/jira/browse/HDFS-7923) 通过心跳申请全量汇报许可，修复版本列有 2.8.0 和 3.0.0-alpha1。

普通路径中，DataNode 到了汇报时机且没有 lease 时，通过心跳请求资格；NameNode 返回非零 lease ID 后，DataNode 再沿相应路径发送 FBR。未获许可时，普通周期性汇报继续等待。强制汇报等特殊分支需要单独看，不能表述为任何 FBR 都必须先取得同样的许可。

这与按 Storage 拆分处于不同层次：

| 机制 | 主要控制对象 |
| --- | --- |
| 按 Storage 拆分 | 单次 RPC 携带的报告规模 |
| FBR lease | 普通汇报请求进入系统的节奏 |

二者都不会减少最终需要核对的块总量，也不保证某种固定比例的性能提升。

## 6. 修正一个容易误读的返回命令

旧笔记将全量汇报的 action 直接写成 `DNA_FINALIZE`，这一表述不准确。

2.8.0 的 `NameNodeRpcServer.blockReport` 只在升级已 finalized、当前没有 rolling upgrade、NameNode 不是 Standby 且存储新鲜度等条件满足时返回 `FinalizeCommand`；条件不满足时也可以返回 `null`。

因此，`FinalizeCommand` 是特定条件下的返回命令，不是“FBR 成功”的统一确认值，更不能解释成每次报告都会执行升级清理。

## 7. 排查时留下哪些证据

- DataNode 侧：报告块数、存储数、RPC 次数、生成耗时和 RPC／NameNode 处理耗时。
- NameNode 侧：对应时间段的 RPC 延迟、块操作队列和锁等待情况。
- 时间线：是否与大量节点启动、集中首次汇报或周期性报告重叠。
- 版本与配置：实际发布分支、拆分阈值和 lease 相关配置。

先核对报告是否集中、单笔规模是否异常，再讨论调整。本文是源码整理，没有新增压测，也不将社区优化描述为个人线上收益。

## 参考源码

- [BPServiceActor.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/datanode/BPServiceActor.java)
- [NameNodeRpcServer.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/namenode/NameNodeRpcServer.java)
- [BlockManager.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/blockmanagement/BlockManager.java)
