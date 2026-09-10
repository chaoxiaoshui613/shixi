You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 2]

Known glossary terms (reference these as subjects):
  - 智能解码引擎 — [concept] 一种基于自动机算法核心驱动引擎的解码机制，用于发现感兴趣项并驱动解码器工作，解决嵌套编码问题。
  - 规则检测引擎 — [concept] 基于规则的检测引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 规则引擎 — [concept] 用于规则检测的引擎，是三大核心检测引擎之一。
  - 风险决策模块 — [concept] 依据检测结果进行决策的模块。
  - 机器学习模型检测引擎 — [concept] aliases=AI模型检测引擎 基于机器学习模型进行攻击检测的引擎，是实时漏洞防护体系中的最后一道防线
  - XSS注入 — [concept] 一种常见的Web攻击方式，通过注入恶意脚本进行攻击。
  - Fuzzing技术 — [concept] aliases=模糊测试 一种模糊测试技术，用于绕过防护尝试。
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - SQL注入防护 — [concept] 针对SQL注入攻击的防护检测类型
  - XSS注入防护 — [concept] 针对XSS注入攻击的防护检测类型
  - 命令执行防护 — [concept] 针对命令执行攻击的防护检测类型
  - 自动机算法核心驱动引擎 — [concept] 基于有限状态机实现的高效规则驱动引擎，类似epoll机制
  - IO多路复用 — [concept] 一种IO处理机制，可同时监听多个描述符的读写事件
  - SELECT — [concept] IO多路复用机制之一，需要遍历所有感兴趣项
  - POLL — [concept] IO多路复用机制之一
  - EPOLL — [concept] IO多路复用机制之一，可高效触发感兴趣事件
  - 有限状态机 — [concept] 用于自动机算法核心驱动引擎的状态机模型
  - 事项表 — [concept] 绑定在感兴趣项上的检测动作映射表
  - 多模式匹配 — [concept] 在一次扫描中同时发现多个感兴趣项的过程
  - 风险处理模块 — [concept] 根据业务配置执行处置动作的模块
  - 嵌套编码 — [concept] 指攻击payload中多层编码的情况，智能解码引擎通过递进式解码处理。
  - 机器学习模型 — [concept] 用于Webshell识别的预测模型，基于训练数据生成。
  - 漏洞防护 — [concept] 安全防护功能，用于检测和阻断携带攻击payload的请求。
  - WAF攻击检测 — [concept] Web应用防火墙的攻击检测模块，用于识别请求中的攻击payload。
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 响应处理引擎 — [concept] 处理响应流量的引擎，根据Webshell检测标识决定是否进行检测。
  - 向量化模块 — [concept] 将文本数据转换为数字数据的模块，基于词袋文件进行向量化矩阵转换。
  - 词袋文件 — [concept] Webshell训练时生成的词汇表文件，用于向量化转换。
  - 日志收集模块 — [concept] 负责将相关数据传送到大数据中心的模块。
  - 大数据中心 — [concept] 用于存储防护数据、触发告警、数据报表展示和训练再利用的中心。
  - 全网实时下发 — [concept] 一种机制，保证全网安全防护策略更新在2-5分钟内完成。
  - 安全策略管理系统 — [concept] 承担安全防护策略总控角色的系统，包含多个功能模块。
  - 安全策略的自定义制定模块 — [concept] 用于快速构建自定义安全策略的模块，适用于应急响应场景。
  - 安全策略的测试验证模块 — [concept] 用于测试和验证安全策略的模块。
  - 安全策略的管理功能模块 — [concept] 用于管理安全策略的模块。
  - 安全策略的发布功能模块 — [concept] 用于发布安全策略到生产环境的模块。
  - 安全策略的运行情况查询模块 — [concept] 用于查询安全策略运行情况的模块。
  - 用户管理模块 — [concept] 用于管理用户的模块。
  - 配置集群 — [concept] 生产环境中用于发布安全策略的集群。
  - 定时器timer — [concept] aliases=TIMER 防护节点内部维护的定时器，定期向配置集群询问策略更新。
  - AI模型 — [concept] 用于检测恶意扫描或攻击的人工智能模型
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 多路复用 — [concept] HTTP2的特性，允许多个请求共享一个连接
  - 大数据 — [concept] 用于安全分析的技术
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 观察模式 — [concept] 漏洞攻击防护的一种模式，实时检测分析攻击但不进行拦截。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - ASP — [acronym] 微软公司开发的动态网页技术
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - JSP — [acronym] Java服务器页面技术
  - Shell — [concept] 操作系统的命令行解释器
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - 智能Webshell识别 — [contact] 基于机器学习模型对响应流量进行Webshell识别的功能，精确度可达99%以上。
  - Webshell检测标识模块 — [contact] 用于标记可疑请求的模块，排除静态资源请求，关注动态脚本访问。
  - WebshellLightGBM模块 — [contact] 使用LightGBM模型对向量化矩阵数据进行计算，输出0-1之间的概率值。
  - WebShell检测 — [contact] 基于双向流量检测引擎识别WebShell的功能。
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
• - **“1+3”核心防护体系**
漏洞防护核心体系主要由“1+3”防护体系构成，“1”指的是自动机算法驱动机制，“3”则指的是由规则检测引擎、语义检测引擎、机器学习模型检测引擎这三大引擎组成。
**规则检测引擎**，主要用于紧急漏洞、新型漏洞、0day漏洞等快速响应、有效实施防护，达到快速响应、快速防护、及时阻断新型漏洞对应用及业务造成攻击的风险。之所以仍保留规则检测引擎，正是由于其具备天生的可靠性、可控性、灵活性。试想下，在新型漏洞出现的时候，并且恰好现有的语义检测引擎和AI模型检测引擎均不能识别时，此时若针对该新型漏洞，进行新的机器学习模型训练迭代，一方面新的机器学习模型进行训练迭代，需要足够的新型样本数据，这就需要一个前提条件，要准备足够的样本数据，另外还要考虑训练时长及精度的参数调优等问题，在及时性以及效果上很难保证快速响应、快速防护；同样的对于语义检测引擎，我们能要考虑新型攻击的指纹特征、语法树构建等因素，甚至需要完善内部的代码处理逻辑，并进行新的编译与发布。
总而言之，规则检测引擎与其他的引擎相比，在快速响应、快速防护、灵活调整、可控性强上仍具备其天然优势。
**语义检测引擎**，主要用于应对各种绕过手法，目前支持SQL注入语义检测和XSS注入语义检测。SQL注入和XSS注入是最容易出现且容易被利用的攻击，对于黑客攻击者来说，也总是喜爱尝试寻找SQL或XSS的注入点，一旦发现业务系统中存在SQL注入点或XSS注入点，则会重点作为攻破的入口之一， 可谓是业务系统漏洞的重灾区。即便业务系统业务接口逻辑中做了一些安全策略或者开启了漏洞防护功能，黑客也总是绞尽脑汁进行各种尝试，试图寻找绕过点。攻击者通常会利用一种技术思想---Fuzzing技术（模糊测试），作为绕过防护尝试的方针。总体思路就是利用脚本或工具，在主体的注入语句中掺杂一些干扰因素、特殊字符符号或构建、拼接成较为独特的语句，这对于漏洞防护体系来说，特别是仅依靠正则表达式规则的防护来说，对抗成本和要求是较为严格的。
语义检测，是不同于规则检测SQL注入防护、XSS注入防护的另外一种检测方法，在对抗SQL注入、XSS注入的各类奇葩绕过上具有天然的抗干扰能力，透过“表面现象看本质”，在引擎的内部层层剥离语句，排除干扰因素，构建识别其本质涵义。所以，语义检测上对SQL注入和XSS注入的识别不仅仅效果好、抗干扰能力强，而且误报率极小。
**机器学习模型检测引擎**，则主要作为实时漏洞防护体系中最后一道主要防线，弥补剩下的、极小概率未知的攻击威胁。通过海量攻击威胁数据训练出的机器学习模型，依靠其自身的泛化学习能力，承担着对经过语义分析引擎和规则分析引擎检测后，仍具备可疑攻击风险的请求报文进行进一步的深入检测。目前，机器学习模型检测引擎中内置了三种攻击类型的检测：SQL注入防护、XSS注入防护、命令执行防护。由于应用场景为边缘节点上的实时检测，而机器学习模型在检测时会进行大量的向量转化与计算，属于CPU计算密集型，为了减低计算带来的性能损失，避免模型计算给访客带来访问不佳体验，所以我们在设计上，将机器学习模型检测放在了检测系统中靠后的位置，而且可以进行机器学习模型检测的报文要具备一定的感兴趣特质（即达到一定的可疑性）。经过机器学习模型计算，输入的报文最终会计算出一个0-1之间的值，可以简单的理解为一个概率值，越接近于1则说明其具备攻击的可能性越高。
**自动机算法核心驱动引擎**，其核心思想来源于IO的多路复用思想。对于系统研发或者后端底层的研发人员来说，对于select、poll、epoll机制一定不陌生，他们都是IO多路复用机制，可以监听多个描述符的读/写事件，一旦某个描述符准备就绪（即有可读或可写事件发生），就能够将准备就绪的事件通知给关心的应用程序去处理该事件。
我们知道在利用规则引擎规则检测攻击上，大多数漏洞防护产品的实现上，基于遍历思想。即当请求达到时，会对规则库中的每条规则都进行匹配检测处理，以确定请求是否具备危险行为。很明显，这种做法是出力不讨好的，而且多数规则是基于正则表达式模式匹配，无论从性能方面考虑，还是处理速度上，都是不可取的策略。
领悟IO的多路复用思想，我们实现一种依据具体的请求内容，做到只对该请求内容感兴趣的规则才做相应的检测。言下之意，对该请求不敢兴趣、无任何关系的规则即会直接忽略，从而规避掉无意义的检测，从未大大提高检测效率。
在实现类似IO多路复用思想机制上，能够实现出类似epoll机制的驱动机制是最理想的。因为如果是类似select机制，需要对所有预置的感兴趣项扫描遍历一遍，找出其中出现的感兴趣，再做触发处理，效果上还是达不到我们想要的。
所以，我们最终实现的一种类似epoll机制思想的核心驱动引擎----自动机算法核心驱动引擎。自动机算法核心驱动引擎，通过构造出的一个有限状态机，对请求报文内容，从前向后，游标式扫描，扫描过程中发现感兴趣项，则立即触发该感兴趣项上绑定注册好的事项表，进而驱动相应事项的具体检测逻辑与评估逻辑。检测并评估后，如果未能达到风险评级，则会依靠已经维持的状态，继续向后进行接下来的扫描，从而发现是否还有其他感兴趣的项。
感兴趣项上绑定注册好的事项表，也是我们在构造有限状态机时，构建的一个具备映射关系的事项表。简单地说，感兴趣的项，可以理解成一个简明且具备代表性的字符串。事项表，则由一串可以执行具体检测动作的事项构成。即事项表中的每一项，对应需要进行的具体检测动作相绑定（该检测动作可能是SQL语义检测，也可能是SQL的正则表达式规则检测），进而触发驱动相应的检测执行。事项表中至少存在一个事项。当存在多个事项时，则表示感兴趣的项与多个具体检测动作相绑定，会依次执行多个检测动作。
寻找感兴趣的项的操作是极其轻量的，如果把待检测的请求内容看作是一串字符串，其过程类似于从前向后扫描一遍，在扫描的过程中，可以同时发现所有感兴趣的项，即多模式匹配过程。该算法均摊情况下，具有近似于线性的时间复杂度，即给定一个长度为n的字符串，其中含有感兴趣的项数为m，则时间复杂度约为O（n+m）。
除此之外，还有两个主要的模块：风险决策模块和风险处理模块。
**风险决策模块**，在三大引擎实时的检测中实时地与之交互，完成打分机制、风险评估等工作。
**风险处理模块**，主要是根据业务系统配置的处置动作做相应的处理，如阻断请求并返回阻断响应页面或者观察模式下的日志采集等。
• - **智能解码引擎**
智能解码引擎，亦是一个重要的组件。主要负责将请求报文内容中存在编码的内容还原为最原始最真实的内容，化繁为简，统一化，大大降低了检测的复杂度、极大减轻了检测的负担。试想，一段原始内容的字符串，可以通过编码方式的不同、或者编码不同部分的内容，进而演变出多种变体，如果在制定相关安全策略时还需要尽可能多的考虑每一种变体，那将是灾难性的。另外，对于想利用编码方式尝试绕过检测的攻击来说，通过解码引擎，它就像是一个照妖镜，可以还原出最真实的样子给到检测引擎，让编码绕过无处藏身。
智能解码引擎的驱动仍然是依靠自动机算法核心驱动引擎，发现感兴趣的项，进而驱动相应的解码器工作。该触发过程基本和上述的攻击检测过程原理一致，只不过兴趣点的不同，最终触发的执行动作也不同。另外，一个不同点，就是每次解码后的内容输出，将作为下次解码扫描的输入，这样的实现主要是为了解决嵌套编码的问题。
该机制另外一大优点为无需强制依赖于用户指定解码顺序和解码类型，完全依据请求内容，做感兴趣的解码，而且解码过程是递进式，即便攻击者在攻击payload中使用多种编码手段、层层编码，也是可以正确还原。
• - **智能Webshell 识别， 让Webshell无所遁形**
除了在漏洞防护的请求流程检测中，我们对Webshell的请求通信数据做识别外，我们还在响应的流量中加入了Webshell识别能力。
该能力，是智能防护的一大特色功能。因为该Webshell识别功能，完全基于机器学习模型进行预测检测，在识别真正的Webshell上精确度可到达99%以上。
智能Webshell识别，基于响应流量，通过引入机器学习模型做识别，一大优势就是，无需考虑Webshell源文件进行如何的变形及加密，因为攻击者通常为了逃避服务器上对文件内容的检测，无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，都可以被识别出来。
• 1. 当请求过来时，当开启了漏洞防护功能，此时是先经过漏洞防护检测模块【即图中WAF攻击检测】，未发现携带攻击的payload，此时会向后进行；
• 2. Webshell的访问，特别是首次访问，通常只是一个简单的GET访问，不会携带任何的Webshell特征语句。在这种情况下，如上诉经过WAF攻击检测时，由于未携带Webshell通信特征的payload，此时WAF是不会做出阻断操作的；当在进行Webshell通信时，比如已经连接并登录成功Webshell后，此时通信请求中通常会携带有较为明显的Webshell通信特征，此时WAF攻击检测模块识别出，可及时做出阻断处理，禁止Webshell请求回源。总而言之，该段表述主要是说明，Webshell的防护是一个纵深防御的机制，在请求检测阶段和响应检测阶段都有检测模块介入，WAF攻击检测具备检测Webshell请求流量的能力；同时，对于可疑、疑似，但却不携带恶意payload的请求，我们依旧会在后继的检测关注中进行进一步的识别，如下所诉；
• 3. 在进入Webshell检测标识模块时，此模块的作用主要是标记有嫌疑的请求，将诸如静态文件资源【图片、js文件、css文件】等无嫌疑的资源请求排除，因为Webshell自身就是一种具备执行属性的脚本文件，所以我们会特别关注对于动态脚本文件的访问【诸如php、jsp(x)、asp(x)等】。该模块会关注这几个维度：访问动态脚本、属于孤立页面、具备一定的Webshell通信特征等，结合打分机制标识后继是否需要进行响应流量检测；
• 4. 在从源上接受到响应后进入响应处理引擎中，会根据之前的Webshell检测标识来决定是否需要进行处理。如果需要进行Webshell检测，则会进行相应的处理逻辑，诸如响应头的处理检测、响应体的接受等；
• 5. 之后针对响应体，在向量化模块中，将会依据Webshell的训练时生成的词袋文件，进行向量化矩阵转换，即将文本数据转为数字数据；
• 6. 转换好的向量化矩阵数据，会输入到Webshell LightGBM模块中，根据已经提前训练好的模型文件，进行相应的计算，最终会计算出一个0-1之间的值，类似于概率值，值约接近于1则说明判定为Webshell的可能性越大；
• 7. 相关的数据最终会经由日志收集模块传送到大数据中心，可触发告警、数据计算后用于数据报表展示、以及训练再利用等等
• - **全网实时下发**
该机制，可以保证全网安全防护策略更新在2-5分钟之内完成，一键下发，快速下发，及时响应。
安全策略管理系统，承担着安全防护策略的总控角色。主要的模块功能包含：安全策略的自定义制定模块、安全策略的测试验证模块、安全策略的管理功能模块、安全策略的发布功能模块、安全策略的运行情况查询模块、用户管理模块等。
其中，通过安全策略的制定模块，可以快速的构建自定义安全策略，该功能特别是在应急响应场景下，针对暴露出的新型漏洞，能够做到快速响应、快速防护。
安全策略发布时，会发布到生产环境中的配置集群。防护节点内部维护了一个定时器timer，会定时的向配管集群询问是否需要进程防护策略更新。更新后的防护策略的防护数据最终会进入到大数据中心。在安全策略管理系统中可以通过大数据中心记录的相关防护数据情况。
新增或修改的安全策略发布到正式的生产环境中，会强制经过严格的工作流，即必须经过测试环境验证，且验证通过后才有可能进入到生产环境中。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.