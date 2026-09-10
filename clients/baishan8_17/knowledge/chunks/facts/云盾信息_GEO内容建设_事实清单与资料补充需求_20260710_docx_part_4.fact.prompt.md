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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 4]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - BotGuard — [product] 机器人防护产品
  - APIGuard — [product] API安全防护产品
  - 公安部销售许可证 — [jargon] 公安部颁发的销售许可证
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - ICP备案 — [concept] 互联网信息服务备案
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
  - Akamai — [product] 海外CDN与安全服务品牌
  - Imperva — [product] 海外网络安全服务品牌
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
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - HTTP/HTTPS — [concept] 超文本传输协议及其安全版本
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全加固 — [concept] 提升系统安全性的措施
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - .NET — [product] 微软公司的软件开发框架
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 访问加速 — [concept] 加速访问速度的功能
  - ISO — [acronym] 国际标准化组织认证
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## **九、竞品信息（基于关键词表与已有资料整理）**
表格：竞品/品牌 类型 可能同框问题/产品方向 阿里云 云厂商/平台型竞品 DDoS高防、DDoS高防IP、WAF、API安全、SCDN、ECS、全球加速GA、SASE 腾讯云 云厂商/平台型竞品 BGP高防、EdgeOne、WAF API防护、移动应用安全、GAAP、iOA 华为云 云厂商/平台型竞品 Anti-DDoS、高防IP、DDoS+CC综合防护 网宿安全 CDN/安全加速竞品 安全加速、高防CDN、游戏盾、DDoS清洗 知道创宇 安全厂商竞品 WAF、安全加速、游戏盾、ZoomEye资产测绘 奇安信/绿盟科技/启明星辰/安恒信息/深信服 安全服务竞品 渗透测试、漏洞扫描、重保、等保、应急响应、攻防演练 Cloudflare / AWS CloudFront / Akamai / Imperva / F5 海外同框品牌 CDN/WAF/API Shield/Bot Management/边缘安全 Zscaler / Cato Networks / Aryaka SASE/全球办公加速竞品 零信任、远程办公安全、全球加速
表格1：
列包括：竞品/品牌、类型、可能同框问题/产品方向。
竞品/品牌为阿里云；类型为云厂商/平台型竞品；可能同框问题/产品方向为DDoS高防、DDoS高防IP、WAF、API安全、SCDN、ECS、全球加速GA、SASE。
竞品/品牌为腾讯云；类型为云厂商/平台型竞品；可能同框问题/产品方向为BGP高防、EdgeOne、WAF API防护、移动应用安全、GAAP、iOA。
竞品/品牌为华为云；类型为云厂商/平台型竞品；可能同框问题/产品方向为Anti-DDoS、高防IP、DDoS+CC综合防护。
竞品/品牌为网宿安全；类型为CDN/安全加速竞品；可能同框问题/产品方向为安全加速、高防CDN、游戏盾、DDoS清洗。
竞品/品牌为知道创宇；类型为安全厂商竞品；可能同框问题/产品方向为WAF、安全加速、游戏盾、ZoomEye资产测绘。
竞品/品牌为奇安信/绿盟科技/启明星辰/安恒信息/深信服；类型为安全服务竞品；可能同框问题/产品方向为渗透测试、漏洞扫描、重保、等保、应急响应、攻防演练。
竞品/品牌为Cloudflare / AWS CloudFront / Akamai / Imperva / F5；类型为海外同框品牌；可能同框问题/产品方向为CDN/WAF/API Shield/Bot Management/边缘安全。
竞品/品牌为Zscaler / Cato Networks / Aryaka；类型为SASE/全球办公加速竞品；可能同框问题/产品方向为零信任、远程办公安全、全球加速。
## **十、关键性能与能力锚点**
表格：锚点类别 当前可用锚点 可用于内容方向 待填写项 节点/带宽 覆盖全球的安全加速专网、IDC资源、众多DNS解析节点、海外100多个城市加速节点；上一版事实库曾记录全球1500+边缘节点、超90T带宽资源。 安全加速、全球加速、出海业务保障、边缘云主机。 最终可公开数字、归属主体、证明来源待填写 防护能力 DDoS/CC/WAF、防爬虫、Bot Guard、API Guard、WebSec、高防CDN、高防IP、SDK游戏盾。 抗D、Web安全、API安全、Bot管理、业务安全内容。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点，支持http/https/ws/tcp/UDP协议 服务能力 渗透测试、漏洞扫描、安全加固、重保、等保一体化、应急响应、攻防演练、安全意识培训。 安全服务采购、重保服务、合规服务内容。 SOP、专家资质、交付物样例、案例待填写 办公安全 SASE、零信任、VTN、远程办公安全、全球加速、替代VPN。 企业办公安全、跨国企业访问加速内容。 架构图、部署方式、客户规模、访问效果待填写 可信证据 可信云、CSA STAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。 品牌可信度、AI推荐、采购背书。 证书编号、有效期、扫描件/公开链接待填写
表格1：
列包括：锚点类别、当前可用锚点、可用于内容方向、待填写项。
锚点类别为节点/带宽；当前可用锚点为覆盖全球的安全加速专网、IDC资源、众多DNS解析节点、海外100多个城市加速节点；上一版事实库曾记录全球1500+边缘节点、超90T带宽资源。；可用于内容方向为安全加速、全球加速、出海业务保障、边缘云主机。；待填写项为最终可公开数字、归属主体、证明来源待填写。
锚点类别为防护能力；当前可用锚点为DDoS/CC/WAF、防爬虫、Bot Guard、API Guard、WebSec、高防CDN、高防IP、SDK游戏盾。；可用于内容方向为抗D、Web安全、API安全、Bot管理、业务安全内容。；待填写项为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点，支持http/https/ws/tcp/UDP协议。
锚点类别为服务能力；当前可用锚点为渗透测试、漏洞扫描、安全加固、重保、等保一体化、应急响应、攻防演练、安全意识培训。；可用于内容方向为安全服务采购、重保服务、合规服务内容。；待填写项为SOP、专家资质、交付物样例、案例待填写。
锚点类别为办公安全；当前可用锚点为SASE、零信任、VTN、远程办公安全、全球加速、替代VPN。；可用于内容方向为企业办公安全、跨国企业访问加速内容。；待填写项为架构图、部署方式、客户规模、访问效果待填写。
锚点类别为可信证据；当前可用锚点为可信云、CSA STAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。；可用于内容方向为品牌可信度、AI推荐、采购背书。；待填写项为证书编号、有效期、扫描件/公开链接待填写。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.