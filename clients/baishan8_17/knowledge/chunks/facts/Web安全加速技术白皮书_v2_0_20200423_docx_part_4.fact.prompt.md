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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 4]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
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
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 大数据分析模块 — [concept] 对攻击数据进行统计分析并生成防御规则的模块
  - 精准访问控制模块 — [product] 用于对业务系统访问请求进行精准控制的模块
  - 精准访问控制规则 — [concept] 用于精准访问控制的核心规则，由匹配条件和处置方式构成
  - 匹配条件 — [concept] 访问规则中用于匹配请求的条件部分
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - 访问规则 — [concept] 用于控制访问请求的完整规则
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - 单IP单URL请求频率 — [concept] 单个IP对单个URL的请求频率指标
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 匹配逻辑 — [concept] 用于匹配字段的规则，如包含、不包含、等于、不等于等
  - 云安全节点 — [concept] 提供云安全服务的节点
  - 源响应状态码 — [concept] 源服务器响应的请求状态码
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - 乐高松耦合分布式架构 — [concept] ADS采用的模块化松耦合分布式架构
  - ISO三至七层 — [concept] OSI模型的第三至第七层
  - 全链路流量防御 — [concept] 覆盖全链路的流量防御能力
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - TCP防护 — [concept] 针对TCP协议的防护措施
  - TCP链接中断 — [concept] TCP连接中断问题
  - TCP反射攻击 — [concept] 利用反射机制进行的TCP攻击
  - ACKFlood攻击 — [concept] ACK洪泛攻击
  - Syn-Ack报文 — [concept] SYN-ACK报文，用于反射攻击
  - 客户源站自学习神经元算法 — [concept] ADS特有的识别源站数据包的算法
  - 引流模块 — [concept] ADS中负责流量牵引的模块
  - 黑洞模块 — [concept] ADS中负责将超阈值IP黑洞化的模块
  - 检测防御模块 — [concept] ADS中负责攻击检测与防御的模块
  - BGP — [acronym] 边界网关协议，用于路由通告
  - OSPF — [acronym] 开放最短路径优先协议
  - GEOIP过滤 — [concept] 基于地理位置IP的过滤技术
  - 黑白名单过滤 — [concept] 基于黑白名单的过滤技术
  - IP信誉库 — [concept] 记录IP信誉等级的数据库
  - 虚假源IP认证 — [concept] 验证源IP真实性的技术
  - 会话分析 — [concept] 分析网络会话的技术
  - IP画像 — [concept] 基于多维信息形成的IP特征描述
  - 威胁等级 — [concept] IP的威胁程度分级
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - synflood攻击 — [concept] SYN洪泛攻击
  - 重传认证 — [concept] SYN Flood防御中的一种认证机制，利用攻击报文不具备重传特性来过滤攻击报文。
  - syncookie认证 — [concept] SYN Flood防御中的一种认证机制，对SYN报文进行cookie认证，分为right seq和error seq两种。
  - rightseq — [concept] syn cookie认证的一种类型。
  - errorseq — [concept] syn cookie认证的一种类型。
  - IP信誉库过滤 — [concept] SYN Flood防御中的一种过滤机制，通过IP信誉库识别并过滤僵尸网络IP发起的攻击报文。
  - 源IP阈值过滤 — [concept] SYN Flood防御中的一种过滤机制，通过设置源IP阈值，对超过阈值的IP进行限速或加入黑名单。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 源IP — [concept] 源站的 IP 地址
  - 白名单 — [concept] 允许访问的域名或地区列表
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 流量带宽 — [concept] 监控项目中关于流量和带宽的指标类别
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 僵尸网络 — [concept] 被恶意软件控制并用于发起攻击的计算机网络
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - ISO — [acronym] 国际标准化组织认证
  - 游戏 — [concept] 电子游戏或网络游戏
  - websocket — [contact] WebSocket，一种全双工通信协议。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### 2.**4.2 原理和技术实现**
