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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 模拟钓鱼 — [concept] 模拟钓鱼攻击以检验安全培训效果的方法
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 整改加固 — [concept] 对安全问题整改和加固的过程
  - 白山YUNDUN安全服务 — [product] aliases=白山YUNDUN安全服务体系 白山云科技提供的安全服务整体体系
  - 漏洞扫描服务 — [product] 基于漏洞库对主机、数据库、应用系统进行漏洞扫描的服务
  - 反钓鱼监测和关停服务 — [product] 发现和关停反钓鱼网站及仿冒APP的安全服务
  - 安全巡检与加固服务 — [product] 对客户业务进行安全检查并帮助加固的服务
  - 基线检查 — [concept] 检查主机、中间件、数据库、网络设备配置基线的安全检测方法
  - 日志审计 — [concept] 对日志进行审计以识别安全事件和潜在威胁
  - 暴露面梳理 — [concept] 梳理系统暴露面以识别安全风险
  - 漏洞发现 — [concept] 发现系统漏洞的过程
  - HVV — [acronym] 重要时期（如护网行动）的缩写
  - 反钓鱼网站 — [concept] 仿冒合法网站的钓鱼网站
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全巡检 — [concept] 对业务服务进行安全检查的过程
  - 安全防御 — [concept] 防御网络攻击的能力
  - 应急响应能力 — [concept] 应对安全事件的能力
  - 勒索病毒 — [concept] 一种恶意软件，感染后勒索用户
  - 网站篡改 — [concept] 对网站内容进行恶意修改的行为
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 反网络钓鱼安全服务 — [product] 包含反钓鱼网站和仿冒APP发现与关停的一站式服务
  - 钓鱼网站发现服务 — [product] 发现钓鱼、仿冒、侵权、诈骗网站的服务
  - 钓鱼网站关停服务 — [product] 对钓鱼网站进行定位、取证、关停的服务
  - 仿冒APP发现服务 — [product] 发现仿冒、侵权、二次打包、木马、诈骗APP的服务
  - 仿冒APP下架服务 — [product] 对仿冒APP进行调查取证并下架的服务
  - 钓鱼公众号监测服务 — [product] 监测微信公众号、小程序等钓鱼账号的服务
  - 钓鱼公众号冻结服务 — [product] 对钓鱼公众号进行冻结和内容处理的服务
  - 网络钓鱼攻击侦测服务 — [product] 针对客户业务服务进行安全检查的服务
  - 安全巡检&加固服务 — [product] 通过基线检查、日志审计等提供安全加固的服务
  - 攻击面梳理 — [concept] 梳理系统暴露的攻击面
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - IP侦测 — [concept] 通过IP地址侦测钓鱼网站的手段
  - 域名侦测 — [concept] 通过域名侦测钓鱼网站的手段
  - 爬虫侦测 — [concept] 使用爬虫技术侦测仿冒APP或钓鱼公众号的手段
  - 举报侦测 — [concept] 通过用户举报侦测钓鱼内容的手段
  - 域名冻结 — [concept] 冻结钓鱼网站域名的手段
  - 停止解析 — [concept] 停止域名解析以关停钓鱼网站的手段
  - 删除托管 — [concept] 删除钓鱼网站托管内容的手段
  - 页面替换 — [concept] 替换钓鱼网站页面内容的手段
  - 账号冻结 — [concept] 冻结钓鱼公众号账号的手段
  - 资产评估 — [concept] 对组织资产进行梳理和风险评估的过程
  - 红蓝对抗 — [concept] 模拟攻击与防御的网络安全演练方式
  - 威胁态势感知 — [concept] 对网络安全威胁态势的感知能力
  - 备源保护 — [concept] 对备用数据源或资源进行保护的措施
  - 安全交付团队 — [concept] 负责安全服务交付的团队
  - 安全监测团队 — [concept] 负责安全监测的团队
  - 安全专家团队 — [concept] 由安全专家组成的团队
  - 应急处置团队 — [concept] 负责应急处理的团队
  - 应急预案 — [concept] 针对潜在安全事件制定的应对方案
  - 钓鱼演练 — [concept] 模拟钓鱼攻击以提升员工防范意识的演练
  - 暴露站点 — [concept] 暴露在互联网上的网站资产
  - 高危敏感资产 — [concept] 安全防护脆弱且敏感度高的资产
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 边界资产 — [concept] 企业网络边界上的资产，可能成为安全隐患
  - 暴露代码 — [concept] 暴露在互联网上的源代码文档
  - 高危漏洞 — [concept] 风险等级高的漏洞
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 低危漏洞 — [concept] 风险等级低的漏洞
  - 安全事件处理 — [concept] 对安全事件进行处理的环节
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - IT资产 — [concept] 企业暴露在互联网上的信息技术资产
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 平台代码 — [concept] 平台源代码，作为暴露面检测对象
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 云盘 — [concept] 云存储服务，作为暴露面检测对象
  - 社区 — [concept] 网络社区，作为暴露面检测对象
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 疑似泄露代码校验 — [concept] 对疑似泄露的代码进行验证
  - 疑似文档校验 — [concept] 对疑似泄露的文档进行验证
  - 疑似信息系统校验 — [concept] 对疑似暴露的信息系统进行验证
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 等保咨询 — [contact] 提供等级保护相关的咨询服务
  - 暴露邮箱 — [contact] 暴露在互联网上的员工邮箱账号


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 白山YUNDUN安全服务介绍
2023年9月11日
01 白山YUNDUN安全服务体系 
02 安全服务介绍 
03 成功案例 
04 关于白山云科技
# 白山YUNDUN安全服务体系
表格：服务分类 安全服务 服务介绍 咨询规划类 等保一体化服务 帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。 白山云科技监测检测类CLOU 互联网暴露面检测服务 对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。 漏洞扫描服务 基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。 渗透测试服务 渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B 反钓鱼监测和关停服务 站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。 安全巡检与加固服务 针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。 攻防演练服务D 模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。 重保应急类 重保服务 重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。 应急响应服务 事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN 培训类 安全意识培训 种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。
表格1：
列包括：服务分类、安全服务、服务介绍。
服务分类为咨询规划类；安全服务为等保一体化服务；服务介绍为帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。。
服务分类为白山云科技监测检测类CLOU；安全服务为互联网暴露面检测服务；服务介绍为对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。。
服务分类为漏洞扫描服务；安全服务为基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。。
服务分类为渗透测试服务；安全服务为渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B。
服务分类为反钓鱼监测和关停服务；安全服务为站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。。
服务分类为安全巡检与加固服务；安全服务为针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。。
服务分类为攻防演练服务D；安全服务为模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。。
服务分类为重保应急类；安全服务为重保服务；服务介绍为重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。。
服务分类为应急响应服务；安全服务为事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN。
服务分类为培训类；安全服务为安全意识培训；服务介绍为种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。。
## 02安全服务介绍
帮助企业客户通过国家等级保护测评 ，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固
表格：等级 分级定义 适用系统 白云科技BAISAANC 信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益 OUD不重要系统 第二级 信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全 一般重要系统 第三级 信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害 比较重要系统 斗技BAISH第四级HAN OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害 非常重要系统 第五级 信息系统受到破坏后，会对国家安全造成特别严重损害 极度重要系统
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议
监测采集
组织检测
暴露风险检测
报告和辅导
检测逻辑和流程
本组织
系统／应用
域名
公开网络
二级组织
IP
人员信息
服务报告
隐匿网络
疑似泄露代码校验
代码平台
三级组织
端口
安全建议
疑似文档校验
疑似信息系统校验
社区
云盘
定期进行互联网暴露面检测服务，根据建议进行暴露面收敛，可有效提升黑客攻击成本
系基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性
以企业IT资产为核心，提供全面、快速、精准的漏洞扫描及风险监测服务，帮助企业持续地发现暴露在互联网边界上的常见安全风险。
渗透测试服务：通过模拟黑客入侵方式，以人工测试为主，以工具为辅，在保证整个渗透测试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提升服务安全能力
一站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务
表格1：
列包括：等级、分级定义、适用系统。
等级为白云科技BAISAANC；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益；适用系统为OUD不重要系统。
等级为第二级；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全；适用系统为一般重要系统。
等级为第三级；分级定义为信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害；适用系统为比较重要系统。
等级为斗技BAISH第四级HAN；分级定义为OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害；适用系统为非常重要系统。
等级为第五级；分级定义为信息系统受到破坏后，会对国家安全造成特别严重损害；适用系统为极度重要系统。
## 钓鱼网站发现服务
发现内容：钓鱼网站、仿冒网站、侵权网站、诈骗网站等
发现手段：IP侦测、反查侦测、搜索侦测、 域名侦测、举报侦测、衍生侦测等
## 钓鱼网站关停服务
关停内容：定位追踪、调查取证、渠道投诉、 网站关停、持续监控、关停统计等
关停手段：域名冻结、停止解析、删除托管、页面替换等
## 仿冒APP发现服务
发现内容：仿冒APP、侵权APP、二次打包APP、木马APP、诈骗APP等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等
## 仿冒APP下架服务
下架内容：调查取证、渠道投诉、应用下架、持续监控、下架统计等
下架手段：页面关闭、文件删除、内容更正、官方替换等
## 钓鱼公众号监测服务
发现内容：微信公众号、小程序、支付宝生活号、快手抖音账号等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等
## 钓鱼公众号冻结服务
冻结内容：调查取证、渠道投诉、平台冻结、持续监控、冻结统计等
冻结手段：账号冻结、账号更正、内容删除、内容替换等
## 网络钓鱼攻击侦测服务
针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固
基线检查
主机基线 / 中间件基线 / 数据库基线 / 网络设备配置基线
服务报告撰写
安全巡检&加固服务
日志审计
安全事件处理/潜在威胁识别分析
攻击面梳理
安全问题整改加固
服务报告解读
安全扫描
Web扫描 / 主机扫描 / 端口探测
周期性巡检加固
驻场巡检加固
应急巡检加固
攻防演练／重保巡检加固
模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力
重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生
## 目标梳理
协助组织确定保障范围与目标，建立保障队伍，制定方案
## 资产评估
多维度风险评估，重点开展资产梳理、漏洞扫描、基线检查、渗透测试等，减少安全隐患
## 应急演练
支持定制化的红蓝对抗，发现重保的安全不足之处，及时加固处理
永久在线
## 事中检测防御 － 攻击防得住
·远程/现场值守
·资深专家实时应急响应
·健康监控
·每日域名巡检
·日报发送
•CC/DDos防御
·威胁态势感知，主动防御
·备源保护
·7x24小时监测、通告和处置 ·不良内容快速处置，毫秒级生效
## 事后总结加固 － 管理有提升
专家组织攻防演练、回溯总结，回湖事前事中各环节，形成服务报告
对重保期间暴露的已经修复的问题进行总结，提出根本性的解决方案
## 专业的保障团队：
安全交付团队、安全监测团队、安全专家团队、应急处置团队，实时调优防护策略，7\*24小时快速处置突发安全事件。
## 丰富的服务经验：
零事故，圆满完成多项世界级、国家级的重要活动安全保障工作，在应急响应、红蓝对抗、企业安全建设等方向均有深入研究。
## 完善的保障体系：
事前准备、事中应对、事后总结，人机联动，多层次开展保障工作。
在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散
## 事前预案
》
为潜在安全事件做充分的盘点，并指定有效的应急预案
对应急预案进行演练，验证预案的有效性，锻炼内外部组织和人员的应急机制
## 事中 响应
 情况评估、攻击检测
 攻击抑制和根除
 系统恢复和取证
 事件定级和取证
## 事后加固
安全事件处理完毕后，根据汇总的信息进行总结复盘，输出《应急响应服务报告》，提出安全加固提升建议
安全事件发生的一个重要诱因就是员工缺少足够的信息安全意识和防范观念，通过一站式安全意识培训和钓鱼演练，提升员工自我安全意识认知能力
模拟钓鱼海报、手册安全宣传日、周、月活动流程
屏保易拉宝、鼠标垫按组织部门
活动思路
按职能类别
合作伙伴
供应商
钓鱼WiFi特种木马攻击演示
奇妙数据线
反偷拍绵羊墙
一体化、定制化、场景化安全意识培训服务
## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。
## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。
## 三、客户收益
1、输出《互联网暴露面检测服务报告》，客户根据报告中暴露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+暴露站点
30+高危敏感站点
1000+影子资产、 边界资产
200+暴 露邮箱
500+暴露代码
## 渗透成果
• 高危漏洞：2个；中危漏洞9个；低危漏洞：37个
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.