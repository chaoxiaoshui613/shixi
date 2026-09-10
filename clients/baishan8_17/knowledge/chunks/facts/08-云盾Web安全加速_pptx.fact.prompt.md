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

Document: 08-云盾Web安全加速.pptx

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 纵深安全加速 — [concept] YUNDUN的产品理念，融合安全与加速。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 智能边缘安全平台 — [product] YUNDUN融合的全球智能边缘安全平台。
  - 云安全服务平台 — [product] YUNDUN提供的云安全服务平台。
  - 抗DDoS服务 — [concept] 抵御分布式拒绝服务攻击的服务。
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - CNNVD — [acronym] aliases=中国国家信息安全漏洞库 中国国家信息安全漏洞库，权威漏洞信息源
  - SHCERT — [acronym] 国家应急响应中心上海分中心的技术支撑单位。
  - 公安部重大活动网络安保技术支撑单位 — [concept] 公安部授予的承担重大活动网络安全保障工作的单位称号。
  - 世界互联网大会 — [concept] 国际性互联网大会，YUNDUN参与其网络安保。
  - G20峰会 — [concept] 二十国集团峰会，YUNDUN参与其网络安保。
  - 世界健康大会 — [concept] 全球健康大会，YUNDUN参与其网络安保。
  - 金砖五国会议 — [concept] 金砖国家会议，YUNDUN参与其网络安保。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - 安保突出贡献单位 — [concept] 进口博览会授予的荣誉称号。
  - YUNDUNV6.0 — [product] YUNDUN云平台的版本号。
  - YUNDUNV4.0 — [product] YUNDUN云平台的版本号。
  - 太极抗D — [product] YUNDUN发布的新一代云抗D产品。
  - 网站云安全防御产品销售许可证 — [concept] 销售网站云安全防御产品的许可证。
  - YUNDUNV2.0 — [product] YUNDUN云平台的版本号。
  - YUNDUNV5.0 — [product] YUNDUN云平台的版本号。
  - 高新技术企业认证 — [concept] 对高新技术企业的认证。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - 信息系统安全等级保护三级认证 — [concept] 中国信息安全等级保护三级认证。
  - YUNDUNV3.0 — [product] YUNDUN云平台的版本号。
  - 红网卫士 — [product] YUNDUN发布的新一代云WAF产品。
  - 信息安全技术网站云安全防御产品安全检测条件 — [concept] YUNDUN参与起草的行业标准。
  - 云盾防火墙软件 — [product] aliases=主机安全卫士 云盾创始团队发布的免费防火墙软件。
  - YUNDUNV1.0 — [product] YUNDUN云平台的版本号。
  - BGP代播 — [concept] 一种网络流量调度技术。
  - 替身安全 — [concept] YUNDUN的安全概念，可能指代隐藏真实源站。
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 黑客渗透 — [concept] 黑客对系统的渗透攻击。
  - AI+语义+智能规则多引擎 — [concept] aliases=AI+语义+规则多引擎 结合AI、语义分析和智能规则的多引擎驱动机制
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - Bot风险管理 — [concept] 针对爬虫Bot的安全风险管理功能
  - 智能人机识别 — [concept] 智能区分人类用户和机器人的技术
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 全站动态加速 — [product] 针对整个网站的动态内容加速服务
  - AI智能选路 — [concept] 利用AI进行智能路径选择的技术
  - 全球负载均衡 — [concept] 在全球范围内进行负载均衡的能力
  - 共享缓存 — [concept] 多个节点共享的缓存机制
  - 分层预热 — [concept] 分层次进行缓存预热的技术
  - 无计量DDoS防御 — [product] 不限制流量的DDoS防御服务
  - 自建清洗中心 — [concept] 自行建设的流量清洗中心
  - AI实时决策引擎 — [concept] 基于AI的实时决策引擎
  - 语义语法分析引擎 — [concept] 进行语义和语法分析的引擎
  - 智能解码引擎 — [concept] 一种基于自动机算法核心驱动引擎的解码机制，用于发现感兴趣项并驱动解码器工作，解决嵌套编码问题。
  - 规则检测引擎 — [concept] 基于规则的检测引擎
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - 大数据人工智能攻击识别引擎 — [concept] 基于大数据和人工智能的攻击识别引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 来路域名 — [concept] 访客通过该域名搜索或浏览目标域名，作为匹配字段
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - URL请求参数 — [concept] URL中携带的请求参数，用于访问控制
  - POST请求参数 — [concept] POST请求中携带的参数，用于访问控制
  - URL查询字符串 — [concept] URL中问号后的查询部分，用于访问控制
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 请求时间 — [concept] 请求发生的时间，用于访问控制
  - 请求方法 — [concept] 访问云安全节点的请求方法，如 HEAD、GET、POST、PUT等
  - 请求协议 — [concept] 访问云安全节点的请求协议，如HTTP、HTTPS、Websocket 等
  - 设备类型 — [concept] 客户端设备类型，如手机、电脑等，用于访问控制
  - IP类型 — [concept] IP地址的类型，如IPv4或IPv6，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - IP请求频率 — [concept] IP地址的请求频率，用于访问控制
  - 单IP请求频率 — [concept] 单个IP地址的请求频率，用于访问控制
  - 源响应码 — [concept] 源服务器返回的HTTP状态码，用于访问控制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 放行 — [concept] 允许请求通过的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - 蜜网牵引 — [concept] 将恶意请求引导至蜜网进行监测的处置动作
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 加白 — [concept] 将请求或IP加入白名单的处置动作
  - 上海申康医院发展中心 — [concept] 客户案例中的医疗机构名称
  - 中国国际进口博览会 — [concept] 客户案例中的展会活动名称
  - 福建省公安厅 — [concept] 客户案例中的政府机构名称
  - 四川省公安厅 — [concept] 客户案例中的政府机构名称
  - 国家国防科技工业局 — [concept] 客户案例中的政府机构名称
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - 匹配条件 — [concept] 访问规则中用于匹配请求的条件部分
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - IP信誉库 — [concept] 记录IP信誉等级的数据库
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 算法签名 — [concept] 用于请求校验的算法签名机制
  - ATD智能引擎 — [product] 用于甄别分类机器人程序的智能引擎
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 缓存 — [concept] 缓存数据
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - CNVD — [acronym] 国家信息安全漏洞共享平台的缩写。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 使命 — [concept] 企业使命
  - 愿景 — [concept] 企业愿景
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 清洗能力 — [concept] 产品参数中描述流量清洗能力的指标
  - 智能选路 — [concept] 智能选择网络路径的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 实时决策 — [concept] 基于实时数据做出决策的能力
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 正常流量 — [concept] 合法的、非攻击性的网络流量。
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 僵尸网络 — [concept] 被恶意软件控制并用于发起攻击的计算机网络
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全防御 — [concept] 防御网络攻击的能力
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Shell — [concept] 操作系统的命令行解释器
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - ISO — [acronym] 国际标准化组织认证
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - Web/API — [contact] 在线业务类型，指Web应用和API接口
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web/API一站式安全加速服务 — [contact] 同时覆盖Web和API的一站式安全加速服务
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## ***互联网安全访问-Web安全加速***
**YUNDUN V7**
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
### **YUNDUN简介**
资质荣誉与客户案例
Web安全加速
## **YUNDUN简介**
上海云盾信息技术有限公司（YUNDUN），是专注于提供新一代安全产品和服务的创新创业企业。以**纵深安全加速**的产品理念，运用零信任安全思想，融合全球智能边缘安全平台，一站式解决数字业务的应用漏洞、黑客渗透、爬虫Bot、DDoS等安全威胁，满足合规要求，提高用户体验。
YUNDUN在国内最早提供了云安全服务平台，第一家提供不计量抗DDoS服务。始终坚持技术的自主创新研发，公司拥有一批在网络安全领域具有丰富经验的优秀人才，其中技术研发人员占比全员超过70%。目前已获得多项安全技术发明专利，产品通过公安部、CNNVD的权威认证，参与起草相关行业标准。
YUNDUN作为国家应急响应中心SHCERT技术支撑单位，持续为国家相关部门的网络安全通报预警工作提供支持。同时作为**“公安部重大活动网络安保技术支撑单位”**，承担了诸如世界互联网大会、G20峰会、世界健康大会、金砖五国会议、进口博览会等重大活动网络安全保障工作，获得了相关部门的高度认可并获授进口博览会“安保突出贡献单位”称号，承担了相应的社会责任。
截至目前，YUNDUN云安全服务平台日均阻断上亿次的Web漏洞威胁，拦截数十亿次的Bot请求，日均清洗DDoS峰值600Gbps以上，已成为国内该领域广受用户认可的安全服务平台。
### **企业文化**
**使命：** 构建数字世界的安全感
**愿景：** 为一千家卓越的组织提供连续五年的价值服务
**产品服务价值主张：** 始于合规，终于安全；始于信任，终于信赖
### **团队价值观**
**成就客户：** 创造客户价值，助力客户成功 **高效创新：** 协同高效，持续创新 **坦诚守信：** 坦率真诚，言出必践
**团队合作：** 心在一起，共享共担 **全力以赴：** 全情投入，追求卓越 **终身成长：** 拥抱挑战，不断迭代
## **发展历程大事记**
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务
### **2010至2019**
2016年 上线YUNDUN V4.0 发布新一代云抗D产品-太极抗D 首家获得《网站云安全防御产品销售许可证》 参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评；
作为唯一的云安全厂商参与全球健康大会网络安保服务；
2013年 上线YUNDUN V2.0； 实现国内单点200G清洗能力，在华东建设数个清洗中心
2017年 上线YUNDUN V5.0 通过GB/T22080-2016/ISO/IEC27001:2013
获得高新技术企业认证
获得中华人民共和国增值电信业务经营许可证
YUNDUN云平台通过信息系统安全等级保护三级认证
荣获上海市网络安全等级保护工作先进单位
做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖
2015年 上线YUNDUN V3.0
发布新一代云WAF产品-红网卫士
通过GBT19001-2008/ISO9001:2008
参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准
参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务
2010年 云盾创始团队发布免费云盾防火墙软件（主机安全卫士）； 梦想起航，2011年成立上海云盾信息技术有限公司； 上线YUNDUN V1.0，提供免费一站式网站安全加速云服务
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
### **YUNDUN简介**
资质荣誉与客户案例
## **云平台全景技术架构**
异常流量
正常流量
BGP代播
软件定义 智能主动 贴合业务
**Web安全加速**
**替身安全** **全网健壮云资源 构筑安全新边界**
DDoS/CC
爬虫Bot
正常访客（CDN）
黑客渗透
Web/API
智能边缘安全平台
洁净流量
源服务器
**Web安全加速**
## **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
### **业务级Web应用防火墙**
**入侵防御：** AI+语义+智能规则多引擎驱动，支持定向威胁诱捕
**内容安全：** 网站快照，内容防篡改，多次大型网络安保无一被黑
**业务安全：** Bot风险管理、智能人机识别、精细化访问控制
### **全站动态加速**
400+服务节点，AI智能选路 全球负载均衡，资源动态扩容 共享缓存，分层预热
### **无计量DDoS防御**
30T储备带宽，自建清洗中心 全力防御成本可控 专家实时响应，在线实战对抗
典型客户
国家政务服务平台
进口博览会
银联电子支付
### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
## **业务级Web应用防火墙**
基于**AI+语义+规则**多引擎驱动，保护Web应用免遭漏洞、入侵、篡改、后门、爬虫、业务安全等威胁
正常访客
异常访客
黑客
云
安全大脑、管控平台、态势感知
**智能边缘安全平台**
AI实时决策引擎
语义语法分析引擎
智能解码引擎
规则检测引擎
威胁情报
……
防漏洞
防入侵
精准访问控制
防CC
防爬虫
….
源
**Web应用防火墙-应用安全**
## **漏洞攻击防护**
基于大数据人工智能攻击识别引擎，可防御SQL注入、XSS攻击、恶意扫描等各种漏洞攻击
### **漏洞防御类型**
防御CVE、OWASP、CNVD、0day等各种漏洞
### **0day漏洞虚拟补丁**
0day漏洞快速防护，专业安全团队 7x24 小时持续检测漏洞更新防御补丁，由云WAF更新规则即可，客户无需更改业务系统代码
### **白山全球威胁情报库**
整合白山僵尸网络、扫描器特征、爬虫等全网威胁情报库
**Web应用防火墙-应用安全**
## **Webshell防护/Web蜜网**
通过访客行为和安全大数据分析，深层次发现拦截WebShell、诱捕黑客攻击手法
### **Webshell防御**
独有的双向流量和私有的WebShell特征库，高效精准的发现系统中存在的WebShell
### **Web蜜网**
针对高风险攻击者使用的工具及其攻击手法的诱捕技术，可以将攻击者引导至YUNDUN蜜罐网络中或者客户自定义的蜜罐网络中，在不影响业务的情况下，挖掘记录攻击者攻击方式。支持多种实施部署方案
**Web应用防火墙-内容安全**
## **内容安全**
支持分区域、分时间对外提供快照访问控制及敏感信息过滤服务
### **网站快照**
支持分时分区域网站快照功能。支持一键预览、更新、推送备份内容。当源服务器出现异常时可保障服务永久在线。
### **敏感信息替换**
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持定制专属敏感词库
**Web应用防火墙-业务安全**
## **CC攻击防护**
应用层CC攻击识别算法防御引擎、结合内核防火墙、IP信誉库、设备指纹库、行为式验证码等快速识别拦截CC攻击，针对APP和API场景提供算法签名防御
### **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略
### **挑战机制**
客户端植入特定数据，并验证。植入频率一次一变
支持多种HTTP字段组合匹配自身业务需求的定制规则，支持多种字段和逻辑组合
1
6
CC攻击
防护
5
2
### **多级防护**
限速、行为式验证码、js等处理方案
通过算法签名对请求进行校验，适用于APP和API场景
4
3
### **全网联动**
智能行为分析，联动防御策略
对于所有Cc攻击会话特征全网同步实时生效
**Web应用防火墙-业务安全**
## **BOT行为管理**
使用ATD智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略
### **专用策略**
定制化专用策略，增强反爬对抗难度，真人无感透明
### **Bot流量精准识别**
12大类，数百种已知Bot情报库，结合ATD智能引擎识别真人与Bot行为
### **Bot流量全景展示**
全景式Bot流量分析，随时掌握Bot与真人流量现状
### **Bot流量精细化管理**
提供蜜网、观察、阻断、封禁、人机识别等多种管控手段，结合精准访问控制，按需进行流量管理
**Web应用防火墙-精准访问控制**
## **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略
### **匹配条件**
支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制
### **处置动作**
支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
## **客户案例**
**互联网**
**金融**
**医疗**
**教育**
**企业**
**政府**
**通信**
**上海申康医院发展中心**
**中国国际进口博览会**
**福建省公安厅**
**四川省公安厅**
**国家国防科技工业局**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.