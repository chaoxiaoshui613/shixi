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

Document: 白山云零信任Access2.0.pdf [part 4]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 售后服务 — [concept] 售后服务，指产品售后的支持服务。
  - 产品托管 — [concept] 产品托管，指将产品托管给服务商管理。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 重保护航 — [concept] 重保护航，指重要活动期间的安全保障服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 重保 — [concept] 重大活动安全保障服务
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 网络加速 — [concept] 提升网络传输速度的技术
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全加固 — [concept] 提升系统安全性的措施
  - 红蓝对抗 — [concept] 模拟攻击与防御的网络安全演练方式
  - 安全专家团队 — [concept] 由安全专家组成的团队
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 多云 — [concept] 使用多个云服务提供商的环境
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - 访问加速 — [concept] 加速访问速度的功能
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - NG-SIEM — [concept] 下一代安全信息和事件管理，用于安全监控和分析。
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - Serverless — [concept] 一种云计算执行模型，无需管理服务器。
  - 智能DNS — [concept] 智能域名解析服务，优化域名解析。
  - 内容优化 — [concept] 对内容进行优化以提升访问体验。
  - BaishanCanvas平台 — [product] aliases=BaishanCanvas 白山云的核心平台，提供网络、安全、算力能力
  - SASE成熟度能力 — [concept] 对SASE能力的成熟度评估。
  - 零信任安全能力评估 — [concept] 对零信任安全能力的评估。
  - PoP节点 — [concept] 存在点节点，用于网络接入和加速。
  - 加密传输协议 — [concept] 用于加密数据传输的协议。
  - 轻量级客户端 — [product] 轻量级的客户端软件，用于接入网络。
  - SaaS应用加速 — [concept] 对SaaS应用的访问加速服务。
  - 多因子身份验证 — [concept] 使用多种验证方式确认用户身份的安全机制
  - 用户行为分析 — [concept] 分析用户操作行为以发现安全威胁的技术
  - LOG4J2 — [concept] 一个Java日志库，此处指其安全漏洞
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - 零信任安全接入 — [concept] 基于零信任理念的安全访问接入方式
  - 可编程边缘网络 — [concept] 支持编程的边缘网络平台
  - 混合边缘云 — [concept] 结合多种边缘资源的云服务
  - JUMEI.COM — [product] 大型互联网客户名称
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 背景与挑战：
某招聘公司为全国领先职业发展平台，为全国个人用户及企业提供优秀资源服务。“三法”颁布的背景下，对业务安全提出了更高的要求。
外界入侵，内部安全，信息防泄漏等安全威胁不断，将内网作为“可信域”的方式已经无法应对新的挑战。
## 实现价值：
• 借助Access构建以身份为中心的零信任体系，消除网络安全边界，助力全国分支机构及外部合作伙伴安全便捷办公；
• 外部资源收敛攻击面，先认证，再连接，对非法攻击免疫；
• 内部应用资源隐藏，内外网中安全无感访问，替代VPN；
## 某招聘企业消除安全边界，抵御内外安全威胁
构建以身份为中心的零信任安全体系，助力各分支机构及外部合作伙伴安全便捷办公。
## 场景
➊互联网应用攻击面收敛；
➋内网应用便捷安全访问；
➌加强应用访问安全；
## 实现效果
• 资源隐藏，攻击免疫，如log4j2；
• 无感远程办公，提升用户体验；
• 安全加固，多因子身份验证；
• 用户行为分析，全环节联动，随时响应；
• 红蓝对抗中，全方位保障业务安全稳定，取得重大胜利。
## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。
## 背景与挑战：
• 全球十余个区域办公，部分员工经常在外业务，使用传统VPN方式远程办公，安全漏洞多，性能低，频繁升级、兼容性差，体验糟糕
几十个部门，建设应用及服务50+，且云上云下，各数据中心比较分散，业务使用由个人自行维护，标准不一
## 实现价值：
• 企业逐步摒弃传统VPN方式远程办公，使用Access进行无感远程办公，员工免升级、维护、零安全风险，效率提升3\~5倍
将企业内部资源由云端统一管控，即可实现云上云下等多数据中心协同，员工无需关注复杂的技术，无需手工
## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。
## 某跨国企业无缝高效跨区域协作
办公无边界，安全零信任
## 某跨国企业无缝高效跨区域协作
轻量级客户端将流量牵引至全球边缘云网络，实现企业海内外应用的高效安全访问
覆盖六大洲、海内外 250+ 城市、1000+节点
## 某农业上市公司零信任整体方案
将企业各类边缘敏捷安全地连接到白山云SASE网络，统一进行智能连接、智能优化、网络控制管理
## 中立云安全
多网：支持与多厂家SD-WAN集成；
• 多云：支持对接多家公有云；
一体化安全：开放生态合作，多个领域合作联动，打造全链路一体化零信任安全体系；
## “管家式”安全服务
7\*24安全专家团队全方位立体护航，提供配置代维服务；
一线安服实战经验积累，服务千家政企客户，获高度认可；
## 定制化业务适配
• 敏捷定制：敏捷开发适配客户业务，保障各类业务接入零信任后的业务办公体验；
品牌呈现：支持定制化门户域名、客户端样式等，提供深度品牌化支持；
## 应用访问加速
总部/分支应用定向访问加速，效果提升50%以上；
全球互联网应用及SaaS服务访问加速，效果提升50%以上；
## 7\*24专家服务
汇聚白山云顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可。
售后服务
产品托管
渗透测试
X重保护航
应急响应
白山云7\*24业务护航，平台级联防联控，敏捷易扩展
## SaaS应用加速
• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问
• 采用白山云自有加密传输协议，全程加密，保障数据安全
## 突尼斯 跨境应用加速
• 跨境应用加速服务，覆盖全球
• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼
• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务
## 2021年可信云，白山云获评：
先进级
广域网用户零信任访问代表厂商
AAA级
## ABISHAN CLOUD
贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获
2021数字化赋能千行百业优秀解决方案
信息化建设服务平台二〇二一年十二月
白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自
## 04关于白山
白山公司情况
## 关于白山
白山成立于2015年，作为国内领先的边缘云服务提供商，白山云科技通过打造面向开发者的可编程边缘网络，提供基于Serverless的中立、安全、快速、强大的混合边缘云服务。边缘云平台围绕基础设施、安全、开发者引擎三大产品线，构建CDN、智能DNS、SD-WAN、内容优化、WAF、DDoS防护、零信任安全接入、NG-SIEM、API全生命周期管理、应用集成编排等核心功能。
目前，我们已建立了遍布全球的边缘网络，超过1000个边缘节点，遍布海内外城市250+，每日处理全球请求数5000亿+，已覆盖互联网、政府、电商、游戏、能源交通、金融、制造、医疗、地产等众多行业，为1000+家企业客户提供安全可靠的高性能服务。
## 数字白山
5G/loT时代，让世界每一台设备都能高质量的连接
8
8地办公：北京、上海、深圳、广州、厦门、贵阳、西雅图、新加坡
700+ 
复合型创新人才结构，包括：各大一线云厂 
商、海外等人
67.6%技术人员占比
400+ 已提交专利申请
203已获得专利
5000亿+每日处理全球请求数5000亿+
## 大型互联网
JUMEI.COM
## Thanks
A 白山云科技BAISHANCLOUD
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.