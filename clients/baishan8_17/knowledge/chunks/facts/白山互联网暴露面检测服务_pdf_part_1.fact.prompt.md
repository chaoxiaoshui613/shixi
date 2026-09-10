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

Document: 白山互联网暴露面检测服务.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO27017 — [acronym] aliases=云服务信息安全控制实施指引 云服务信息安全控制实施指引国际标准。
  - ISO27701 — [acronym] aliases=隐私信息管理体系认证 隐私信息管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 攻防实战演练 — [concept] 模拟真实攻防场景的实战演练活动
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 资产收敛 — [concept] 减少和收敛暴露的资产范围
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
  - 应急预案 — [concept] 针对潜在安全事件制定的应对方案
  - 暴露站点 — [concept] 暴露在互联网上的网站资产
  - 高危敏感资产 — [concept] 安全防护脆弱且敏感度高的资产
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 边界资产 — [concept] 企业网络边界上的资产，可能成为安全隐患
  - 暴露代码 — [concept] 暴露在互联网上的源代码文档
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - ISO27018 — [concept] 个人可识别信息安全管理体系认证标准
  - ISO37301 — [concept] 合规管理体系认证标准
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - SD-WAN方案 — [product] 软件定义广域网解决方案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - 网络安全攻防实战演练 — [concept] 网络安全攻防实战演练活动
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 社会工程学 — [concept] 一种常见的渗透测试手段，利用人际交往获取信息。
  - 代码审计 — [concept] 对源代码进行安全审查以发现漏洞的过程
  - 关键信息基础设施 — [concept] 国家网络安全法中的概念，指对国家安全、经济等至关重要的信息基础设施
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - ISO — [acronym] 国际标准化组织认证
  - IT资产 — [concept] 企业暴露在互联网上的信息技术资产
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 平台代码 — [concept] 平台源代码，作为暴露面检测对象
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 云盘 — [concept] 云存储服务，作为暴露面检测对象
  - 社区 — [concept] 网络社区，作为暴露面检测对象
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - IaaS — [acronym] 基础设施即服务，云服务的一种模式
  - PaaS — [acronym] 平台即服务，云服务的一种模式
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 关键信息基础设施安全保护要求 — [jargon] 针对关键信息基础设施的安全保护国家标准
  - 个人信息保护法 — [concept] 中国关于个人信息保护的法律
  - 数据安全法 — [concept] 中国关于数据安全的法律
  - 信息泄露告警 — [concept] 对信息泄露事件发出的警告
  - 疑似泄露代码校验 — [concept] 对疑似泄露的代码进行验证
  - 疑似文档校验 — [concept] 对疑似泄露的文档进行验证
  - 疑似信息系统校验 — [concept] 对疑似暴露的信息系统进行验证
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 代码托管平台 — [concept] 用于托管源代码的在线平台
  - 网络拓扑图 — [concept] 展示网络设备连接关系的图示
  - Grafana — [product] 开源数据可视化套件
  - 德勤 — [product] 全球知名的专业服务机构
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 互联网百强 — [concept] 中国互联网企业百强评选
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 等保咨询 — [contact] 提供等级保护相关的咨询服务
  - 暴露邮箱 — [contact] 暴露在互联网上的员工邮箱账号
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 白山互联网暴露面检测服务
2023年6月12日
利密， 
01 白山YUNDUN安全服务体系 
互联网暴露面检测服务介绍 
03 关于白山 
利密， 
密，
## 01 白山YUNDUN安全服务体系
表格：服务分类 安全服务 服务介绍 咨询规划类 等保一体化服务 帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。 白山云科技安全评估类CLOU 互联网暴露面检测服务 对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。 漏洞扫描服务 基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。 渗透测试服务 渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B 反钓鱼监测和关停服务 站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。 安全巡检与加固服务 针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。 攻防演练服务D 模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。 重保应急类 重保服务 重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。 应急响应服务 事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN 培训类 安全意识培训 种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。
表格1：
列包括：服务分类、安全服务、服务介绍。
服务分类为咨询规划类；安全服务为等保一体化服务；服务介绍为帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。。
服务分类为白山云科技安全评估类CLOU；安全服务为互联网暴露面检测服务；服务介绍为对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。。
服务分类为漏洞扫描服务；安全服务为基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。。
服务分类为渗透测试服务；安全服务为渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B。
服务分类为反钓鱼监测和关停服务；安全服务为站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。。
服务分类为安全巡检与加固服务；安全服务为针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。。
服务分类为攻防演练服务D；安全服务为模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。。
服务分类为重保应急类；安全服务为重保服务；服务介绍为重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。。
服务分类为应急响应服务；安全服务为事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN。
服务分类为培训类；安全服务为安全意识培训；服务介绍为种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。。
## 影子资产和边界资产成为巨大安全隐患
 云的广泛应用：94%的企业在使用云服务，导致接入节点大幅增多，基础外围防护设备难以全面覆盖
