> 本文由 2024-03-05 的 CSDN 笔记重新整理，2026-12-04 校订。讨论 MapReduce Task 的 Container 内存和 JVM 堆，不覆盖 ApplicationMaster 的内存推断。源码核对基线为 Hadoop `40433c51b48`（3.6.0-SNAPSHOT），历史功能背景见 MAPREDUCE-5785；其他发行版应核对自己的实现。

## 1. 两个参数为什么需要一起看

Map 或 Reduce Task 运行在 YARN Container 中。Container 的内存资源请求与 JVM 的最大堆是两个不同层次：

| 参数 | 表达的含义 |
| --- | --- |
| `mapreduce.map.memory.mb` | Map Task 请求的 Container 内存 |
| `mapreduce.reduce.memory.mb` | Reduce Task 请求的 Container 内存 |
| `mapreduce.map.java.opts` | Map Task JVM 启动参数，其中 `-Xmx` 指定最大堆 |
| `mapreduce.reduce.java.opts` | Reduce Task JVM 启动参数，其中 `-Xmx` 指定最大堆 |

例如 Container 配置为 4096 MB，而 `-Xmx` 为 2048 MB，不能简单说剩下的内存全部浪费：堆外内存、线程栈、JVM 自身和原生库也会使用内存。但这组配置是否合理，需要结合任务的堆内、堆外需求判断。

反过来，堆上限接近甚至超过 Container 内存也可能有问题，因为 JVM 进程的内存并不只有 Java 堆。是否被终止还与集群的资源隔离和内存检查机制有关。

## 2. 自动推断解决什么问题

[MAPREDUCE-5785](https://issues.apache.org/jira/browse/MAPREDUCE-5785) 引入了两种方向的推断：已知 Container 内存时补出 `-Xmx`；已知最大堆时推导 Container 内存。该问题标注的修复版本为 `3.0.0-alpha1`，不能据此认为所有 Hadoop 2.x 都具备同样行为。

在本次核对的源码中，比例参数为：

```text
mapreduce.job.heap.memory-mb.ratio = 0.8
```

令 `C` 为 Container 内存，`H` 为最大堆（均按代码使用的 MB 单位），`r` 为有效比例，则推导计算为：

```text
没有显式 -Xmx：H = ceil(C × r)
需要从堆推导 Container：C = ceil(H ÷ r)
```

公式计算的是堆大小，不能把整个 `java.opts` 字符串放在等式右侧。`java.opts` 还可能包含 GC、系统属性等其他选项。

## 3. 从源码看分支条件

入口是 `JobConf.getTaskJavaOpts(TaskType)` 和 `JobConf.getMemoryRequired(TaskType)`。

`getTaskJavaOpts` 先取得配置的 JVM 参数。没有 `-Xmx` 时，根据 Container 内存和比例计算堆大小，然后追加一个 `-Xmx…m` 参数。已经显式设置的 `-Xmx` 不会被这段推断逻辑重算。

`getMemoryRequired` 解析 JVM 参数中的堆大小，再调用 `getMemoryRequiredHelper`。当前基线中的判断可概括为以下伪代码：

```text
memory = 读取 Task 内存配置，缺省取 -1
if memory <= 0:
    if 能解析出正数堆大小:
        memory = ceil(heapSize / heapRatio)
    else:
        memory = 对应 Task 类型的默认内存
return memory
```

这里需要修正旧笔记：不能把“配置键没有出现”和“配置值为 -1”永远当成同一种实现。早期代码片段可能用 `get(key) == null` 判断；本次基线按读取值是否小于等于零处理。排查时应看运行版本的源码和最终生效配置。

比例也应配置为合理的正数且不大于 1；不要依赖不同代码分支对异常比例的兜底行为。

## 4. 四组计算示例

以下使用 `r = 0.8`，仅演示源码中的推断，不是集群调度后的实测资源。

| 输入 | 推断结果 | 注意 |
| --- | --- | --- |
| Container 4096 MB，没有 `-Xmx` | `-Xmx3277m` | `ceil(4096 × 0.8)` |
| `-Xmx2048m`，Container 配置未生效为正数 | Container 2560 MB | `ceil(2048 / 0.8)` |
| 两者都没有有效设置 | 当前默认 Container 1024 MB，再推导堆 | 不同发行版可调整默认配置 |
| Container 4096 MB，显式 `-Xmx2048m` | 保留显式组合 | 不代表这组组合经过合理性校验 |

资源管理器还可能按调度配置对请求资源做归一化，因此不要把这里计算出来的请求值与最终分配值直接画等号。

## 5. 实际排查顺序

1. 先区分报错来自 JVM 堆不足，还是 Container／进程内存超限。
2. 查看作业最终配置中的 Task 内存、JVM 参数及比例，避免只检查提交脚本。
3. 查看实际 Task 启动命令，确认最终 `-Xmx`，同时留意管理员配置的 JVM 参数。
4. 对照运行版本的 `JobConf`，确定走显式配置、反向推断还是默认值分支。
5. 再结合任务的堆外需求调整，不把“增大堆”当作所有内存问题的处理方式。

本文进行了源码与算术核对，没有新增集群运行实验。

## 参考源码

- [JobConf.java：固定基线](https://github.com/apache/hadoop/blob/40433c51b48/hadoop-mapreduce-project/hadoop-mapreduce-client/hadoop-mapreduce-client-core/src/main/java/org/apache/hadoop/mapred/JobConf.java)
- [MRJobConfig.java：参数和默认值](https://github.com/apache/hadoop/blob/40433c51b48/hadoop-mapreduce-project/hadoop-mapreduce-client/hadoop-mapreduce-client-core/src/main/java/org/apache/hadoop/mapreduce/MRJobConfig.java)
