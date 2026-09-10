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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 3]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - CNNVD — [acronym] aliases=中国国家信息安全漏洞库 中国国家信息安全漏洞库，权威漏洞信息源
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - 云WAF检测防御模块 — [concept] 云WAF中负责检测攻击行为并进行防御的模块
  - 诱导模块 — [concept] 负责将攻击者引导至蜜罐系统的模块
  - 指定目录诱导 — [concept] 一种诱导模式，通过预设目录识别黑客扫描行为并引导至蜜罐
  - 威胁设备诱导 — [concept] 一种诱导模式，将发起恶意攻击的终端设备引导至蜜罐系统
  - 大数据分析模块 — [concept] 对攻击数据进行统计分析并生成防御规则的模块
  - AI模型 — [concept] 用于检测恶意扫描或攻击的人工智能模型
  - 规则双引擎 — [concept] 结合规则和AI模型的检测引擎
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 内容安全模块 — [concept] 提供分时分区的替身镜像服务，保障业务系统安全的模块。
  - 网页快照 — [concept] 对网页内容进行快照保存的功能
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - 动态配置数据库 — [concept] 存储业务系统配置信息和替身相关信息的数据库，为替身服务器提供查询功能。
  - 存储数据库 — [concept] 存储业务系统数据镜像并提供缓存数据访问的数据库。
  - 敏感词数据库 — [concept] 存储和更新敏感词并提供敏感词查询的数据库。
  - 主被动数据抓取技术 — [concept] 结合主动和被动方式的数据抓取技术，用于提高链接解析覆盖率
  - 爬虫技术 — [concept] 用于自动抓取网页内容的技术
  - 超文本标记语言页面 — [concept] aliases=html页面 即HTML页面，用于网页内容的结构化标记
  - 无头浏览器 — [concept] aliases=Hearderless 一种不显示界面但能加载和渲染网页的浏览器
  - 目标访问链接 — [concept] 从所有URL中筛选出的需要访问的链接
  - 主动抓取消息队列 — [concept] 用于任务消费的消息队列，承载主动抓取的数据
  - 精准访问控制模块 — [product] 用于对业务系统访问请求进行精准控制的模块
  - HTTP报文 — [concept] HTTP协议中传输的数据报文
  - 访问策略 — [concept] 针对不同应用场景制定的访问控制规则
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 防CC攻击 — [concept] 防止CC（Challenge Collapsar）攻击的安全措施
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - YUNDUN的威胁情报库 — [product] YUNDUN提供的威胁情报数据库，用于增强安全防护
  - 访问规则 — [concept] 用于控制访问请求的完整规则
  - 检测防御模块 — [concept] ADS中负责攻击检测与防御的模块
  - IP画像 — [concept] 基于多维信息形成的IP特征描述
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 永远在线 — [concept] 源站宕机时提供网站快照内容的功能
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - 分组 — [concept] 网站分组
  - 缓存 — [concept] 缓存数据
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 边缘防护节点 — [concept] 部署在网络边缘的防护节点
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Shell — [concept] 操作系统的命令行解释器
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 访问日志 — [concept] 记录用户访问应用和资源情况的日志
  - 互联网 — [concept] 全球性的计算机网络系统
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜罐 — [contact] 一种诱捕攻击者的安全系统，用于发现新型攻击手法
  - WEB蜜罐系统 — [contact] 用于捕获攻击者攻击手法的蜜罐系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **2.2.1 模块说明**
