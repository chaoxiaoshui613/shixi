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

Document: 白山云渗透测试服务技术白皮书.pdf [part 2]

Known glossary terms (reference these as subjects):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源IP — [concept] 源站的 IP 地址
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - Windows — [concept] 微软公司开发的操作系统
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - 脆弱性评估 — [concept] 评估系统脆弱性的过程，与渗透测试相区别
  - 基本概念 — [concept] 服务中涉及的基础定义和术语
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 政策文件 — [concept] 与服务相关的政策文件
  - 服务范围 — [concept] 服务覆盖的边界和内容
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 测试方式 — [concept] 测试的具体方法或手段
  - 单次服务 — [concept] 一次性提供的服务
  - 年度服务 — [concept] 按年度提供的服务
  - 渗透测试的必要性 — [concept] 说明进行渗透测试的重要性和理由
  - 政策文件或标准 — [concept] 服务实施所依据的政策或标准
  - 单次服务和年度服务 — [concept] 按服务周期划分的服务类型
  - 黑盒测试 — [concept] 一种渗透测试方法，测试人员对系统内部信息一无所知。
  - 灰盒测试 — [concept] 介于白盒测试与黑盒测试之间的一种渗透测试方法，测试人员仅知晓部分系统信息。
  - 网络安全扫描工具 — [product] 用于扫描网络以发现安全弱点的工具
  - 安全测试专业软件 — [product] 用于安全测试的专业软件
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 安全研究人员 — [concept] 具备高技能和高素质，发起渗透测试的人员
  - 威胁路径 — [concept] 系统或网络中被忽视的威胁途径
  - 安全短板 — [concept] 系统组织中的安全弱点
  - 安全隐患点 — [concept] 系统中存在的安全隐患位置
  - 白山云渗透测试最佳实践 — [concept] 白山云内部渗透测试最佳实践指南
  - 白山云安全服务工作规范 — [concept] 白山云安全服务的工作规范
  - 渗透测试实施规范 — [concept] 渗透测试实施规范
  - 信息系统审计标准ISACAG3 — [jargon] aliases=G3 ISACA信息系统审计标准G3
  - 信息系统审计标准ISACAG7 — [jargon] aliases=G7 ISACA信息系统审计标准G7
  - 信息系统审计标准ISACAG9 — [jargon] aliases=G9 ISACA信息系统审计标准G9
  - 信息系统审计标准ISACAG18 — [jargon] aliases=G18 ISACA信息系统审计标准G18
  - 信息系统审计标准ISACAG19 — [jargon] aliases=G19 ISACA信息系统审计标准G19
  - 信息系统审计标准ISACAG33 — [jargon] aliases=G33 ISACA信息系统审计标准G33
  - CESGCHECKITHealthCheck方法 — [jargon] CESG的IT健康检查方法
  - WASCThreatClassification — [jargon] WASC威胁分类
  - 保密性原则 — [concept] 渗透测试服务原则之一，强调保密
  - 标准性原则 — [concept] 渗透测试服务原则之一，强调遵循标准
  - 规范性原则 — [concept] 渗透测试服务原则之一，强调规范操作
  - 可控性原则 — [concept] 渗透测试服务原则之一，强调控制影响
  - 整体性原则 — [concept] 渗透测试服务原则之一，强调整体思维
  - 最小影响原则 — [concept] 渗透测试中应尽量减少对被测试系统和网络正常运行影响的原则
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - Linux — [product] 一种开源的操作系统内核及发行版
  - AIX — [product] IBM公司开发的Unix操作系统
  - Solaris — [product] Sun Microsystems开发的Unix操作系统
  - FreeBSD — [product] 一种类Unix的开源操作系统
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - MySQL — [product] 一种开源的关系型数据库管理系统
  - MSSQL — [product] 微软的SQL Server数据库
  - Sybase — [product] 一种关系型数据库管理系统
  - DB2 — [product] IBM公司开发的关系型数据库管理系统
  - Informix — [product] IBM公司开发的关系型数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - IIS — [product] 微软公司的Web服务器软件
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
  - FTP — [acronym] aliases=文件传输协议 文件传输协议
  - ASP — [acronym] 微软公司开发的动态网页技术
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - JSP — [acronym] Java服务器页面技术
  - .NET — [product] 微软公司的软件开发框架
  - Perl — [product] 一种编程语言，常用于编写渗透测试脚本
  - Python — [product] 一种广泛使用的编程语言
  - Shell — [concept] 操作系统的命令行解释器
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - 白盒测试 — [concept] 一种渗透测试方法，测试人员拥有系统全部信息。
  - 前期准备阶段 — [concept] 渗透测试服务流程中的准备阶段，包括沟通和授权。
  - 测试阶段实施 — [concept] 渗透测试服务流程中的实施阶段，包括工具辅助和专家渗透。
  - 复测阶段实施 — [concept] 客户整改后进行的回归测试阶段。
  - 成果汇报阶段 — [concept] 整理渗透测试服务输出成果并进行汇报的阶段。
  - ISO — [acronym] 国际标准化组织认证
  - 互联网 — [concept] 全球性的计算机网络系统
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 1.1 基本概念
渗透测试（Penetration Test）是由具备高技能和高素质的安全研究人员发起，通过模拟恶意黑客的攻击方法，来评估计算机网络系统安全的一种方法。
渗透测试服务的目的在于充分挖掘和暴露系统的弱点，网络所有者根据渗透人员提供的渗透测试报告，可以清晰知晓系统中存在的安全隐患和问题。
渗透测试工作往往作为风险评估的一个重要环节，为风险评估提供重要的原始参考数据。
## 1.2 渗透测试与脆弱性评估区别
渗透测试不同于脆弱性评估，而且在实施方式和方向上也与其有着很大的区别。
脆弱性评估是在已知系统上，对已知的弱点进行排查。渗透测试往往是“黑盒测试”或者“灰盒测试”，测试者模拟黑客，不但要在未知系统中发现弱点，而且还要验证部分高危险的弱点，甚至还会挖掘出一些未知的弱点。
## 1.3 渗透测试的必要性
渗透测试利用网络安全扫描工具、安全测试专业软件以及具备丰富测试经验的安全工程师对网络中的重要网络设备，包括服务器、网络设备、安全设备等进行非破坏性质的模拟黑客攻击，旨在入侵系统获取机密信息并将入侵过程和细节反馈给用户。
同时，由于主持渗透测试的测试人员一般都具备丰富的网络安全经验和技能，所以其针对性比常见的脆弱性评估会更强、粒度也会更为细致。
另外，渗透测试的攻击路径及手段不同于常见的安全产品，所以它往往能暴露出一条甚至多条被人们所忽视的威胁路径，从而暴露整个系统或网络的威胁所在。
渗透测试最终的成功一般不是因为某一个系统的某个单一问题所直接引起的，而是由于一系列看似没有关联而且又不严重的缺陷组合而导致的。日常工作中，无论是进行怎么样的传统安全检查工作，对于没有相关经验和技能的管理人员都无法将这些缺陷进
行如此的排列组合从而引发问题，但白山云的渗透测试人员却可以靠其丰富的经验和技能将它们进行串联并展示出来。
## 1.4 客户收益
渗透测试是以第三方角度对客户产品的安全性进行检查，可以让用户了解从外部或内部网络漏洞利用对系统的危害情况。渗透测试可以帮助用户对目前自己的网络、系统、应用的缺陷有相对直观的了解和认识。
对于客户而言，渗透测试可以带来以下收益：
##  明确安全隐患点
渗透测试是一个从空间到面再到点的过程，测试人员模拟黑客的入侵，从外部整体切入最终落至某个威胁点并加以利用，最终对整个网络产生威胁，协助客户发现系统组织中的安全短板以此明确整体系统中的安全隐患点。
##  提高安全意识
如上所述，任何的隐患在渗透测试服务中都可能造成“千里之堤溃于蚁穴”的效果，因此渗透测试服务可有效督促管理人员杜绝任何一处小的缺陷，从而降低整体风险。
##  提高安全技能
在测试人员与用户的交互过程中，可提升用户的技能。另外，通过专业的渗透测试报告，也能为用户提供当前流行安全问题的参考。
## 2.1 政策文件或标准
白山云渗透测试服务将参考下列国内、国际与渗透测试有关的标准进行工作。国内可参考的标准、指南或规范
 ISO/IEC 27001:2013 信息技术-安全技术-信息安全管理体系
 ISO/IEC 13335-1: 2004 信息技术-安全技术-信息技术安全管理指南
 GB/Z 29830.1-2013 信息技术安全保障框架
 ISO/IEC PDTR 19791: 2004 信息技术 安全技术 运行系统安全评估
 GB/T 20984-2007信息安全技术 信息安全风险评估规范
 GB/T 19715.1-2005 信息技术-信息技术安全管理指南
 GB/T 19716-2005 信息技术-信息安全管理实用规则
 GB/T 18336-2001 信息技术-安全技术-信息技术安全性评估准则
 GB/T17859-1999 计算机信息系统安全保护等级划分准则
 GB/T 20984-2007信息安全技术 信息安全风险评估规范
 GB/T 20988-2007 信息系统灾难恢复规范
 GB/Z 20986-2007 信息安全事件分类分级指南
 白山云渗透测试最佳实践
 白山云安全服务工作规范、渗透测试实施规范
