> 本文由 2025-09-02 的 CSDN《Ceph PG scrub 流程》整理，2026-12-04 校订。源码说明锚定原文提供的 Ceph 提交 `38057ce2c14ca9a6b81617399480510fb0eae951`，不把它直接等同于某个现场安装版本。本文讨论主 PG 正常 scrub 主线，省略部分取消、抢占和异常分支。

## 1. 从命令到状态机

原笔记沿着手工触发 scrub 的路径，追踪 mgr 发出的 `MOSDScrub2` 消息、OSD 处理入口及后续事件队列。这里首先要区分两层：命令被接收／入队，以及 scrub 真正开始并完成。

命令入口能返回，不能单独证明已经拿到副本资源，更不能证明所有对象都已校验完成。排查时仍要向后观察 PG 状态、资源预约以及收集校验结果的过程。

在源码阅读中，`PgScrubber` 承接具体动作，`ScrubMachine` 使用状态和事件组织推进。可以先读 `scrub_machine.h` 的状态声明，再回到 `scrub_machine.cc` 看事件处理，最后到 `pg_scrubber.cc` 跟踪实际动作。

## 2. 正常主线的阅读导航

```text
PrimaryIdle
  → ReservingReplicas
  → ActiveScrubbing 内的分块处理
      → PendingTimer / NewChunk
      → WaitPushes → WaitLastUpdate
      → BuildMap → WaitReplicas
      → WaitDigestUpdate
          ├─ 还有范围：进入下一块处理
          └─ 本次完成：回到 PrimaryIdle
```

这张图按阅读需要压缩了中间事件，并非完整状态拓扑。发生抢占、区间变化或资源拒绝时，执行路径可以转向等待、重排或重置。

## 3. 资源预约：先确认副本愿意参与

原文重点跟踪了 `ReservingReplicas` 以及 `MOSDScrubReserve` 消息。主端发送预约请求，副本根据自身条件同意或拒绝；预约完成后，才继续执行路径。

阅读消息处理函数时，建议分别列出四种语义：

| 消息 | 要确认的事情 |
| --- | --- |
| REQUEST | 哪个主端正在向哪个副本申请资源 |
| GRANT | 哪个副本同意了，是否已收齐 |
| REJECT | 哪个副本拒绝，后续怎样退出或重排 |
| RELEASE | 本轮占用的预约资源是否被释放 |

不能看到一次 GRANT 就认为全部副本已经预约成功。对同一个 PG，也需要关联本轮的 epoch、nonce 等上下文，避免把不同轮次的消息接在一起解释。

## 4. 分块处理：等待条件要分开看

整理时修正了原清单中一处容易混淆的说明：`PendingTimer` 不应直接解释为“等待所有业务读写结束”。在指定提交中，它涉及 scrub 的休眠和重新排队；`WaitPushes`、`WaitLastUpdate` 等状态有各自的等待条件。

`NewChunk` 负责选取本轮处理范围，随后才进入构建本地校验信息和等待副本结果的过程。这里的 chunk 是 scrub 对象范围的批次，不能解释成一次检查多个 PG。

阅读时最好在纸上记三列：当前状态、等待的事件、事件由哪个组件发送。这样可以避免只看到状态名，就把不同阶段的“等待”归为同一个问题。

## 5. 结果齐了，仍有后续收尾

原文还跟踪了副本 ScrubMap 返回、主端比较以及摘要更新。对排障而言，应分别确认：

- 主端是否已经构建本地结果；
- 所需副本结果是否都已返回；
- 比较及摘要更新是否已完成；
- 本轮资源与状态是否已清理。

指定提交中的 `WaitReplicas` 不只是一个被动等待名字；它会在条件满足后驱动比较流程。`WaitDigestUpdate` 之后还可能处理下一块，所以“收到一批副本结果”也不等于整个 PG 已完成。

## 6. 版本和日志不能随意拼接

原文既包含源码，也包含对流程的文字归纳。迁移版将固定提交作为源码锚点，而将另一篇日志清单单独整理为 [Scrub 日志定位](/posts/ceph-scrub-log-guide/)。日志现场未记录完整 Ceph 版本，状态命名和源码只能用于对照，不能据此声称二者完全一致。

如果要在实际环境复现，应先保存 `ceph version`、PG 类型、相关配置和一次完整日志，再将每条日志映射到该版本源码。本文未新增 Ceph 集群实验。

## 源码与系列文章

- [scrub_machine.h：状态声明](https://github.com/ceph/ceph/blob/38057ce2c14ca9a6b81617399480510fb0eae951/src/osd/scrubber/scrub_machine.h)
- [scrub_machine.cc：状态事件处理](https://github.com/ceph/ceph/blob/38057ce2c14ca9a6b81617399480510fb0eae951/src/osd/scrubber/scrub_machine.cc)
- [pg_scrubber.cc：具体动作](https://github.com/ceph/ceph/blob/38057ce2c14ca9a6b81617399480510fb0eae951/src/osd/scrubber/pg_scrubber.cc)
- [一次正常 Scrub 的日志定位](/posts/ceph-scrub-log-guide/)
- [多个 PG 等待同一 OSD 的排查记录](/posts/ceph-deep-scrub-waiting/)