Web蜜罐作为一种诱捕攻击的方式，其可以让黑客尽可能的将自身具备的攻击方法在其中施展，用来发现很多新型攻击手法，并且可以成功入侵蜜罐的黑客其本身具备威胁程度特征。
该模块基于当前云WAF需要提升防护能力及定位攻击威胁程度出发，将云WAF与蜜罐结合，搭建的WEB蜜罐系统，用来捕获攻击者攻击手法，提升云WAF防护能力，并根据域名信息可以明确判断出黑客攻击对象。
### **2.2.2 原理和技术实现**
WEB蜜罐系统包括云WAF检测防御模块、诱导模块、WEB蜜罐系统和大数据分析模块。
• 1. **云WAF检测防御模块**
主要用来检测访客访问是否有攻击行为，需要进行阻断等。与WEB蜜罐紧密相关的是，检测是否需要进行诱导，以及采用何种方式诱导。
• 2. **诱导模块**
诱导方案主要分为两种模式，一种是“指定目录诱导”，如当一个站点没有”／admin”目录，但是黑客扫描带”/admin”目录时，基本可以判断黑客在尝试猜解系统后台地址，如有此种方式出现将会将诱导至WEB蜜罐中；第二种诱捕方式为“威胁设备诱导”，此种方式会将识别出来的发起了恶意攻击的终端设备（如浏览器、APP等）诱导至蜜罐系统；
指定目录诱导过程：
正常访客在访问业务系统时有一定的顺序性，比如先访问首页，然后点登录或注册等页面，并且访问页面一般均为存在的页面；而黑客在攻击业务系统前一般会对业务系统后台进行猜解，如/admin、/login等。
步骤一：设置需要进行诱导的目录，如：“／admin”
步骤二：访客发起请求，访问云WAF防御集群下的某站点；
步骤三：云WAF检测是否开启了WEB蜜罐并且为目录诱导模式
如果开启了WEB蜜罐，检测其模式是否为“指定目录诱导”，如果是，检测访客访问目录是否为预设的目录，如果访客访问的目录为预设的目录，则请求将直接被引导至蜜罐；
威胁设备诱导过程：
步骤一：
云WAF检测模块判断某IP请求中是否有攻击风险；
对访客发起的请求body体及响应数据通过AI模型+规则双引擎进行检测，检测其是否进行了恶意扫描或恶意攻击，模型及规则来源于多年的经验积累、国内外权威系统如CNNVD、CVE、OWASP等。常规攻击分析一般采用规则方式或者按照漏洞风险级别作为威胁程度的纬度。该系统中的云WAF在定义威胁程度时是按照攻击将会对系统产生的影响为纬度，如在整个云WAF系统中，某黑客仅针对某一个系统进行了攻击，则此攻击针对性明显，将会被系统识别为高危攻击；当攻击者触发了云WAF的拦截并且拦截页面在浏览器中成功显示、进行了低频探测、有对Webshell进行访问等类型的高危动作均会被识别为高风险攻击。此步骤主要为了判断需要将哪些用户诱导至蜜罐系统中。
步骤二：检查是否开启了WEB蜜罐，并且模式是否为“威胁设备诱导”；
步骤三：如果攻击无威胁或威胁程度低则云WAF节点直接至真实Server去取数据；如果有恶意扫描或者高危攻击将通过将黑客诱导至WEB蜜罐；
如果没有攻击的话走正常的云WAF访问路径，云WAF节点代理访客去真正的源服务器取数据，然后返回给访客。如果有攻击的话会将其通过诱导模块诱导至蜜网系统。
• 3. **WEB蜜罐系统**
通过诱导模块诱导后黑客将访问到带非强口令账号的“企业核心系统”的蜜罐系统，黑客进行相关破解后将可获得登录蜜罐系统权限；
将黑客诱导至WEB蜜罐系统后，开始记录其各种攻击，如暴力破解、木马上传等。如果黑客入侵成功了WEB蜜罐系统，可以确定此黑客威胁程度高，针对企业系统威胁程度高。
对黑客攻击样本手法进行统计分析；通过统计黑客采用的各种攻击方式，发现云WAF还未知的攻击方式方法。
• 4. **大数据分析模块**
将统计结果作为该攻击IP画像的一个纬度，可视化展示此黑客的威胁程度。
在将黑客引导至WEB蜜罐时，“威胁设备诱导”方式采用的的是云WAF已知的攻击方式，及防御模型分析结果。攻击者被引导至蜜罐后采用的攻击手法中如果有当前云WAF未知的攻击手法、样本信息的话，如0day。结合人工分析、实时分析、离线分析等方式，可以生成云WAF新的防御规则，比如针对获取的0day，云WAF生成相关防御规则及模型，并将其使用与云WAF的防护中，由此来提升云WAF防御未知威胁的能力。
大数据分析模块将黑客攻击手法模型化，直接下发至云WAF检测模块。主动提升云WAF的防御能力。
### **2.3.1 模块说明**
内容安全模块包含网页快照和内容替换两部分。
网页快照针对源服务器内容被篡改、破坏、甚至宕机的情况，代替源服务器向方可提供业务系统备份数据，防止被篡改页面流出，保证业务系统永远在线。
内容安全模块提供分时分区的替身镜像服务，保障业务系统的安全。网页遭受破坏和篡改后，自动调用备份内容对外提供服务，避免篡改页面流出，以免对业务系统信誉造成不良影响。当业务系统宕机或服务不可用时可以自动调用镜像内容对外提供服务，保证业务系统永远在线。
内容替换可保证源站服务器中内容的持续一致性。可利用内容抓取定时抓取源站内容进行敏感内容分析，并利用边缘防护节点修复敏感内容，达到保障业务系统信誉的效果。
### **2.3.2.1 工作原理与核心功能**
(1) 网页快照
整个模块由5个部分组成：防护节点、替身服务器、动态配置数据库、存储数据库、抓取引擎：
表格：组件 功能 运行模式 防护节点 缓存配置域名的数据和替身服务器数据； 将需要回源的请求回源； 根据业务系统配置判断是否开启了替身访问； 开启了替身访问，是否配置了替身URL黑名单，配置了黑名单的不能访问替身服务器； 开启了替身访问，是否配置了替身的不访问规则，该规则是按照IP归属地和时间段进行控制访问； 将需要访问替身服务器的请求转发到替身服务器； 接收替身服务器返回的数据，并返回给客户端； 长期运行 替身服务器 替身功能的核心服务器，主要具有取源缓存业务系统数据功能，和处理访问缓存数据功能； 接收来自客户端的访问请求（防护节点），根据访问请求，查询动态配置数据，进一步处理请求； 接收来自爬虫抓包引擎的数据包，查询动态配置数据库中的配置信息，与源业务系统进行数据交互； 与存储数据库交互，将从源业务系统获得的数据存储到存储数据库中，更新替身情况； 长期运行 动态配置数据库 存储业务系统配置信息； 为替身服务器提供查询功能； 存储业务系统的替身相关信息； 长期运行 存储数据库 存储业务系统的数据镜像，提供缓存数据的访问 长期运行 抓取引擎 对开启替身功能的业务系统，适时进行业务系统数据的更新任务 适时运行
(2) 内容替换
该部分由防护节点、抓取引擎和敏感词数据库三部分组成：
表格：组件 功能 运行模式 防护节点 缓存配置域名内容； 将需要回源的请求转发回源； 长期运行 抓取引擎 通过匹配响应内容与敏感词数据库检测敏感词； 长期运行 敏感词数据库 存储和更新敏感词，提供敏感词查询 长期运行
表格1：
列包括：组件、功能、运行模式。
组件为防护节点；功能为缓存配置域名的数据和替身服务器数据； 将需要回源的请求回源； 根据业务系统配置判断是否开启了替身访问； 开启了替身访问，是否配置了替身URL黑名单，配置了黑名单的不能访问替身服务器； 开启了替身访问，是否配置了替身的不访问规则，该规则是按照IP归属地和时间段进行控制访问； 将需要访问替身服务器的请求转发到替身服务器； 接收替身服务器返回的数据，并返回给客户端；；运行模式为长期运行。
组件为替身服务器；功能为替身功能的核心服务器，主要具有取源缓存业务系统数据功能，和处理访问缓存数据功能； 接收来自客户端的访问请求（防护节点），根据访问请求，查询动态配置数据，进一步处理请求； 接收来自爬虫抓包引擎的数据包，查询动态配置数据库中的配置信息，与源业务系统进行数据交互； 与存储数据库交互，将从源业务系统获得的数据存储到存储数据库中，更新替身情况；；运行模式为长期运行。
组件为动态配置数据库；功能为存储业务系统配置信息； 为替身服务器提供查询功能； 存储业务系统的替身相关信息；；运行模式为长期运行。
组件为存储数据库；功能为存储业务系统的数据镜像，提供缓存数据的访问；运行模式为长期运行。
组件为抓取引擎；功能为对开启替身功能的业务系统，适时进行业务系统数据的更新任务；运行模式为适时运行。
表格2：
列包括：组件、功能、运行模式。
组件为防护节点；功能为缓存配置域名内容； 将需要回源的请求转发回源；；运行模式为长期运行。
组件为抓取引擎；功能为通过匹配响应内容与敏感词数据库检测敏感词；；运行模式为长期运行。
组件为敏感词数据库；功能为存储和更新敏感词，提供敏感词查询；运行模式为长期运行。
### **2.3.2.2 核心功能技术实现**
• - **主被动数据抓取技术**
随着互联网的高速发展以及信息的爆炸式增长，网页技术日新月异，一直被广泛使用爬虫技术逐渐难以适应新的需求，解析出链接的覆盖率通常很不理想。这些被广泛使用的爬虫技术是一种主动式的爬取技术，即根据主动爬取到的超文本标记语言页面（html页面）进行标签解析。这种技术往往只能获取到标签中的链接，对隐藏在js代码中，或则标签有所特殊写法的情况下，是难以解析到的。近些年，基于无头浏览器（Hearderless）的应用也越来越频繁，但此种方法需要通过浏览器加载和动态渲染页面，效率低下，无法满足海量URL的快速解析与爬取。针对这些情况，目前采用的爬虫方法，爬取过程完全依赖对HTML内容的解析，当具有链接性质的标签存在页面中js代码中或则其他类型的文件(如js文件中)，则显然会导致部分链接解析不到，覆盖率降低；通常解析代码是固定的，针对不同的业务系统，无法保证解析链接代码的普遍适用性，最后导致抓取出来的页面结果不完整；开发维护成本较高，针对不同的业务系统，为了解决解析不到的问题，开发人员需要对每个业务系统进行特定的解析代码开发；效率低下，需要对大量的网页进行解析，无法满足海量网页的快速爬取。
主被动数据抓取技术可以解决现有技术中爬虫程序对业务系统链接解析覆盖率低、获取业务系统内容数据的完整度和效率低下、开发成本高的问题。
主被动数据抓取过程如下：
• 1. 根据目标任务获取访问流量以及访问日志，对所述访问流量以及所述访问日志进行解析以确定所有的统一资源定位符；
• 2. 从所有的统一资源定位符中筛选出目标访问链接；
• 3. 将筛选后的统一资源定位符加入与所述目标任务相关的配置项，整合成与主动抓取数据格式相同的源数据；
• 4. 将所述源数据加入主动抓取消息队列进行任务消费以确定目标访问链接。
### **2.4.1 模块说明**
精准访问控制模块支持对接入防护的业务系统进行访问请求的精准控制。用户可以通过对HTTP报文中的字段进行自定义匹配，设置访问条件，以此筛选访问请求，以此实现为不同的应用场景制定粒度和维度都不同的定制化访问策略。
同时，精准访问控制模块可对筛选好的请求进行不同的处置动作，以此更符合业务访问特性。
该模块的应用场景与业务强相关，是业务安全模块的驱动引擎。目前主要支持的业务场景包括防盗链、区域屏蔽、源站保护、防CC攻击、访客鉴权和Bot行为管理。其中，Bot行为管理和CC攻击还可另外配置YUNDUN的威胁情报库，通过二者的结合，可精准甄别CC攻击、友好与恶意机器人程序、Bot类型等。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.