## 国际可参考的标准、指南或规范
 信息系统审计标准（ISACA）G3 利用计算机辅助审计技术
 信息系统审计标准（ISACA）G7 应有的职业谨慎
 信息系统审计标准（ISACA）G9 不正当行为的审计考虑
 信息系统审计标准（ISACA）G18 信息系统管理
 信息系统审计标准（ISACA）G19 不正当及非法行为
 信息系统审计标准（ISACA）G33 对网络使用的总体考虑
 CESG (CHECK) IT Health Check 方法
 OWASP OWASP\_Testing\_Guide\_v4
 OWASP OWASP\_Development\_Guide\_2017
 OWASP OWASP\_Top\_10\_2017\_Chinese\_V1.0
 OSSTMM OSSTMM\_Web\_App\_Alpha
 Web 应用安全委员会（WASC）WASC Threat Classification
## 2.2 服务原则
白山云在提供渗透测试服务中，将遵循下列原则。
 保密性原则
保密性原则是渗透测试服务中最重要的原则，它是鼓励客户实施渗透测试服务的心理基础，同时也是对客户隐私权的最大尊重。渗透测试的保密范围，包括实施过程的保密性和输出成果的保密性。对服务过程中获知的任何客户系统信息均属秘密信息，不得泄露给第三方单位或个人，不得利用这些信息进行任何侵害客户的行为；对服务的报告提交不得扩散给未经授权的第三方单位或个人。
##  标准性原则
白山云渗透测试服务将在国家法律、法规允许的范围内进行，特别是遵照并履行《中华人民共和国网络安全法》第三十八条、《中华人民共和国人民警察法》第六条第十二款、《全国人大常委会关于维护互联网安全的决定》、《刑法》第二百八十五条、第二百八十六条等相关规定等。
遵守国内、国际与渗透测试有关的标准进行工作。同时在道德方面，也会严格遵守业界普遍认同的《计算机道德 10 个戒律》、《信息安全职业道德规范》、以及《网络道德的基本原则》。
##  规范性原则
白山云渗透测试服务将按照白山云服务工作规范、白山云云渗透测试实施规范进行严格落实。实施必须由专业的安全研究人员依照规范的操作流程进行，对操作过程和结果要有相应的记录，提供完整的服务报告。
##  可控性原则
可控性原则就是渗透测试服务中对被测试系统造成的可能的各种影响要能够控制得住，既要全面测试，又不能影响生产，服务的工具、方法和过程要在双方认可的范围之内，服务的过程中，避免出现被测试系统运行不稳定，影响生产运行的情况。
##  整体性原则
整体性原则是系统思维方法的一条基本原则。整体原则认为，世界上任何一个有机整体系统，不但内部各组成要素之间是相互联系的，而且系统与外部环境之间也是有机联系的。我们在处理与解决问题时，应当从整体出发，从分析整体内部各组成部分的关系以及整体与外部环境之间的关系入手，去揭示与掌握其整体性质。在原则指导下的渗透测试服务，强调以综合为基础，在综合的控制与指导下，分析发现的安全问题，对分析结果进行恰当的综合。
##  最小影响原则
渗透测试服务工作应尽可能小的影响被测试系统和网络的正常运行，不能对现有系统、网络的运行和业务的正常运行产生显著影响。
## 3.1 服务范围
白山云渗透测试服务的范围主要包括了操作系统、应用系统、WEB 程序和网络设备。操作系统包括：
Windows、发行版 Linux、AIX、Solaris、FreeBSD 等主流系统。
应用系统包括：
Oracle、MySQL、MSSQL、Sybase、DB2、Informix 等主流数据库，Apache、IIS、Tomcat、Weblogic 等主流WEB 服务器，FTP、DNS 等主流应用服务器。
## WEB 程序包括：
ASP、PHP、JSP、.NET、Perl、Python、Shell 等语言编写的WEB 程序。
网络设备包括：
常见厂商的路由器、交换机等设备。
IoT 设备、工业控制系统设备、智能卡、门禁等设备
## 3.2 服务方式
目前，白山云的渗透测试服务根据测试的位置不同可以分为内部测试和外部测试； 根据测试的方法不同分为黑盒测试、白盒测试、灰盒测试三类；根据服务的周期不同分为单次服务和年度服务两种类型。
## 3.2.1 内部测试和外部测试
内部测试是指经过用户授权后，测试人员到达用户工作现场，根据用户期望测试的目标直接接入到用户的办公网络甚至业务网络中。这种测试的好处就在于免去了测试人员从外部绕过防火墙、入侵保护等安全设备的工作。一般用于检测内部威胁源和路径。
外部测试与内部测试相反，测试人员无需到达客户现场，直接从互联网访问用户的某个接入到互联网的系统并进行测试即可。这种测试往往是应用于那些关注门户站点的用户，主要用于检测外部威胁源和路径。
##  黑盒测试
黑盒测试又被称为所谓的“Zero-Knowledge Testing”，渗透者完全处于对系统一无所知的状态，通常这类型测试，最初的信息获取来自于 DNS、Web、Email 及各种公开对外的服务 。器。
##  白盒测试
白盒测试与黑箱测试恰恰相反，测试者可以通过正常渠道向被测单位取得各种资料，包括网络拓扑、员工资料甚至网站或其它程序的代码片断，也能够与单位的其它员工（销售、 程序员、管理者……）进行面对面的沟通。这类测试的目的是模拟企业内部雇员的越权操作。
##  灰盒测试
灰盒测试也叫作隐秘测试，隐秘测试是对被测单位而言的，通常情况下，接受渗透测试的单位网络管理部门会收到通知：在某些时段进行测试。因此能够监测网络中出现的变化。但隐秘测试则被测单位也仅有极少数人知晓测试的存在，因此能够有效地检验单位中的信息安全事件监控、响应、恢复是否符合预期应急响应效果。
## 3.2.3 单次服务和年度服务
单次服务是指白山云一次性为客户的被测系统提供渗透测试服务，服务完成后提交测试报告并指导客户进行问题修复。单次服务仅能够就目前可能存在的各种安全问题展开测试，对于一些将来可能会暴露出来的安全问题无能为力。
年度服务是指白山云以一定的时长（可以是半年、年等）为单位向客户提供有限次数（每月/双月/季度/半年）的渗透测试服务，每次测试均会提供详细的渗透报告。年度服务能够持续跟进系统的安全情况，在服务期限内最大限度保证系统的安全。
## 3.3 服务流程
白山云渗透测试服务主要分为四个阶段，包括测试前期准备阶段、测试阶段实施、复测阶段实施以及成果汇报阶段：
##  前期准备阶段
在实施渗透测试工作前，技术人员会和客户对渗透测试服务相关的技术细节进行详细沟通。由此确认渗透测试的方案，方案内容主要包括确认的渗透测试范围、测试来源(IP)、最终对象、测试方式、测试要求的时间等内容。同时，客户签署渗透测试授权书。
##  测试阶段实施
在测试实施过程中，白山云测试人员首先使用自动化的安全扫描工具，完成初步的信息收集、服务判断、版本判断、补丁判断等工作。
然后由人工的方式对安全扫描的结果进行人工的确认和分析。并且根据收集的各类信息进行人工的进一步渗透测试深入。
结合自动化测试和人工测试两方的结果，并且提供双组人员进行测试，测试人员需汇总整理渗透测试服务的输出结果并编制渗透测试报告，最终提交客户和对报告内容进行沟通。
##  复测阶段实施
在经过第一次渗透测试报告提交和沟通后，等待客户针对渗透测试发现的问题整改或加固。经整改或加固后，测试人员进行回归测试，即二次复测。复测结束后提交给客户复测报告和对复测结果进行沟通。
##  成果汇报阶段
根据一次渗透测试和二次复测结果，整理渗透测试服务输出成果，最后汇报项目领导
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.