IaaS和PaaS的大量使用：例如云存储、容器
远程办公大量普及：导致接入点、设备的大量增加
 内部管理不严谨：代码泄露、文档泄露、员工信息泄露
影子资产和边界资产大量增加
对已知资产执行风险评估很容易但很难跟踪未知的数字资产。
UNMANAGED ASSETS
企业公开暴露的资产比预期的多 30%-80%每一个影子资产和边界资产都成为单一风险点
## 影子资产
通过影子资产可进入内网，内网沦陷
## 文档和员工信息泄露
可进行社工和钓鱼
## 源站服务器IP泄露
可直接绕过防护
可进行DDOS攻击
## 源代码泄露
通过泄露的源代码，可进行代码审计，为攻击提供最新的利用方式（0Day）
首页 | 宪法 | 人大机构 | 栗战书委员长 | 代表大会会议 | 常委会会议 | 委员长会议 | 权威发布 | 立法 | 监督 | 代表对外交往|选举任免 | 法律研究 |理论|机关工作|地方人大|图片|视频|直播| 专题|资料库 |国旗|国歌|国徽
当前位置：首页
中华人民共和国个人信息保护法(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
 对数据泄露进行：监测、预警、研判、应急、防止危害扩大等要求
来源：中国人大网浏览字号：大中小
2021年08月20日16:53:44
ICS 35.030 
CSS L .80
中华人民共和国国家标准GB/T 39204—2022
## 信息安全技术关键信息基础设施安全保护要求
Information security technology— Cybersecurity requirements for critical information infrastructure protection
 最高处以1000万元罚款、吊销营业执照、追究法律责任
《中华人民共和国个人信息保护法》2021年11月1日起实施：
 履行部门具有保护职责，对信息泄露要有汇报、通知、应急、减轻危害等预案
 最高处以5000万元/上一年5%营业额罚款、吊销营业执照、追究法律责任
首页 | 宪选 | 人大机构 | 票战书委员长 | 代表大会会议 | 常要会会议 | 爱员长会议 | 权感发布 | 立法 | 监督 | 代表对外交往 | 选举任免 | 法律研究 | 理论 | 机关工作 | 地方人大 | 图片 | 视频 | 直婚 | 专题 | 资科库 | 国旗 | 国歌 | 国徽
当前位置：首页
中华人民共和国主席令
来源：中国人大网浏览字号：大中小
2021年06月10日17:42:04
第八十四号
《中华人民共和国数据安全法》已由中华人民共和国第十三届全国人民代表大会常务委员会第二十九次会议于2021年6月10日通过，现予公布，自2021年9月1日起施行。
中华人民共和国主席习近平2021年6月10日
## 《关键信息基础设施安全保护要求》2022年10月12日发布，2023年5月1日起实施：
第十章：主动防御，10.1节：收敛暴露面
##  收敛暴露面要求包括：
a） 应识别和减少互联网和内网资产的互联网协议地址、端口、应用服务等暴露面，压缩互联网出口数量
b） 应减少对外暴露组织架构、邮箱账号、组织通信录等内部信息，防范社会工程学攻击；
c） 不应在公共存储空间（例如∶代码托管平台、文库、网盘等）存储可能被攻击者利用的技术文档。例如∶网络拓扑图、源代码、互联网协议地址规划等。
## 互联网暴露面检测服务
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。
## 周期性进行进行暴露面检测服务
检测逻辑和流程
## 专家服务
 疑似泄露代码校验
疑似文档校验
 疑似信息系统校验
信息泄露告警
通过暴露面检测服务，按建议进行暴露面收敛可以指数倍数提升攻击者的攻击成本。
## 影子资产
收敛和关闭
## 疑似和仿冒网站
需对外服务资产
进行关停和下线处置
加入安全防护
敏感信息
发生泄露事件进行快速发现和遏制处置
## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。
## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。
## 三、客户收益
露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+ 暴露 站点 暴
30+高危敏感站点
1000+影子资 产、边界资产
200+ 暴露 邮箱
500+暴露代码
## 关于白山
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。
## 600+ 复合型创新人才
64.6%
技术人员占比
## 10地办公
贵阳（总部） 上海（YUNDUN）
北京、厦门、深圳、广州、成都、长沙、
西雅图、新加坡
## 科研实力与行业影响
510+
270+
已提交专利申请
已获得专利
80+
计算机软件著作权
• 2017年，白山云被认定为国家高新技术企业
• 白山云为开源数据可视化套件Grafana贡献核心代码
## 认证资质
• ISO 27001 信息安全管理体系认证
• ISO 27017 云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018 个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证
## 屡获权威认证
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
• SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
• 入选 IDC 首次发布的边缘云报告-《中国边缘云研究2021》
• 2021年荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 入选“2020年度中国 互联网百强 企业”
• 2019年起，连续4年蝉联工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续3年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
• 在历年国家级、世界级重大活动期间，提供网络安全保障服务。
• 在2022年 网络安全攻防实战演练 中，为20余家企事业单位及政府部门一站式解决方案，保障客户在攻防演练期间 “零事故”。
## 来自客户的认可
##
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.