精准访问控制模块的核心是精准访问控制规则设计。精准访问控制规则的构成分为匹配条件和处置方式。用户可通过设置匹配类型、匹配逻辑/目标建立匹配条件，并通过设置处置方式建立一条完整的访问规则。
规则的优先级默认设定为新旧覆盖，新设置的访问规则优先级会比旧的规则优先级高。用户也可以通过手动调整优先级的方式将访问规则优先级升高或降低，置顶或置底，以获得最优的防护效果。
匹配条件的可配字段和逻辑包括：
表格：匹配字段 字段描述 匹配逻辑 URL 访问请求的URL地址 包含 不包含 等于 不等于 IP 访问请求的来源IP，支持填写IP或IP段 等于 不等于 Referer 访问请求的来源网址，即该访问请求是从哪个页面跳转产生的 包含 不包含 不存在 长度大于 长度等于 长度小于 来路域名 访客通过该域名搜索或浏览目标域名 等于 不等于 访客区域 访客所在区域 属于 不属于 User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息 包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于 请求类型 访问请求的类型，常用的包括POST、GET等 属于 不属于 URL请求参数 URL地址中的参数部分，包括Host、Content-Type、Cookie、Content-Length等 包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于 POST请求参数 请求的content-type为x-www-form-urlencoded时，请求Body里的参数键值对 包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于 URL查询字符串 URL查询字符串：请求URL“？”之后的部分，如a=1&b=2 包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于 请求头 HTTP请求头部字段，可指定某一个字段设置策略 包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于 请求时间 访问云安全节点的请求发起时间 属于 不属于 请求方法 访问云安全节点的请求方法，如HEAD、GET、POST、PUT等 等于 不等于 请求协议 访问云安全节点的请求协议，如HTTP、HTTPS、Websocket等 属于 不属于 设备类型 访问云安全节点的终端应用类型，如QQ浏览器、微信浏览器、PC浏览器等 等于 不等于 IP类型 访问云安全节点的客户端IP的属性，如搜索引擎、合作伙伴、IDC、僵尸网络等 等于 不等于 后缀 请求URL的文件名后缀，如jpg、png、css、php等 等于 不等于 服务端口 请求的云安全节点的服务器端口，如80，443 等于 不等于 IP请求频率 客户端发出请求的频率 大于 X秒Y次 单IP单URL请求频率 客户端发出单个URL的请求频率 大于 X秒Y次 源响应状态码 源服务器响应的请求状态码，如403，404，405等 状态码 等于 X秒Y次 状态码 大于 X秒Y次 状态码 大于等于 X秒Y次
表格1：
列包括：匹配字段、字段描述、匹配逻辑。
匹配字段为URL；字段描述为访问请求的URL地址；匹配逻辑为包含 不包含 等于 不等于。
匹配字段为IP；字段描述为访问请求的来源IP，支持填写IP或IP段；匹配逻辑为等于 不等于。
匹配字段为Referer；字段描述为访问请求的来源网址，即该访问请求是从哪个页面跳转产生的；匹配逻辑为包含 不包含 不存在 长度大于 长度等于 长度小于。
匹配字段为来路域名；字段描述为访客通过该域名搜索或浏览目标域名；匹配逻辑为等于 不等于。
匹配字段为访客区域；字段描述为访客所在区域；匹配逻辑为属于 不属于。
匹配字段为User-Agent；字段描述为发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息；匹配逻辑为包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于。
匹配字段为请求类型；字段描述为访问请求的类型，常用的包括POST、GET等；匹配逻辑为属于 不属于。
匹配字段为URL请求参数；字段描述为URL地址中的参数部分，包括Host、Content-Type、Cookie、Content-Length等；匹配逻辑为包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于。
匹配字段为POST请求参数；字段描述为请求的content-type为x-www-form-urlencoded时，请求Body里的参数键值对；匹配逻辑为包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于。
匹配字段为URL查询字符串；字段描述为URL查询字符串：请求URL“？”之后的部分，如a=1&b=2；匹配逻辑为包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于。
匹配字段为请求头；字段描述为HTTP请求头部字段，可指定某一个字段设置策略；匹配逻辑为包含 不包含 等于 不等于 不存在 长度大于 长度等于 长度小于。
匹配字段为请求时间；字段描述为访问云安全节点的请求发起时间；匹配逻辑为属于 不属于。
匹配字段为请求方法；字段描述为访问云安全节点的请求方法，如HEAD、GET、POST、PUT等；匹配逻辑为等于 不等于。
匹配字段为请求协议；字段描述为访问云安全节点的请求协议，如HTTP、HTTPS、Websocket等；匹配逻辑为属于 不属于。
匹配字段为设备类型；字段描述为访问云安全节点的终端应用类型，如QQ浏览器、微信浏览器、PC浏览器等；匹配逻辑为等于 不等于。
匹配字段为IP类型；字段描述为访问云安全节点的客户端IP的属性，如搜索引擎、合作伙伴、IDC、僵尸网络等；匹配逻辑为等于 不等于。
匹配字段为后缀；字段描述为请求URL的文件名后缀，如jpg、png、css、php等；匹配逻辑为等于 不等于。
匹配字段为服务端口；字段描述为请求的云安全节点的服务器端口，如80，443；匹配逻辑为等于 不等于。
匹配字段为IP请求频率；字段描述为客户端发出请求的频率；匹配逻辑为大于 X秒Y次。
匹配字段为单IP单URL请求频率；字段描述为客户端发出单个URL的请求频率；匹配逻辑为大于 X秒Y次。
匹配字段为源响应状态码；字段描述为源服务器响应的请求状态码，如403，404，405等；匹配逻辑为状态码 等于 X秒Y次 状态码 大于 X秒Y次 状态码 大于等于 X秒Y次。
### **2.5.1 模块说明**
ADS基于独有的乐高松耦合分布式架构，支持ISO三至七层的全链路流量防御，对常见的三至七层DDoS攻击具有很强的防御能力，并通过自学习和特征处置联动有效防御各类变种的DDoS攻击。并且由于其松耦合的架构，各个模块相互独立，不互相影响，支持灵活横向扩展和灾备冗余；各个防御集群收敛聚合管理，方便运维。
ADS解决了传统TCP防护的两大核心痛点：TCP链接中断与TCP反射攻击。
在防御ACK Flood攻击时，依赖特定的防御算法和智能分流架构设计，已经建立连接的TCP连接不会中断。解决了以往在防御ACK Flood攻击时造成用户TCP连接中断，对业务产生影响，特别是一些长连接的场景，游戏、下载等一些业务场景。
黑客利用公网服务器的开放服务进行反射Syn-Ack报文，由于此类攻击具有协议栈行为可以穿透虚假源认证算法，并且公网的开放服务数量庞大将反射源加入黑名单难度很大。YUNDUN ADS特有的客户源站自学习神经元算法，可以识别并且区分客户源站数据包与攻击数据包，有效过滤TCP反射报文。
### **2.5.2.1 工作原理与核心功能**
ADS包含引流模块、黑洞模块、检测防御模块、大数据分析模块。
• 1. **引流模块**
当目的IP流量需要进行清洗时，此模块通过路由通告的方式，将流经上层交换机的流量牵引至ADS进行清洗。支持BGP、OSPF等多种路由协议方式的流量牵引，ADS与上层交换机（路由器）建立BGP或OSPF邻居，ADS向上层交换机（路由器）通告被防护IP的32位路由信息，将被防护IP的流量牵引至ADS进行清洗。如果ADS出现故障，邻居自动断开，被牵引的流量仍可以通过默认路由到达源站。
• 2. **黑洞模块**
虽然ADS可以清洗掉攻击流量保护源站，但当攻击流量带宽达到ADS入向带宽的极限时，仍将导致DDoS攻击成功，源站无法服务。这种情况不仅仅影响单IP，而且影响整个ADS下的所有被防护IP甚至整个ADS所在的机房。黑洞模块将达到一定流量阈值的IP，通过BGP、OSPF路由通告或接口调用的方式，通知上层交换机将此IP黑洞掉。从而达到舍小保大的目的。
• 3. **检测防御模块**
ADS攻击检测防御模块可以对多种攻击进行检测防御，检测防御攻击类型包括：land flood、icmp flood、syn flood、syn-ack flood、tcp反射、ack flood、fin/rst flood、连接耗尽、tcp分片、udp分片、DNS 反射放大等。
通过GEOIP过滤、黑白名单过滤、报文合法性检查、IP信誉库过滤、虚假源IP认证、会话分析等多种方法技术对流量进行层层检查过滤，保证攻击流量能被相应的检测防御算法识别过滤。
• 4. **大数据分析模块**
ADS可以过源IP认证的方式过滤掉所有的虚假源IP的攻击流量，而且还可以通过设置防御阈值，将并发连接数和新建连接数大于特定阈值的源IP加入黑名单。通过设置静态阈值的方式将源IP加入黑名单很容易产生误封的情况，特别是规模庞大的僵尸网络发起的CC攻击，单个IP的并发连接数和新建连接数都很小，通过阈值的方式很难区分攻击IP与正常访客的IP。此时将可疑源IP访问信息输入到大数据分析模块进行分析，大数据分析模块通过多种维度信息进行关联分析，形成IP画像，标记IP的威胁等级，输出IP信誉库。ADS通过匹配IP信誉库，可以精准过滤掉高危IP的攻击流量。增加防御成功率，降低误封率。
### **2.6.2.2 核心功能技术实现**
• - syn flood攻击防御
当ADS检测到某被防御IP 的syn 报文的速率超过阈值后，此IP进入syn flood攻击防御状态，防御syn flood主要分为以下步骤：
• 1. **重传认证**
如果ADS对每个syn数据包都做syn cookie认证的话，当入向攻击带宽非常大的时候，ADS的出向认证带宽也会非常大。因为大部分sys flood攻击都为随机源IP随机端口攻击，不具备重传特性，利用重传特性可以过滤掉大部分的攻击报文。就算攻击报文具备重传特性，在一定的时间内只会对重传的报文做一次syn cookie认证，大大降低了出向的认证带宽。
• 2. **syn cookie认证**
因为有的伪造的syn报文可以突破重传认证，所以需要对syn报文进行syn cookie认证。syn cookie认证分为right seq和error seq两种。
right seq：
error seq：
• 3. **IP信誉库过滤**
当syn报文突破重传认证和syn cookie认证后，可以认为此报文的源IP为一个真实的IP。有的syn flood攻击，是大规模的僵尸网络用真实IP发起的攻击，可以突破重传认证和syn cookie认证，此时通过IP信誉库识别此IP是否为僵尸网络IP，过滤掉僵尸网络IP发起的syn攻击报文。
• 4. **源IP阈值过滤**
有的僵尸网络不在IP信誉库中，大部分僵尸网络IP发送的syn 报文频率都明显高于正常用户IP发起的syn报文频率。可以通过设置源IP阈值，将超过阈值的IP进行限速或者加入黑名单。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.