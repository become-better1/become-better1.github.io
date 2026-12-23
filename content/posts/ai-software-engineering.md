<style>
.prose .ai-art figure{margin:28px 0;padding:24px;border:1px solid #dbe2e6;border-radius:10px;background:#fcfdfd;break-inside:avoid;font-size:15px;line-height:1.6}.prose .ai-art figure h3{margin:0 0 20px;font-size:19px}.prose .ai-art figure h4{font-size:16px;margin:12px 0;text-align:center;color:#364d60}.prose .ai-art figcaption{font-size:13px;color:#667783;text-align:center;margin-top:18px}.prose .ai-art .node{padding:11px 10px;text-align:center;border-radius:7px;min-width:0;line-height:1.45;font-weight:600}.prose .ai-art .node b{font-size:20px}.prose .ai-art .node small,.prose .ai-art .diagram-callout small,.prose .ai-art .stage small{display:block;font-size:12px;font-weight:400;margin-top:6px}.prose .ai-art .blue{background:#dbe7f6;color:#294a80}.prose .ai-art .green{background:#dcece3;color:#30634c}.prose .ai-art .gold{background:#f3e6ce;color:#835923}.prose .ai-art .teal{background:#dbecee;color:#2d6167}.prose .ai-art .purple{background:#e9e0f1;color:#635278}.prose .ai-art .neutral{background:#e9eef2;color:#32495b}.prose .ai-art .stack{display:flex;flex-direction:column;align-items:center;gap:7px}.prose .ai-art .stack>.node{width:100%}.prose .ai-art .diagram-arrow{color:#6b7f8d;font-weight:600;align-self:center;flex:none}.prose .ai-art .flow{display:flex;align-items:stretch;gap:6px;justify-content:center}.prose .ai-art .flow>.node,.prose .ai-art .flow>.stage{flex:1}.prose .ai-art .cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.prose .ai-art .sub{font-size:13px;color:#647680;text-align:center;margin:12px 0 0}.prose .ai-art .matrix{display:grid;grid-template-columns:46px repeat(3,minmax(0,1fr));gap:3px;font-size:12px}.prose .ai-art .axis{text-align:center;align-self:center;padding:3px}.prose .ai-art .cell{text-align:center;padding:7px 2px;min-height:29px;border-radius:3px;font-size:12px;font-weight:600}.prose .ai-art hr{border:0;border-top:1px solid #e0e5e8;margin:20px 0}.prose .ai-art .stage{border:1px solid #dce2e5;padding:9px 7px;text-align:center;border-radius:7px;min-width:0}.prose .ai-art .stage-inner{display:flex;flex-direction:column;gap:4px;min-height:112px;margin:9px 0}.prose .ai-art .stage-inner .node{padding:7px 4px;font-size:13px}.prose .ai-art .diagram-callout{background:#e9f2ed;color:#305d49;border-radius:8px;padding:17px;text-align:center}.prose .ai-art .bar{display:flex;border-radius:7px;overflow:hidden;font-size:13px;line-height:1.5}.prose .ai-art .bar>div{padding:16px 9px;text-align:center;display:flex;justify-content:center;align-items:center}.prose .ai-art .tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px}.prose .ai-art table{border-collapse:collapse;width:100%;font-size:15px;margin:25px 0}.prose .ai-art td,.prose .ai-art th{border:1px solid #dde3e6;padding:9px 12px;text-align:left}.prose .ai-art th{background:#e7eef3;color:#29485d}.prose .ai-art tr:nth-child(even){background:#f7f9fa}.prose .ai-art .myth{margin:26px 0}.prose .ai-art .myth section{background:#f2f1eb;border-radius:8px;padding:18px}.prose .ai-art .myth h3{margin:0 0 3px}.prose .ai-art .myth small{color:#796e56}.prose .ai-art .myth p{font-size:15px;margin:10px 0 0}.prose .ai-art .author{color:#667783;font-size:14px;margin-bottom:20px}@media(max-width:650px){.prose .ai-art main{margin:0;border:0;border-radius:0;padding:25px 18px}.prose .ai-art h1{font-size:28px}.prose .ai-art h2{font-size:22px}.prose .ai-art figure{padding:14px}.prose .ai-art .flow{gap:3px}.prose .ai-art .flow>.node{font-size:12px;padding:8px 3px}.prose .ai-art .cols{gap:9px}.prose .ai-art .bar>div{padding:12px 5px;font-size:12px}.prose .ai-art .matrix{grid-template-columns:34px repeat(3,minmax(0,1fr))}.prose .ai-art .cell{font-size:10px}}
.prose .ai-art {overflow-x:auto}
</style>

最近在阅读《人月神话》时，我重新思考了一个问题：AI 究竟会给软件行业带来什么样的变化？

《人月神话》中有一篇非常著名的文章——《没有银弹》。布鲁克斯将软件开发中的困难分为本质复杂性（Essential Complexity）和偶然复杂性（Accidental Complexity）。

软件开发真正困难的地方，不仅在于如何实现一个软件，更在于我们究竟需要一个什么样的软件，以及如何设计这个软件。

随着 AI 的发展，软件实现的成本正在不断降低。这种变化不仅会影响程序员的就业，也可能改变软件工程的组织结构、开发模式，甚至整个软件行业的商业逻辑。

## 一、软件工程的三个层次

我认为，我们可以将软件工程划分为三个层次。

<div class="ai-art"><figure><h3>软件工程的三个层次</h3><div class="stack"><div class="node blue"><b>需求层</b><br>做什么？为什么做？<small>产品经理 · 业务需求 · 产品价值</small></div><span class="diagram-arrow">↓</span><div class="node green"><b>设计层</b><br>应该怎么做？<small>架构师 · 技术选型 · 系统架构</small></div><span class="diagram-arrow">↓</span><div class="node gold"><b>实现层</b><br>如何具体实现？<small>前端 · 后端 · 算法 · 测试 · 运维</small></div></div><figcaption>图1：软件工程的三个层次</figcaption></figure></div>

需求层主要解决软件要实现什么功能、满足什么需求的问题；设计层主要解决软件采用什么编程语言、技术框架和系统架构的问题；实现层则负责具体的开发、测试、部署和运维。

当然，这三个层次并不是严格按照职业划分的，一个人也可以同时承担多个层次的工作。

在我过去接触的软件企业中，一个产品经理往往对应十名甚至更多的程序员。这是因为过去软件的实现需要消耗大量的人力和时间。

一个需求可能只需要几句话就能描述清楚，但真正实现这个需求，可能需要一个团队花费几周甚至几个月的时间。

随着 AI 的发展，这种人员结构可能会发生变化。

<div class="ai-art"><figure><h3>软件工程人员结构的可能变化</h3><div class="cols"><section><h4>传统软件工程</h4><div class="stack"><div class="node blue" style="width:35%">需求层</div><div class="node green" style="width:65%">设计层</div><div class="node gold" style="width:100%">实现层</div></div><p class="sub">大量人力集中在实现层</p></section><section><h4>AI 时代的一种可能</h4><div class="stack"><div class="node blue" style="width:90%">需求层</div><div class="node green" style="width:72%">设计层</div><div class="node gold" style="width:50%">实现层</div></div><p class="sub">实现层的人力需求相对下降</p></section></div><figcaption>图2：人员结构变化趋势示意，非实际比例预测</figcaption></figure></div>

当软件实现的成本不断降低，实现层所需要的人力也可能逐渐减少。产品经理与程序员之间的数量差距，可能不再像过去那么大。

但这对于程序员来说，并不完全是一件坏事。

程序员可以向设计层成长，成为架构师；也可以向需求层成长，成为产品经理；甚至可以同时承担需求、设计和实现三个层次的工作。

过去，由于人的知识和精力有限，我们不得不进行大量的专业分工。而 AI 的出现，正在让一个人承担更多工作成为可能。

当然，单个软件所需要的开发人员减少，并不意味着整个行业的就业人数一定会同比例减少。开发成本的降低，也可能创造大量过去不存在的软件需求。

## 二、从技术型分工走向业务型分工

过去，软件行业主要按照技术领域进行岗位划分。我们有前端工程师、后端工程师、算法工程师、测试工程师和运维工程师。

这种分工的基础，是人的知识、时间和精力都是有限的。

一个人很难同时掌握所有技术，因此需要不同的专业人员共同完成一个软件的开发。

但是，如果未来这些技术工作都可以在很大程度上借助 AI 完成，那么谁会在软件开发中占据主导地位？

我认为，是那些对业务理解更加深刻的人。

<div class="ai-art"><figure><h3>从技术型分工走向业务型分工</h3><h4>传统分工：以技术为中心</h4><div class="matrix"><div></div><div class="axis">用户业务</div><div class="axis">订单业务</div><div class="axis">支付业务</div><div class="axis">前端</div><div class="cell blue" style="border-radius:0">&nbsp;</div><div class="cell blue" style="border-radius:0">&nbsp;</div><div class="cell blue" style="border-radius:0">&nbsp;</div><div class="axis">后端</div><div class="cell green" style="border-radius:0">&nbsp;</div><div class="cell green" style="border-radius:0">&nbsp;</div><div class="cell green" style="border-radius:0">&nbsp;</div><div class="axis">算法</div><div class="cell teal" style="border-radius:0">&nbsp;</div><div class="cell teal" style="border-radius:0">&nbsp;</div><div class="cell teal" style="border-radius:0">&nbsp;</div><div class="axis">测试</div><div class="cell gold" style="border-radius:0">&nbsp;</div><div class="cell gold" style="border-radius:0">&nbsp;</div><div class="cell gold" style="border-radius:0">&nbsp;</div><div class="axis">运维</div><div class="cell purple" style="border-radius:0">&nbsp;</div><div class="cell purple" style="border-radius:0">&nbsp;</div><div class="cell purple" style="border-radius:0">&nbsp;</div></div><p class="sub">每个技术团队负责多个业务中的同一技术环节。</p><hr><h4>未来分工：以业务为中心</h4><div class="matrix"><div></div><div class="axis">用户业务</div><div class="axis">订单业务</div><div class="axis">支付业务</div><div class="axis">前端</div><div class="cell blue">&nbsp;</div><div class="cell green">&nbsp;</div><div class="cell teal">&nbsp;</div><div class="axis">后端</div><div class="cell blue">&nbsp;</div><div class="cell green">&nbsp;</div><div class="cell teal">&nbsp;</div><div class="axis">算法</div><div class="cell blue">业务负责人 + AI</div><div class="cell green">业务负责人 + AI</div><div class="cell teal">业务负责人 + AI</div><div class="axis">测试</div><div class="cell blue">&nbsp;</div><div class="cell green">&nbsp;</div><div class="cell teal">&nbsp;</div><div class="axis">运维</div><div class="cell blue">&nbsp;</div><div class="cell green">&nbsp;</div><div class="cell teal">&nbsp;</div></div><p class="sub">每个业务负责人借助 AI 完成端到端的软件开发。</p><figcaption>图3：从横向技术分工走向纵向业务分工</figcaption></figure></div>

过去，一个后端工程师可能负责多个业务模块的后端开发；一个前端工程师可能负责多个业务模块的前端开发。

而未来，一个工程师可能负责某个业务从需求分析、系统设计，到前端、后端、测试和部署的完整过程。

他不一定比专业的前端工程师更了解前端，也不一定比专业的运维工程师更了解运维。但他对这个业务有更加完整和深刻的认识，并且能够借助 AI 完成不同领域的工作。

<strong>过去的全栈工程师强调技术栈的完整性，未来的全栈工程师可能更强调业务责任的完整性。</strong>

不过，我并不认为传统的专业分工一定会完全消失。

一方面，人是存在认知局限的。我们很容易认为自己的想法是正确的。如果一个人负责需求、设计、开发和测试，那么他可能很难发现自己最初的判断就是错误的。

不同的人参与同一个软件的开发，能够从不同角度提出意见，也能够形成相互审查和制约的机制。

另一方面，对于企业来说，组织的稳定性也非常重要。

如果一个人掌握了某项业务的全部知识，那么他的离职就可能给企业带来巨大的风险。软件工程中有一个概念叫作巴士因子（Bus Factor），它衡量的正是团队对于少数关键人员的依赖程度。

<div class="ai-art"><figure><h3>未来可能出现的三种组织模式</h3><h4>模式一：传统专业分工</h4><div class="flow"><div class="node blue">产品</div><span class="diagram-arrow">→</span><div class="node blue">架构</div><span class="diagram-arrow">→</span><div class="node blue">开发</div><span class="diagram-arrow">→</span><div class="node blue">测试</div><span class="diagram-arrow">→</span><div class="node blue">运维</div></div><hr><h4>模式二：全栈工程师 AB 岗</h4><div class="flow"><div class="node blue">工程师 A + AI<small>主要负责人</small></div><span class="diagram-arrow">↔</span><div class="node green">工程师 B + AI<small>备份与审查</small></div></div><div class="stack"><span class="diagram-arrow">↓</span><div class="node gold">共同掌握完整业务</div></div><hr><h4>模式三：业务全栈 + 专业保障团队</h4><div class="flow"><div class="node blue">业务 A<small>全栈 + AI</small></div><div class="node blue">业务 B<small>全栈 + AI</small></div><div class="node blue">业务 C<small>全栈 + AI</small></div></div><div class="stack"><span class="diagram-arrow">↓</span><div class="node green">共享安全、测试、架构与基础设施团队</div></div><figcaption>图4：未来可能出现的三种组织模式</figcaption></figure></div>

因此，未来可能仍然会保留开发、测试、运维等传统分工，也可能形成全栈工程师的 AB 岗机制，由两个人共同掌握一项业务，相互审查、相互替代。

AI 可以降低技术分工的必要性，但无法完全消除组织协作和风险控制的必要性。

## 三、增量式开发可能会更加流行

过去的大型软件开发，往往强调模块划分和并行开发。

产品经理确定需求，架构师确定整体设计，再将不同的模块分配给不同的小组或者个人。

这种开发模式有一个重要的优势，就是能够充分利用人力资源。既然有很多程序员，那么让他们同时开发不同的模块，显然能够提高开发效率。

但是，当 AI 降低软件实现所需要的人力之后，这种开发模式可能也会发生变化。

假设未来一个人同时承担产品经理、架构师和开发人员的职责，那么真正限制开发效率的，可能不再是代码编写的速度，而是这个人的心智资源。

即使 AI 可以同时开发十个模块，一个人也未必有足够的精力同时思考这十个模块的需求、设计和验证工作。

因此，我认为未来快速原型和增量式开发可能会变得更加流行。

<div class="ai-art"><figure><h3>模块并行开发与增量式开发的对比</h3><h4>传统的模块并行开发</h4><div class="stack"><div class="node blue">需求与整体架构设计</div><span class="diagram-arrow">↓</span></div><div class="flow"><div class="node green">模块 A<small>独立开发</small></div><div class="node green">模块 B<small>独立开发</small></div><div class="node green">模块 C<small>独立开发</small></div></div><div class="stack"><span class="diagram-arrow">↓</span><div class="node gold">系统集成与测试</div></div><hr><h4>AI 辅助的增量式开发</h4><div class="flow"><div class="stage"><b>原型</b><div class="stage-inner"><div class="node blue">模块 A</div></div><small>运行 · 验证</small></div><span class="diagram-arrow">→</span><div class="stage"><b>第二个版本</b><div class="stage-inner"><div class="node blue">模块 A</div><div class="node green">模块 B</div></div><small>运行 · 验证</small></div><span class="diagram-arrow">→</span><div class="stage"><b>第三个版本</b><div class="stage-inner"><div class="node blue">模块 A</div><div class="node green">模块 B</div><div class="node gold">模块 C</div></div><small>运行 · 验证</small></div></div><p class="sub">持续反馈、修正需求、积累认知</p><figcaption>图5：模块并行开发与增量式开发的对比</figcaption></figure></div>

我们可以先完成一个最基本的功能，让软件真正运行起来，然后在使用和验证的过程中，加深对软件的认识，再逐步开发新的功能。

这样做有两个好处。

首先，在开发第一个功能的过程中，我们可能会发现一些最初没有考虑到的问题。这些认识能够帮助我们更好地设计后续功能。

其次，逐步增加功能，可以减少不同模块之间因为理解不一致而产生的集成成本。

过去，我们可能需要在软件开发之前尽可能完整地思考整个软件，因为修改需求和设计的成本很高。

但当 AI 降低了开发和修改的成本之后，我们就可以更加大胆地尝试，在实践中不断调整自己的想法。

这实际上也与《人月神话》中提到的快速原型（Rapid Prototyping）和增量式生长（Incremental Growth）相呼应。

当然，这并不意味着并行开发会消失。未来也可能是人负责逐步确定需求和设计，而多个 AI Agent 并行完成具体的技术工作。

<strong>软件开发的瓶颈，可能正在从实现能力转向人的认知能力。</strong>

## 四、好的想法既更加重要，也更加不值钱

AI 对软件行业的影响中，有一个非常有意思的矛盾。

### 好的想法变得更加重要

过去，如果你有一个好的产品创意，想要将它变成真正的软件，你可能需要寻找程序员、组建团队、筹集资金，并投入大量的时间。

很多好的想法，最终并不是因为想法本身不好，而是因为实现成本太高而被放弃了。

但在 AI 时代，一个人只要有一个好的想法，就可能借助 AI 将它实现出来。

<div class="ai-art"><figure><h3>从想法到产品的路径变化</h3><h4>过去：较高的实现门槛</h4><div class="flow"><div class="node blue">创意</div><span class="diagram-arrow">→</span><div class="node gold">资金</div><span class="diagram-arrow">→</span><div class="node gold">团队</div><span class="diagram-arrow">→</span><div class="node gold">开发</div><span class="diagram-arrow">→</span><div class="node green">产品</div></div><hr><h4>AI 时代：更低的实现门槛</h4><div class="flow"><div class="node blue">创意</div><span class="diagram-arrow">→</span><div class="node gold">AI 辅助开发</div><span class="diagram-arrow">→</span><div class="node green">产品</div></div><hr><div class="cols"><div class="diagram-callout"><b>↓ 创新成本下降</b><small>更多想法能够成为产品</small></div><div class="diagram-callout"><b>↓ 模仿成本下降</b><small>产品功能更容易被复制</small></div></div><figcaption>图6：AI 同时降低创新成本与模仿成本</figcaption></figure></div>

从这个角度来说，人的创造力、想象力以及对需求的理解，会变得更加重要。

### 好的想法也可能变得更加不值钱

因为当你能够低成本地实现一个想法时，别人也能够低成本地模仿你的想法。

假设未来我在软件市场上看到一个收费软件，它的价格是十元，而我借助 AI 实现一个能够满足自己需求的类似软件，只需要一元。

那么，我为什么还要购买这个软件？

当然，这只是一种假设。实际的软件还涉及维护、可靠性、安全性以及知识产权等问题。但它反映了一个值得思考的趋势：

<strong>AI 在降低创新成本的同时，也在降低模仿成本。</strong>

我认为，这种变化对于 To B 软件企业的影响尤其值得关注。

过去，一家企业可能因为缺乏研发能力，或者自主研发的成本太高，而选择购买第三方软件。

当企业处于快速发展阶段时，它可能更加愿意通过采购软件来提高效率。

但是，当企业进入平稳发展阶段，需要进一步降低成本时，如果 AI 已经能够显著降低自主研发和维护的成本，那么企业就可能考虑将过去采购的部分软件功能转变为内部实现。

这意味着，未来软件企业需要思考的不仅仅是如何开发一个好的软件，还需要思考一个更加根本的问题：

<strong>为什么用户必须购买我的软件，而不是借助 AI 自己实现一个？</strong>

你的软件有什么是别人难以复制的？

是独有的数据和资源？是对行业的深刻理解？是持续提供服务的能力？还是已经建立起来的平台和生态？

<div class="ai-art"><table><thead><tr><th>传统软件的竞争壁垒</th><th>未来可能更加重要的竞争壁垒</th></tr></thead><tbody><tr><td>代码规模</td><td>独有的数据与资源</td></tr><tr><td>开发成本</td><td>持续服务能力</td></tr><tr><td>功能数量</td><td>对用户需求的理解</td></tr><tr><td>技术实现难度</td><td>行业知识与经验</td></tr><tr><td>软件本身</td><td>平台生态与网络效应</td></tr><tr><td>研发团队规模</td><td>品牌、信任与可靠性</td></tr></tbody></table></div>

AI 可以帮助一个人开发出类似微信的聊天软件，但它无法直接复制微信背后的社会关系网络。

AI 可以帮助一个人开发出类似电商平台的软件，但它无法直接复制平台上的商家、消费者、物流体系和交易信任。

当软件功能越来越容易被复制时，软件之外的资源、关系、服务和信任，可能会成为更加重要的商业壁垒。

## 五、AI 时代对程序员的两个要求

面对 AI 带来的变化，我认为未来对程序员主要有两个要求。

### 第一个要求：真正理解 AI，理解人与 AI 的关系

我认为，程序员不能仅仅停留在使用 AI 编写代码的层面。

我们需要真正理解 AI 的工作方式，了解它的能力和局限。

我们应该百分之百地信任 AI 吗？还是完全不信任 AI？

显然，这两种态度都存在问题。

如果我们完全信任 AI，就可能忽视它产生的错误。如果我们完全不信任 AI，那么我们又很难充分利用它带来的效率提升。

真正重要的是，我们如何建立一套合理的人与 AI 的协作机制。

哪些工作可以交给 AI？哪些工作必须由人来判断？如何验证 AI 生成的代码？如何提供更加准确的上下文？如何将 AI 的通用能力与自己所从事的具体业务结合起来？

这些可能都是未来程序员需要深入研究的问题。

理解 AI，不仅是理解一种新的技术工具，也是理解一种新的工作方式。

### 第二个要求：把事情做得更好

过去，在没有 AI 帮助的情况下，程序员能够独立完成一个复杂的功能，本身就是一件非常了不起的事情。

但是，当 AI 能够帮助大部分人完成这个功能之后，仅仅完成它，可能就不再具有那么大的竞争优势。

我们需要思考的是，如何将这个功能完成得更好。

同样是即时通信软件，为什么微信能够在移动社交领域取得如此大的成功？

同样是外卖平台，为什么不同的平台最终会形成不同的竞争优势？

这些问题并不是简单地通过增加几个功能就能解决的，而是需要更加深刻地理解用户、业务和商业环境。

对于技术人员来说，也是如此。

例如，在设计一个分布式系统时，我们应该采用主从架构，还是去中心化架构？应该选择什么样的编程语言？如何保证数据的一致性？如何处理故障？测试是否覆盖了关键场景？系统是否易于维护和扩展？

过去，我们可能因为时间和精力有限，只能将一个功能做到六十分。

但是，当 AI 帮助我们节省了大量实现工作之后，我们就有更多的时间和精力去思考，如何将它做到九十分，甚至九十九分。

<div class="ai-art"><figure><h3>程序员的精力分配可能发生变化</h3><h4>传统开发模式</h4><div class="bar"><div class="blue" style="flex:3">编写代码、实现功能</div><div class="green" style="flex:1">质量优化</div></div><h4>AI 辅助开发模式</h4><div class="bar"><div class="blue" style="flex:1">功能实现</div><div class="green" style="flex:3">需求理解、架构设计、质量优化</div></div><hr><h4>释放出来的精力可以投入哪里？</h4><div class="tiles"><div class="node neutral">深度理解业务</div><div class="node neutral">优化系统架构</div><div class="node neutral">提高系统可靠性</div><div class="node neutral">优化系统性能</div><div class="node neutral">完善测试覆盖</div><div class="node neutral">改善用户体验</div></div><figcaption>图7：程序员精力与价值重心的转移，非量化统计</figcaption></figure></div>

当然，这并不是说所有功能都必须追求完美。判断哪些地方值得投入更多精力，本身也是一种重要的工程能力。

我想表达的是，AI 带来的效率提升，不应该仅仅被用于更快地完成过去的工作，也应该被用于提高我们工作的质量。

<strong>AI 降低了实现的成本，却进一步凸显了判断的价值。</strong>

## 六、面对 AI，我们应该保持什么样的态度？

现在有很多人在讨论，AI 的到来会不会导致程序员失业？

但我觉得，我们也可以换一个角度思考这个问题。

即使 AI 真的会导致大量程序员失业，我们能够阻止企业使用 AI 吗？能够阻止其他人使用 AI 吗？

对于绝大多数普通人来说，我们很难改变整个时代的发展方向。

古希腊神话中，有两个我觉得很有意思的人物：俄狄浦斯和赫拉克勒斯。

<div class="ai-art"><div class="cols myth"><section><h3>俄狄浦斯</h3><small>Oedipus</small><p>试图逃避命运，却在逃避的过程中促成了命运的实现。</p></section><section><h3>赫拉克勒斯</h3><small>Heracles</small><p>在无法选择的磨难中完成十二项伟业，最终获得神性。</p></section></div></div>

俄狄浦斯的父亲为了逃避神谕，将自己的孩子抛弃。俄狄浦斯长大后，也试图逃离自己的命运。但最终，他们为了逃避命运所做的一切，反而促成了命运的实现。

而赫拉克勒斯受到赫拉的迫害，经历了无数磨难。他在磨难中完成了十二项伟业，最终获得神性，成为奥林匹斯山上的神明之一。

我愿意将这两个故事理解为面对命运的两种不同态度。

一种是试图逃避自己无法改变的处境，另一种是在无法选择的处境中，通过自己的行动创造价值。

对于 AI 的到来，我觉得也是如此。

接受 AI，并不意味着接受失业，也不意味着放弃对技术的批判和对自身权益的维护。

<strong>我们接受的是已经发生的现实，而不是一个尚未发生的结局。</strong>

与其不断地焦虑 AI 会不会取代自己，不如认真思考自己能够做些什么，能够学习些什么，又能够创造些什么。

## 结语

回到《人月神话》，AI 究竟是不是软件工程的银弹？

我认为，AI 正在解决软件工程中的大量偶然复杂性，也能够帮助我们处理一部分本质复杂性，但它并没有消除软件工程中的所有根本问题。

我们仍然需要理解需求、设计系统、判断价值、协调人与人之间的关系。

甚至，当实现一个软件变得越来越容易时，判断我们究竟应该实现什么样的软件，可能会变得更加重要。

未来程序员的价值，或许不再主要取决于他能够编写多少代码，而是取决于他能够理解多么复杂的问题，能够作出多么合理的判断，以及能够借助 AI 创造多大的价值。

至于我们个人，时代总是在变化，技术也总是在进步。

我们未必能够改变时代的发展方向，但仍然可以选择自己面对时代的方式。

<strong>认真工作，好好生活。</strong>
