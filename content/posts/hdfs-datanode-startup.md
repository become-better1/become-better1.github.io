> 本文由 2021-11-12 的 CSDN 笔记整理，2026-12-04 校订。下文以 Apache Hadoop `rel/release-2.8.0` 为阅读基线，重点解释启动阶段的职责分工，而不是覆盖安全启动、所有存储恢复分支或新版本的全部差异。

## 1. 启动不是一个 main 方法就结束

阅读 DataNode 启动代码时，最容易混在一起的是对象初始化、后台服务启动以及向 NameNode 注册。可以先建立以下调用骨架：

```text
DataNode.main
  → secureMain
      → createDataNode
          → instantiateDataNode
              → 解析配置、安全身份与存储位置
              → makeInstance
              → DataNode 初始化 / startDataNode
          → runDatanodeDaemon
      → join
```

这是一张阅读导航图，省略了构造器和若干辅助调用。`secureMain` 负责启动入口与异常处理；`createDataNode` 先创建实例，再启动服务；`join` 用于等待后台服务，不是启动后顺序处理所有业务的循环。

## 2. instantiateDataNode：配置如何进入对象

在本文基线中，实例化入口会准备 `HdfsConfiguration`、解析通用参数、取得存储目录，并处理用户身份相关配置，再进入 `makeInstance`。

因此，“进程能运行”与“所有磁盘和身份配置正确”并不等价。启动早期就可能因为目录不可用、安全参数不匹配或初始化失败而退出；排查需要从最早的异常链开始，而不是只看最终服务启动失败提示。

`startDataNode` 的职责更接近实例内部初始化：准备数据存储、配置各类服务、创建 BlockPoolManager 等对象。具体恢复路径受本地存储状态及 NameNode 返回的命名空间信息影响，不宜把所有恢复步骤都压缩成“启动时扫描一次磁盘”。

## 3. 三层关系：Manager、Service 与 Actor

```text
一个 DataNode
└─ 一个 BlockPoolManager
   ├─ BPOfferService：面向某个 nameservice / block pool
   │  ├─ BPServiceActor → NameNode 地址 A
   │  └─ BPServiceActor → NameNode 地址 B
   └─ 其他 nameservice 对应的 BPOfferService …
```

| 对象 | 关注点 |
| --- | --- |
| `BlockPoolManager` | 管理 DataNode 对应的多个 BPOfferService |
| `BPOfferService` | 协调一个命名服务下与 NameNode 的交互 |
| `BPServiceActor` | 与一个具体 NameNode 地址握手、注册并进行周期性交互 |

HA 场景下可以有面向多个 NameNode 地址的 Actor，不能将 Actor 简化成“只连接当前 Active 的线程”。NameNode 的角色变化，也不等于必须重建整个 DataNode 进程。

## 4. runDatanodeDaemon：把服务跑起来

2.8.0 中，这个方法的主要顺序是：

```text
blockPoolManager.startAll()
→ 启动 DataXceiverServer
→ 按配置启动本地数据传输服务
→ 启动 IPC Server
→ 启动插件
```

这些动作启动的是不同职责的后台组件：与 NameNode 的交互、客户端／节点间数据传输，以及管理 RPC，不能把它们统称为一个心跳线程。

版本差异值得单独标注：本次同时查看的 3.6.0-SNAPSHOT 基线中，`runDatanodeDaemon` 已先检查 block pool 服务是否启动，而不是仍在相同位置调用 `startAll`。因此这里保留明确的 2.8.0 基线，避免用旧图解释新代码。

## 5. BPServiceActor：先握手注册，再进入日常交互

Actor 的生命周期需要关注三个阶段：

1. 连接 NameNode，取得命名空间等信息并完成相关检查。
2. 进行 DataNode 注册，处理返回信息。
3. 进入服务循环，安排心跳、增量／全量块汇报等工作，并处理返回命令。

这几步存在重试和重新注册路径，不是启动后永远只执行一次的直线流程。看到 `RegisterCommand` 时，也应结合 Actor 日志判断是否正在重新注册。

全量块汇报会受到调度时机和 lease 等机制影响；启动后已经打印了某一条心跳日志，并不等于所有存储的首次 FBR 已完整处理。相关机制见 [全量块汇报与限流](/posts/hdfs-full-block-report/)。

## 6. 用启动阶段组织排查

| 现象 | 优先检查的阶段 |
| --- | --- |
| 启动早期即退出 | 参数解析、身份配置、目录与初始化异常 |
| 进程存在，NameNode 看不到节点 | Actor 是否运行，连接、握手与注册是否成功 |
| 节点存在，但块位置未按预期出现 | block pool 初始化、首次报告及 NameNode 处理结果 |
| 数据传输失败但心跳存在 | 数据传输服务、端口与对应异常日志 |

这张表给的是检查方向，不是现象到唯一根因的映射。实际定位还应关联 DataNode 和 NameNode 两侧同一时间段的日志。

本文未新增启动实验。相较原笔记，整理版缩减了大段代码，保留启动骨架和线程职责，并将具体时序绑定到固定版本。

## 参考源码

- [DataNode.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/datanode/DataNode.java)
- [BlockPoolManager.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/datanode/BlockPoolManager.java)
- [BPOfferService.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/datanode/BPOfferService.java)
- [BPServiceActor.java，2.8.0](https://github.com/apache/hadoop/blob/rel/release-2.8.0/hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/server/datanode/BPServiceActor.java)
