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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 统一社会信用代码 — [concept] 企业注册标识
  - 法定代表人 — [concept] 企业法定代表人的职位名称
  - 登记状态 — [concept] 企业工商登记状态
  - 成立日期 — [concept] 企业成立日期
  - 注册资本 — [concept] 企业注册资本
  - 实缴资本 — [concept] 企业实缴资本
  - 企业类型 — [concept] 企业类型分类
  - 组织机构代码 — [concept] 企业组织机构代码
  - 工商注册号 — [concept] 企业工商注册号
  - 纳税人识别号 — [concept] 纳税人识别号
  - 纳税人资质 — [concept] 纳税人资质分类
  - 国标行业 — [concept] 国家标准行业分类
  - 企查查行业 — [concept] 企查查平台行业分类
  - 所属集团 — [concept] 所属集团名称
  - 产品信息 — [concept] 产品信息
  - 注册地址 — [concept] 企业注册地址
  - 通信地址 — [concept] 企业通信地址
  - 经营范围 — [concept] 企业经营范围
  - 品牌定位 — [concept] 品牌定位
  - 使命 — [concept] 企业使命
  - 愿景 — [concept] 企业愿景
  - 核心价值观 — [concept] 企业核心价值观
  - 企业描述 — [concept] 企业描述
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 企查查 — [product] 信息来源平台名称。
  - AI驱动的安全加速专家 — [concept] 品牌定位描述。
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
  - 移动APP防护 — [concept] 移动应用安全防护术语。
  - 端侧安全防护 — [concept] 终端侧安全防护术语。
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - IP接入防护 — [concept] 通过IP接入方式提供的安全防护
  - 源站IP隐藏 — [concept] 安全防护功能术语。
  - TCP业务DDoS防护 — [concept] 针对TCP业务的DDoS防护术语。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - 海外低延迟服务器 — [product] 提供低延迟访问的海外服务器产品
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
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
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 智能DNS — [concept] 智能域名解析服务，优化域名解析。
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 联系电话:400-800-9189 — [contact] aliases=联系电话 公开联系方式：联系电话=400-800-9189
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# **文档说明**
本文件包含两个部分：第一部分为基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）；第二部分为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。
## **一、企业基础信息**
表格：项目 内容 来源 公司全称 上海云盾信息技术有限公司 来源：企查查 品牌简称 云盾 / YUNDUN 来源：云盾信息.xlsx；官网 英文名/海外传播名 Shanghai Yundun Information Technology Co., Ltd.；YUNDUN 来源：企查查；正式英文口径仍需要贵司确认 统一社会信用代码 913101125791845496 来源：企查查 法定代表人 苗辉 来源：企查查 登记状态 存续（在营、开业、在册） 来源：企查查 成立日期 2011-07-28 来源：企查查 注册资本 6000万元 来源：企查查 实缴资本 6000万元 来源：企查查 企业类型 有限责任公司（外商投资企业法人独资） 来源：企查查 组织机构代码 57918454-9 来源：企查查 工商注册号 310117002854001 来源：企查查 纳税人识别号 913101125791845496 来源：企查查 纳税人资质 一般纳税人 来源：企查查 国标行业 其他技术推广服务（M7519） 来源：企查查 企查查行业 IT技术服务 来源：企查查 所属集团 白山云科技 来源：企查查 产品信息 云盾；当前A轮；累计融资1次 来源：企查查 注册地址 上海市闵行区中春路7001号2幢3楼C3058室（邮编200000） 来源：企查查 通信地址 上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报） 来源：企查查 联系电话 400-800-9189 邮箱 baidonglei@yundun.com 来源：企查查 官网 www.yundun.com 来源：官网 经营范围 信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；计算机软硬件、安防监控设备批发零售。【依法须经批准的项目，经相关部门批准后方可开展经营活动】 来源：企查查 品牌定位 AI驱动的安全加速专家 来源：云盾信息关键词问题.xlsx；需贵司确认 使命 构建数字世界的安全感 来源：官网，需贵司确认 愿景 成为最受信赖的安全企业 来源：官网，需贵司确认 核心价值观 创新、开放、激情、诚信、责任 需贵司确认
企业描述（可用于基本介绍）：
上海云盾信息技术有限公司，2011年7月成立于中国·上海，公司依托大数据、AI、零信任等技术和全球安全加速网络，面向企业数字业务提供安全加速、DDoS/CC/WAF防护、防爬虫、业务安全、SASE及安全专家服务等一体化解决方案。（正式用于官网、GEO内容、媒体稿或AI语料前，需客户确认公司定位、产品范围、关键数据）。
表格1：
列包括：项目、内容、来源。
项目为公司全称；内容为上海云盾信息技术有限公司；来源为来源：企查查。
项目为品牌简称；内容为云盾 / YUNDUN；来源为来源：云盾信息.xlsx；官网。
项目为英文名/海外传播名；内容为Shanghai Yundun Information Technology Co., Ltd.；YUNDUN；来源为来源：企查查；正式英文口径仍需要贵司确认。
项目为统一社会信用代码；内容为913101125791845496；来源为来源：企查查。
项目为法定代表人；内容为苗辉；来源为来源：企查查。
项目为登记状态；内容为存续（在营、开业、在册）；来源为来源：企查查。
项目为成立日期；内容为2011-07-28；来源为来源：企查查。
项目为注册资本；内容为6000万元；来源为来源：企查查。
项目为实缴资本；内容为6000万元；来源为来源：企查查。
项目为企业类型；内容为有限责任公司（外商投资企业法人独资）；来源为来源：企查查。
项目为组织机构代码；内容为57918454-9；来源为来源：企查查。
项目为工商注册号；内容为310117002854001；来源为来源：企查查。
项目为纳税人识别号；内容为913101125791845496；来源为来源：企查查。
项目为纳税人资质；内容为一般纳税人；来源为来源：企查查。
项目为国标行业；内容为其他技术推广服务（M7519）；来源为来源：企查查。
项目为企查查行业；内容为IT技术服务；来源为来源：企查查。
项目为所属集团；内容为白山云科技；来源为来源：企查查。
项目为产品信息；内容为云盾；当前A轮；累计融资1次；来源为来源：企查查。
项目为注册地址；内容为上海市闵行区中春路7001号2幢3楼C3058室（邮编200000）；来源为来源：企查查。
项目为通信地址；内容为上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报）；来源为来源：企查查。
项目为联系电话；内容为400-800-9189。
项目为邮箱；内容为baidonglei@yundun.com；来源为来源：企查查。
项目为官网；内容为www.yundun.com；来源为来源：官网。
项目为经营范围；内容为信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；计算机软硬件、安防监控设备批发零售。【依法须经批准的项目，经相关部门批准后方可开展经营活动】；来源为来源：企查查。
项目为品牌定位；内容为AI驱动的安全加速专家；来源为来源：云盾信息关键词问题.xlsx；需贵司确认。
项目为使命；内容为构建数字世界的安全感；来源为来源：官网，需贵司确认。
项目为愿景；内容为成为最受信赖的安全企业；来源为来源：官网，需贵司确认。
项目为核心价值观；内容为创新、开放、激情、诚信、责任；来源为需贵司确认。
### **2.1 GEO核心产品索引**
表格：产品类别 GEO核心产品/服务 内容定位关键词 应用与基础设施保护 Web安全加速 DDoS防护、CC攻击防护、高防CDN、WAF、网页防篡改、CDN加速、API防护、Bot管理、域名接入防护、边缘加速 应用与基础设施保护 SDK安全加速 SDK游戏盾、游戏盾、SDK接入防护、移动APP防护、端侧安全防护、DDoS+CC综合防护 应用与基础设施保护 TCP安全加速 高防IP、TCP安全加速、IP接入防护、源站IP隐藏、TCP业务DDoS防护 应用与基础设施保护 DNS安全加速 DNS安全、智能DNS解析、DNS DDoS防护、解析容灾 应用与基础设施保护 扫描观测 / Scan+ 漏洞扫描、安全体检、可用性监测、内容安全监测 安全专家服务 互联网攻击面暴露检测、渗透测试、安全加固、安全重保、等保一体化、攻防演练、应急响应、安全意识培训 暴露面检测、渗透测试、重保服务、等保合规、攻防演练、应急响应、安全意识培训 企业安全办公 SASE / 一体化办公安全 零信任、远程办公安全、替代VPN、安全接入 企业安全办公 VTN / 极速可信访问 全球加速、跨国企业办公加速、安全远程办公 出海业务保障 海外云主机 / 出海云主机(ECS) 出海云主机、边缘云主机、海外低延迟服务器、出海业务保障
表格1：
列包括：产品类别、GEO核心产品/服务、内容定位关键词。
产品类别为应用与基础设施保护；GEO核心产品/服务为Web安全加速；内容定位关键词为DDoS防护、CC攻击防护、高防CDN、WAF、网页防篡改、CDN加速、API防护、Bot管理、域名接入防护、边缘加速。
产品类别为应用与基础设施保护；GEO核心产品/服务为SDK安全加速；内容定位关键词为SDK游戏盾、游戏盾、SDK接入防护、移动APP防护、端侧安全防护、DDoS+CC综合防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为TCP安全加速；内容定位关键词为高防IP、TCP安全加速、IP接入防护、源站IP隐藏、TCP业务DDoS防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为DNS安全加速；内容定位关键词为DNS安全、智能DNS解析、DNS DDoS防护、解析容灾。
产品类别为应用与基础设施保护；GEO核心产品/服务为扫描观测 / Scan+；内容定位关键词为漏洞扫描、安全体检、可用性监测、内容安全监测。
产品类别为安全专家服务；GEO核心产品/服务为互联网攻击面暴露检测、渗透测试、安全加固、安全重保、等保一体化、攻防演练、应急响应、安全意识培训；内容定位关键词为暴露面检测、渗透测试、重保服务、等保合规、攻防演练、应急响应、安全意识培训。
产品类别为企业安全办公；GEO核心产品/服务为SASE / 一体化办公安全；内容定位关键词为零信任、远程办公安全、替代VPN、安全接入。
产品类别为企业安全办公；GEO核心产品/服务为VTN / 极速可信访问；内容定位关键词为全球加速、跨国企业办公加速、安全远程办公。
产品类别为出海业务保障；GEO核心产品/服务为海外云主机 / 出海云主机(ECS)；内容定位关键词为出海云主机、边缘云主机、海外低延迟服务器、出海业务保障。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.