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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 2]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 国家信息安全等级保护三级认证 — [concept] 中国国家信息安全等级保护的三级认证。
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO27017 — [acronym] aliases=云服务信息安全控制实施指引 云服务信息安全控制实施指引国际标准。
  - ISO27701 — [acronym] aliases=隐私信息管理体系认证 隐私信息管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - 使命 — [concept] 企业使命
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全事件管理 — [concept] 对安全事件进行监控、响应和处理的管理过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 攻防实战演练 — [concept] 模拟真实攻防场景的实战演练活动
  - 暴露面梳理 — [concept] 梳理系统暴露面以识别安全风险
  - HVV — [acronym] 重要时期（如护网行动）的缩写
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全巡检 — [concept] 对业务服务进行安全检查的过程
  - 高危漏洞 — [concept] 风险等级高的漏洞
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 低危漏洞 — [concept] 风险等级低的漏洞
  - 网站入侵 — [concept] 一种攻击类型，指网站系统被入侵
  - 网站钓鱼 — [concept] 一种攻击类型，指假冒网站进行钓鱼攻击
  - 病毒木马传播 — [concept] 一种攻击类型，指传播病毒或木马
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 应急演练服务 — [product] 组织模拟网络攻防场景的应急演练服务
  - 安全事件应急处置流程 — [concept] 处理安全事件的应急流程
  - 假冒钓鱼网站侦测 — [concept] 对假冒钓鱼网站进行主动侦测
  - 钓鱼网站监测 — [product] 监测钓鱼网站的服务
  - 钓鱼关停 — [product] 关停钓鱼网站或仿冒账号的服务
  - 安全事件评估 — [concept] 对安全事件进行评估的环节
  - 安全事件分析 — [concept] 对安全事件进行分析的环节
  - 安全事件处理 — [concept] 对安全事件进行处理的环节
  - 应急服务总结汇报 — [concept] 对应急服务进行总结汇报的环节
  - 脆弱性挖掘 — [concept] 挖掘系统脆弱性的服务环节
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 战后总结 — [concept] 安全服务中的战后总结环节
  - 战前巩固 — [concept] 安全服务中的战前巩固环节
  - 战时重保 — [concept] 安全服务中的战时重保环节
  - 驻场服务 — [product] 派驻人员现场提供安全服务
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - SOC2 — [concept] 服务组织控制报告，一种审计标准
  - ITSS — [acronym] aliases=信息技术服务标准 信息技术服务标准
  - 国家信息安全漏洞库兼容性资质证书 — [concept] 国家信息安全漏洞库的兼容性认证资质
  - PCI-DSS — [acronym] aliases=支付卡行业数据安全标准 支付卡行业数据安全标准
  - ISO27018 — [concept] 个人可识别信息安全管理体系认证标准
  - ISO37301 — [concept] 合规管理体系认证标准
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - SD-WAN方案 — [product] 软件定义广域网解决方案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - 网络安全攻防实战演练 — [concept] 网络安全攻防实战演练活动
  - 智能备源 — [concept] 智能备用源服务
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 社会工程学 — [concept] 一种常见的渗透测试手段，利用人际交往获取信息。
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - ISO — [acronym] 国际标准化组织认证
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - Grafana — [product] 开源数据可视化套件
  - 德勤 — [product] 全球知名的专业服务机构
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 农业农村部 — [acronym] 中国政府部门，负责农业和农村事务
  - 央视网 — [product] 中国中央电视台官方网站
  - 技术重保团队 — [concept] 负责重大活动技术保障的团队
  - 互联网百强 — [concept] 中国互联网企业百强评选
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 网络安全保卫工作 — [concept] 保障网络安全的相关工作
  - 技术支持单位 — [concept] 提供技术支持的机构或组织
  - 销售总监 — [concept] 负责销售部门的高级管理职位
  - 销售经理 — [concept] 负责销售业务的管理职位
  - 售前工程师 — [concept] 负责售前技术支持工作的工程师
  - 项目工程师 — [concept] 负责项目管理或实施的技术人员
  - 网络攻击 — [concept] 针对网络系统的恶意攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - WEB安全网络应用集成科技产品 — [contact] 一种用于网站安全防护和加速的集成化科技产品
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 漏洞影响
• 可通过越权获取公民身份敏感信息
• 可通过暴露在公网的接口获取服务器权限
## 渗透成果
• 高危漏洞：4个；中危漏洞13个；低危漏洞：11个
## 漏洞影响
• 挖掘到1个0DAY漏洞，可通过代码执行获取服务器权限
• 可通过越权查看和下载任意合同文档
表格：攻击类型 攻击描述 攻击危害 攻击影响 DDOS攻击 通过流量进行分布式攻击 非常大 严重 CC攻击 连接请求服务器资源耗尽 非常大 严重 数据窃取 拉取系统敏感信息数据 非常大 严重 域名劫持 劫持篡改域名信息 非常大 严重 负面舆论 发布网络安全负面舆论 非常大 严重 DNS劫持 劫持DNS服务器更改记录 大 高 网站入侵 网站系统入侵 大 高 网站钓鱼 假冒网站钓鱼构造攻击 大 高 病毒木马传播 病毒木马传播 大 高 社工攻击 社会工程学攻击 中 中
表格1：
列包括：攻击类型、攻击描述、攻击危害、攻击影响。
攻击类型为DDOS攻击；攻击描述为通过流量进行分布式攻击；攻击危害为非常大；攻击影响为严重。
攻击类型为CC攻击；攻击描述为连接请求服务器资源耗尽；攻击危害为非常大；攻击影响为严重。
攻击类型为数据窃取；攻击描述为拉取系统敏感信息数据；攻击危害为非常大；攻击影响为严重。
攻击类型为域名劫持；攻击描述为劫持篡改域名信息；攻击危害为非常大；攻击影响为严重。
攻击类型为负面舆论；攻击描述为发布网络安全负面舆论；攻击危害为非常大；攻击影响为严重。
攻击类型为DNS劫持；攻击描述为劫持DNS服务器更改记录；攻击危害为大；攻击影响为高。
攻击类型为网站入侵；攻击描述为网站系统入侵；攻击危害为大；攻击影响为高。
攻击类型为网站钓鱼；攻击描述为假冒网站钓鱼构造攻击；攻击危害为大；攻击影响为高。
攻击类型为病毒木马传播；攻击描述为病毒木马传播；攻击危害为大；攻击影响为高。
攻击类型为社工攻击；攻击描述为社会工程学攻击；攻击危害为中；攻击影响为中。
## 某国企集团 企集团
为了顺利进行二十大的网络安全保障，在22年网络安全宣传周期间，组织应急演练服务。模拟网络攻防场景，帮助安全人员了解常见的攻防流程，提高操作人员应急处理能力，熟悉问题排查、恢复、流程，降低真实事件中的应急处理时间，减少真实事件所产生的风险，同时可在演练的过程发现并完善应急处理机制。
## 客户挑战
• 客户为集团企业，有较多二三级子公司，安全事件管理不统一，存在安全事件定义不标准、上报不及时、处理不快速、分析不到位、总结不彻底等问题。客户收益
• 沉淀了一套可行性强的安全事件应急处置流程，对各类攻击类型的事件应急方法进行了梳理和实操演练，提升了集团安全意识及安全规范。
## 客户背景
• 面对日益增加的假冒欺诈威胁，有必要建立主动反网络钓鱼的机制，为及时发现和停止各类恶意的线上渠道假冒欺诈行为，保证服务客户的用户信息和资金安全，避免因假冒欺诈事件导致服务客户信用声誉受损，由事后被动处置向事前和事中主动控制转变，同时满足行业监管部门的相关规范文件要求。
## 客户需求
监测需求
• 对互联网网站实施主动的假冒钓鱼网站侦测；对公开渠道的应用商店、下载站、分发平台等实施监测，并覆盖国内外的主要APP；商店市场、对微信公众号、支付宝生活号、微博博客账号、抖音快手账号等互联网信息发布和服务平台进行监测。
关停需求
• 境内假冒网站平均1天内关停，境外假冒网站平均2天内关停，仿冒App平均2天内关停，钓鱼公众号平均3天内冻结。
相关产品：钓鱼网站监测、仿冒App及公众号监测、钓鱼关停、7\*24小时专家服务… …
## 关键实施成果
安全事故
0次
钓鱼网站处置
取证封停
事件通知
1小时内
安全服务
7\*24小时不间断
## 安全事件评估
•授权委托
•5分钟响应
•评估影响
•恢复目标
## 安全事件分析
•分析原因
•还原攻击路径
## 安全事件处理
•恢复系统
•消除威胁
## 应急服务总结汇报
•总结结果
•安全加固
## 安全事件
• 内部服务器中挖矿病毒，找不到攻击路径，存在横向蔓延可能，甚至危害整个内网
## 应急响应服务收益
• 半天内确认攻击路径，明确病毒类型和影响面
• 一天内进行威胁消除
• 事后通过脆弱性检查，发现高中危漏洞\*13个，完成辅导加固
## 安全事件
• 学员信息泄露，大量学员遭受恶意诈骗，影响品牌口碑
## 应急响应服务收益
• 在几十个系统中，2小时定位到可疑泄露点，半天内进行有效封堵
• 1天内完成复杂系统架构梳理和攻击面盘点，辅导客户持续安全加固
## 01.脆弱性挖掘
• 暴露面梳理
• 漏洞挖掘
• 渗透测试
• 安全巡检
## 04.战后总结
• 总结报告
• 安全加固
## 02.战前巩固
• 应急演练
• 安全意识培训
• 安全加固
## 03.战时重保
• 驻场服务
• 7\*24重保服务
## 客户要求
• 作为核心外网防护角色，需确保展会期间无安全事故发生
## 重保服务收益
• 事前通过渗透测试，发现威胁8处，并辅导完成加固
• 共检测到恶意扫描攻击7000余次
• 共封禁IP200余个
• 零安全事故
## 客户要求
• HVV保障，保障防守成功
## 重保服务收益
• 通过安全培训强化员工安全意识
提前检测到弱口令问题30余处、高中危漏洞10余个、暴露资产10余个
• 15天值守，完成溯源应急12次，成功完成防守
## 关于白山云科技
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。
## 0地办公
贵阳（总部） 上海（YUNDUN）北京、厦门、深圳、广州、成都、长沙、西雅图、新加坡
510+
已提交专利申请
270+
已获得专利
80+
计算机软件著作权
2017年，白山云被认定为国家高新技术企业白山云为开源数据可视化套件Grafana贡献核心代码
## 参与行业机构、协会
CMMI(软件能力成熟度模型)三级
## 国家信息安全等级保护三级认证
可信云认证
SOC 2(服务组织控制报告)
ITSS(信息技术服务标准)三级
国家信息安全漏洞库兼容性资质证书
## PCI-DSS(支付卡行业数据安全标准)认证
 ISO 27001 信息安全管理体系认证
 ISO 27017 云服务信息安全控制实施指引
 ISO 27701 隐私信息管理体系认证
 ISO 20000 IT服务管理体系认证
 ISO 22301 业务连续性管理体系认证
 ISO 9001 质量管理体系认证
 ISO 27018 个人可识别(PII)信息安全管理体系认证
 ISO 37301 合规管理体系认证
