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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 2]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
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
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - 端侧安全防护 — [concept] 终端侧安全防护术语。
  - IP接入防护 — [concept] 通过IP接入方式提供的安全防护
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 海外低延迟服务器 — [product] 提供低延迟访问的海外服务器产品
  - 隐藏源站 — [concept] 隐藏源站IP以增强安全性的技术
  - DNS解析加速 — [concept] 加速DNS解析的服务
  - DNS攻击防护 — [concept] 针对DNS攻击的防护能力
  - 双栈解析 — [concept] 支持IPv4和IPv6双栈的DNS解析能力
  - 灾备解析 — [concept] 用于灾难备份的DNS解析能力
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 安全远程办公方案 — [concept] 保障远程办公安全性的解决方案
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - 全球办公访问加速 — [concept] 为跨国企业提供全球办公访问加速的能力
  - 可信接入 — [concept] 确保接入过程可信的技术概念
  - 全球网络加速 — [concept] 针对全球网络传输的加速能力
  - 海外低延迟云主机 — [concept] 部署在海外、提供低延迟访问的云主机资源
  - 安全加速与抗D模块 — [concept] 提供DDoS防护和加速功能的模块
  - 安全专家服务模块 — [concept] 提供安全专家相关服务的模块
  - TCP协议 — [concept] 传输控制协议，一种网络传输协议
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - SLA — [concept] 服务等级协议，产品参数中的指标
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - IOS — [concept] 苹果公司的移动操作系统。
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 网络加速 — [concept] 提升网络传输速度的技术
  - 高防 — [jargon] 高防IP或高防服务
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 漏洞扫描服务 — [product] 基于漏洞库对主机、数据库、应用系统进行漏洞扫描的服务
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 访问加速 — [concept] 加速访问速度的功能
  - 智能DNS — [concept] 智能域名解析服务，优化域名解析。
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web/TCP/SDK多业务形态防护 — [contact] 针对Web、TCP、SDK等多种业务形态的防护能力
  - Web应用安全模块 — [contact] 提供Web应用层安全防护的模块
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **2.2 核心产品与服务说明**
表格：产品/服务 定位 核心功能/能力 选填项（如可以提供） Web安全加速 网站与Web业务安全加速核心产品 面向有域名网站/业务，承接DDoS防护、CC攻击防护、WAF、网页防篡改、CDN加速、API防护、Bot管理、隐藏源站与边缘加速等内容方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点 SDK安全加速 移动APP/游戏APP端侧安全防护与加速方案 承接无域名APP、移动端DDoS/CC防护、SDK游戏盾、SDK接入防护、游戏APP防护等问题方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，支持PC、安卓、IOS TCP安全加速 TCP协议业务和固定IP业务高防清洗方案 承接高防IP、TCP安全加速、IP接入防护、源站IP暴露被攻击等问题方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，90Tbps带宽储备 DNS安全加速 智能DNS解析与DNS安全防护服务 承接DNS解析加速、DNS攻击防护、双栈解析、灾备解析等内容方向。 不是我们的主流产品，我们一般免费提供给客户，可以作为web安全加速的免费增值项 扫描观测 / Scan+ 网站安全体检与漏洞扫描服务 承接漏洞扫描、安全体检、可用性监测、内容安全监测等问题方向。 漏扫的资料已提供 安全专家服务 企业安全评估、重保与应急响应服务体系 承接渗透测试、重保服务、等保合规、攻防演练、暴露面检测、应急响应、安全意识培训等内容方向。 渗透测试服务周期一般2-7天，可加急 SASE / 一体化办公安全 零信任与安全远程办公方案 承接替代VPN、零信任、远程办公安全、安全接入等问题方向。 架构图、部署方式、客户案例、价格口径待填写 VTN / 极速可信访问 全球办公访问加速与可信接入方案 承接跨国企业全球办公加速、全球网络加速、安全接入等问题方向。 产品边界、节点覆盖、SLA、与SASE关系待填写 出海云主机(ECS) 出海业务海外低延迟云主机资源 承接东南亚、中东、中亚等海外部署、海外低延迟服务器、出海云主机等问题方向。 新加坡、香港、东京、蒙古、哈萨克斯坦、乌兹别克斯坦、巴基斯坦、越南阿塞拜疆、阿联酋沙特阿拉伯、阿曼、伊拉克、尼日利亚、肯尼亚、南非、利比亚、美国、澳大利亚、德国、俄罗斯、巴西
表格1：
列包括：产品/服务、定位、核心功能/能力、选填项（如可以提供）。
产品/服务为Web安全加速；定位为网站与Web业务安全加速核心产品；核心功能/能力为面向有域名网站/业务，承接DDoS防护、CC攻击防护、WAF、网页防篡改、CDN加速、API防护、Bot管理、隐藏源站与边缘加速等内容方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点。
产品/服务为SDK安全加速；定位为移动APP/游戏APP端侧安全防护与加速方案；核心功能/能力为承接无域名APP、移动端DDoS/CC防护、SDK游戏盾、SDK接入防护、游戏APP防护等问题方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，支持PC、安卓、IOS。
产品/服务为TCP安全加速；定位为TCP协议业务和固定IP业务高防清洗方案；核心功能/能力为承接高防IP、TCP安全加速、IP接入防护、源站IP暴露被攻击等问题方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，90Tbps带宽储备。
产品/服务为DNS安全加速；定位为智能DNS解析与DNS安全防护服务；核心功能/能力为承接DNS解析加速、DNS攻击防护、双栈解析、灾备解析等内容方向。；选填项（如可以提供）为不是我们的主流产品，我们一般免费提供给客户，可以作为web安全加速的免费增值项。
产品/服务为扫描观测 / Scan+；定位为网站安全体检与漏洞扫描服务；核心功能/能力为承接漏洞扫描、安全体检、可用性监测、内容安全监测等问题方向。；选填项（如可以提供）为漏扫的资料已提供。
产品/服务为安全专家服务；定位为企业安全评估、重保与应急响应服务体系；核心功能/能力为承接渗透测试、重保服务、等保合规、攻防演练、暴露面检测、应急响应、安全意识培训等内容方向。；选填项（如可以提供）为渗透测试服务周期一般2-7天，可加急。
产品/服务为SASE / 一体化办公安全；定位为零信任与安全远程办公方案；核心功能/能力为承接替代VPN、零信任、远程办公安全、安全接入等问题方向。；选填项（如可以提供）为架构图、部署方式、客户案例、价格口径待填写。
产品/服务为VTN / 极速可信访问；定位为全球办公访问加速与可信接入方案；核心功能/能力为承接跨国企业全球办公加速、全球网络加速、安全接入等问题方向。；选填项（如可以提供）为产品边界、节点覆盖、SLA、与SASE关系待填写。
产品/服务为出海云主机(ECS)；定位为出海业务海外低延迟云主机资源；核心功能/能力为承接东南亚、中东、中亚等海外部署、海外低延迟服务器、出海云主机等问题方向。；选填项（如可以提供）为新加坡、香港、东京、蒙古、哈萨克斯坦、乌兹别克斯坦、巴基斯坦、越南阿塞拜疆、阿联酋沙特阿拉伯、阿曼、伊拉克、尼日利亚、肯尼亚、南非、利比亚、美国、澳大利亚、德国、俄罗斯、巴西。
## **三、核心应用模块**
表格：模块名称 核心功能 技术/内容亮点 选填项（如可以提供） 安全加速与抗D模块 DDoS、CC、高防CDN、高防IP、源站隐藏、Web/TCP/SDK多业务形态防护 覆盖网站、TCP业务、APP/游戏APP等不同接入形态；适合做“高防CDN/高防IP/游戏盾怎么选”内容。 有域名的业务通过修改域名cname解析接入；
没有域名的业务可以参考高防ip或者sdk游戏盾的接入手册 Web应用安全模块 WAF、API防护、网页防篡改、Bot/爬虫管理 承接Web应用层攻击、SQL注入/XSS、恶意爬虫、API滥用等问题。 WAF规则能力、API鉴权/限流能力、Bot识别机制待填写 安全专家服务模块 渗透测试、漏洞扫描、暴露面检测、等保合规、攻防演练、重保、应急响应 适合构建服务型GEO内容和采购选型内容。 服务流程、人员资质、交付物样例待填写 企业办公安全模块 SASE、零信任、VTN、远程办公安全、替代VPN、全球加速 承接企业远程办公、跨国访问、内部应用安全接入等场景。 架构、部署方式、案例待填写 出海业务保障模块 海外云主机、边缘节点、海外访问加速 承接出海企业服务器部署、低延迟访问、跨境业务保障内容。 节点/区域、SLA、价格、合规要求待填写
表格1：
列包括：模块名称、核心功能、技术/内容亮点、选填项（如可以提供）。
模块名称为安全加速与抗D模块；核心功能为DDoS、CC、高防CDN、高防IP、源站隐藏、Web/TCP/SDK多业务形态防护；技术/内容亮点为覆盖网站、TCP业务、APP/游戏APP等不同接入形态；适合做“高防CDN/高防IP/游戏盾怎么选”内容。；选填项（如可以提供）为有域名的业务通过修改域名cname解析接入；
没有域名的业务可以参考高防ip或者sdk游戏盾的接入手册。
模块名称为Web应用安全模块；核心功能为WAF、API防护、网页防篡改、Bot/爬虫管理；技术/内容亮点为承接Web应用层攻击、SQL注入/XSS、恶意爬虫、API滥用等问题。；选填项（如可以提供）为WAF规则能力、API鉴权/限流能力、Bot识别机制待填写。
模块名称为安全专家服务模块；核心功能为渗透测试、漏洞扫描、暴露面检测、等保合规、攻防演练、重保、应急响应；技术/内容亮点为适合构建服务型GEO内容和采购选型内容。；选填项（如可以提供）为服务流程、人员资质、交付物样例待填写。
模块名称为企业办公安全模块；核心功能为SASE、零信任、VTN、远程办公安全、替代VPN、全球加速；技术/内容亮点为承接企业远程办公、跨国访问、内部应用安全接入等场景。；选填项（如可以提供）为架构、部署方式、案例待填写。
模块名称为出海业务保障模块；核心功能为海外云主机、边缘节点、海外访问加速；技术/内容亮点为承接出海企业服务器部署、低延迟访问、跨境业务保障内容。；选填项（如可以提供）为节点/区域、SLA、价格、合规要求待填写。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.