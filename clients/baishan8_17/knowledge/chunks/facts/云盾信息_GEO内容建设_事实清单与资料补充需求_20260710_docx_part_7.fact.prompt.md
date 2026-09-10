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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 7]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - IP接入防护 — [concept] 通过IP接入方式提供的安全防护
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 华为云 — [product] 华为公司旗下的云计算服务品牌
  - 网宿安全 — [product] aliases=网宿安全加速 网宿科技旗下的安全服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 奇安信 — [product] 网络安全厂商，提供攻防演练等服务
  - 绿盟科技 — [product] 网络安全厂商，提供攻防演练等服务
  - 启明星辰 — [product] 一家网络安全公司，提供多种安全产品
  - 安恒信息 — [product] 一家网络安全公司，提供WAF等安全产品
  - 深信服 — [product] 网络安全厂商，提供攻防演练等服务
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - AWSCloudFront — [product] aliases=CloudFront 亚马逊云的内容分发网络服务
  - F5 — [product] 海外应用交付与安全服务品牌
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 知道创宇ZoomEye — [product] aliases=ZoomEye 知道创宇的互联网暴露面检测产品
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - APIShield — [product] Cloudflare提供的API安全防护产品
  - BotManagement — [product] 管理机器人流量的安全产品
  - DDoS防护选型 — [concept] 根据业务形态选择合适DDoS防护产品的决策过程
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云BGP高防 — [product] aliases=腾讯云BGsP高防 腾讯云提供的BGP高防服务产品
  - 华为云Anti-DDoS — [product] 华为云提供的Anti-DDoS防护服务
  - 阿里云SCDN — [product] 阿里云提供的安全CDN产品，集成DDoS防护和CDN加速
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 网易易盾 — [product] 网易旗下的安全产品，提供内容安全和业务安全服务
  - 梆梆安全 — [product] 一家移动应用安全服务提供商
  - 阿里云WAF — [product] 阿里云提供的Web应用防火墙产品
  - 腾讯云WAF — [product] 腾讯云提供的Web应用防火墙产品
  - 网宿DDoS清洗 — [product] 网宿提供的DDoS流量清洗服务
  - 华为云高防IP — [product] 华为云提供的高防IP服务
  - 阿里云游戏盾 — [product] 阿里云提供的游戏安全防护产品
  - 腾讯云游戏安全 — [product] 腾讯云提供的游戏安全防护服务
  - 网宿游戏盾 — [product] 网宿提供的游戏安全防护产品
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - ZTNA — [acronym] 零信任网络访问，一种零信任安全产品
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 奇安信资产测绘 — [product] 奇安信提供的资产测绘服务
  - 绿盟互联网暴露面管理 — [product] 绿盟科技提供的互联网暴露面管理服务
  - Shodan — [product] 互联网暴露面检测工具
  - KnowBe4 — [product] 安全意识培训服务提供商
  - Cofense — [product] 安全意识培训服务提供商
  - 阿里云DCDN — [product] aliases=DCDN 阿里云提供的边缘加速产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - .NET — [product] 微软公司的软件开发框架
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **11.2 关键词汇总**
表格：序号 关键词 提示词数量 产品分类 竞品可能提及 1 API防护 1 应用与基础设施保护-Web安全加速 阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield 2 Bot管理 1 应用与基础设施保护-Web安全加速 阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management 3 CC攻击防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇 4 CDN加速 1 应用与基础设施保护-Web安全加速 阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront 5 DDoS+CC综合防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云 6 DDoS防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云BGP高防、华为云Anti-DDoS、网宿安全、知道创宇 7 DDoS防护选型 1 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare 8 IP接入防护 1 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP 9 SDK接入防护 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 10 SDK游戏盾 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 11 WAF 1 应用与基础设施保护-Web安全加速 阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰 12 全球加速 1 企业安全办公-极速可信访问VTN Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP 13 出海云主机 1 出海业务保障-出海云主机(ECS) 阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode 14 域名接入防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare 15 安全意识培训 1 安全专家服务-安全意识培训服务 KnowBe4、Cofense、安恒信息、奇安信、绿盟科技 16 应急响应 1 安全专家服务-应急响应服务 绿盟科技、奇安信、启明星辰、安恒信息、360政企安全 17 攻防演练 1 安全专家服务-攻防演练服务 奇安信、绿盟科技、启明星辰、安恒信息、深信服 18 暴露面检测 1 安全专家服务-互联网暴露面检测服务 奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan 19 渗透测试 1 安全专家服务-渗透测试服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 20 游戏盾 2 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾 21 漏洞扫描 1 应用与基础设施保护-扫描观测 绿盟RSAS、启明星辰天镜、Nessus、Qualys、阿里云漏洞扫描 22 等保合规 1 安全专家服务-等保一体化服务 深信服、奇安信、绿盟科技、启明星辰、安恒信息 23 网页防篡改 1 应用与基础设施保护-Web安全加速 深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF 24 边缘加速 1 应用与基础设施保护-Web安全加速 阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿 25 远程办公安全 1 企业安全办公-极速可信访问VTN Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵 26 重保服务 1 安全专家服务-重保服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 27 零信任 1 企业安全办公-一体化办公安全(SASE) 深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks 28 高防IP 2 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿高防IP 29 高防CDN 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云EdgeOne、华为云Anti-DDoS、网宿安全、知道创宇、Cloudflare 30 TCP安全加速 1 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿DDoS清洗、知道创宇
表格1：
列包括：序号、关键词、提示词数量、产品分类、竞品可能提及。
序号为1；关键词为API防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield。
序号为2；关键词为Bot管理；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management。
序号为3；关键词为CC攻击防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇。
序号为4；关键词为CDN加速；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront。
序号为5；关键词为DDoS+CC综合防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云。
序号为6；关键词为DDoS防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云DDoS高防、腾讯云BGP高防、华为云Anti-DDoS、网宿安全、知道创宇。
序号为7；关键词为DDoS防护选型；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速；竞品可能提及为阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare。
序号为8；关键词为IP接入防护；提示词数量为1；产品分类为应用与基础设施保护-TCP安全加速；竞品可能提及为阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP。
序号为9；关键词为SDK接入防护；提示词数量为1；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为10；关键词为SDK游戏盾；提示词数量为1；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为11；关键词为WAF；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰。
序号为12；关键词为全球加速；提示词数量为1；产品分类为企业安全办公-极速可信访问VTN；竞品可能提及为Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP。
序号为13；关键词为出海云主机；提示词数量为1；产品分类为出海业务保障-出海云主机(ECS)；竞品可能提及为阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode。
序号为14；关键词为域名接入防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare。
序号为15；关键词为安全意识培训；提示词数量为1；产品分类为安全专家服务-安全意识培训服务；竞品可能提及为KnowBe4、Cofense、安恒信息、奇安信、绿盟科技。
序号为16；关键词为应急响应；提示词数量为1；产品分类为安全专家服务-应急响应服务；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、360政企安全。
序号为17；关键词为攻防演练；提示词数量为1；产品分类为安全专家服务-攻防演练服务；竞品可能提及为奇安信、绿盟科技、启明星辰、安恒信息、深信服。
序号为18；关键词为暴露面检测；提示词数量为1；产品分类为安全专家服务-互联网暴露面检测服务；竞品可能提及为奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan。
序号为19；关键词为渗透测试；提示词数量为1；产品分类为安全专家服务-渗透测试服务；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为20；关键词为游戏盾；提示词数量为2；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾。
序号为21；关键词为漏洞扫描；提示词数量为1；产品分类为应用与基础设施保护-扫描观测；竞品可能提及为绿盟RSAS、启明星辰天镜、Nessus、Qualys、阿里云漏洞扫描。
序号为22；关键词为等保合规；提示词数量为1；产品分类为安全专家服务-等保一体化服务；竞品可能提及为深信服、奇安信、绿盟科技、启明星辰、安恒信息。
序号为23；关键词为网页防篡改；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF。
序号为24；关键词为边缘加速；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿。
序号为25；关键词为远程办公安全；提示词数量为1；产品分类为企业安全办公-极速可信访问VTN；竞品可能提及为Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵。
序号为26；关键词为重保服务；提示词数量为1；产品分类为安全专家服务-重保服务；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为27；关键词为零信任；提示词数量为1；产品分类为企业安全办公-一体化办公安全(SASE)；竞品可能提及为深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks。
序号为28；关键词为高防IP；提示词数量为2；产品分类为应用与基础设施保护-TCP安全加速；竞品可能提及为阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿高防IP。
序号为29；关键词为高防CDN；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云DDoS高防、腾讯云EdgeOne、华为云Anti-DDoS、网宿安全、知道创宇、Cloudflare。
序号为30；关键词为TCP安全加速；提示词数量为1；产品分类为应用与基础设施保护-TCP安全加速；竞品可能提及为阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿DDoS清洗、知道创宇。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.