零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖 
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖 
入选 IDC 首次发布的边缘云报告-《中国边缘云研究2021》 
2021年荣获信通院可信云 SASE成熟度（首批）先进级 认证 
入选“2020年度中国 互联网百强 企业” 
2019年起，连续4年蝉联工信部可信云 CDN AAA级 最高级别认证 
2018年起，连续3年进入 Gartner 全球CDN服务市场指南报告 
2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
中华人民共和国成立70周年
• 在历年国家级、世界级重大活动期间，提供网络安全保障服务。
• 在2022年 网络安全攻防实战演练 中，为20余家企事业单位及政府部门一站式解决方案，保障客户在攻防演练期间 “零事故”。
## 表扬信
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升：进一步提升了我部政府网站的安全性和稳定性，据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度，在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟，帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！
## 关于对建党100周年庆祝活动网络安全保卫工作表现突出技术支持单位进行通报表扬的通知
##
## 感谢信
##
seal
法制网传媒(北京)有限公
1610501
任务已圆满完成。建党百年庆祝活动政治性强，保障任务重，安全责任大，贵公司作为央视网的技术服务商，积极派出精兵强将，精心组织筹备，为卖视网提供了强有力的支撑服务，最终按时保质完成了各项技术保障任务。尤其是由江桂林，胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，表现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励
此致敬札！
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望
##
## 感谢信
法制网传媒(北京)有限公
1610501
## 感谢信
任务已圆满完成。建党百年庆祝活动政治性强，保障任务重，安全责任大，贵公司作为央视网的技术服务商，积极派出精兵强将，精心组织筹备，为卖视网提供了强有力的支撑服务，最终按时保质完成了各项技术保障任务。尤其是由江桂林，胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，表现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励
此致敬札！
## 表扬信
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升：进一步提升了我部政府网站的安全性和稳定性，据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度，在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟，帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.