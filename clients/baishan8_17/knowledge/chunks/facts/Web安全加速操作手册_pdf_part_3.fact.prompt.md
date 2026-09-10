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

Document: Web安全加速操作手册.pdf [part 3]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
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
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 放行 — [concept] 允许请求通过的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - 匹配条件 — [concept] 访问规则中用于匹配请求的条件部分
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - 单IP单URL请求频率 — [concept] 单个IP对单个URL的请求频率指标
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 匹配逻辑 — [concept] 用于匹配字段的规则，如包含、不包含、等于、不等于等
  - 云安全节点 — [concept] 提供云安全服务的节点
  - 源响应状态码 — [concept] 源服务器响应的请求状态码
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 添加网站 — [concept] 将网站接入Web安全加速的操作
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - YUNDUN默认词库 — [product] YUNDUN提供的默认敏感词库
  - 默认模式 — [concept] 使用YUNDUN专人定期更新的敏感词库的模式
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 白名单 — [concept] 允许访问的域名或地区列表
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 防护等级 — [concept] 防CC功能中的防护严格程度等级，分为默认、普通、严格和验证码四种
  - 算法签名 — [concept] 用于请求校验的算法签名机制
  - ATD智能引擎 — [product] 用于甄别分类机器人程序的智能引擎
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - Bots类型 — [concept] 系统预设的12种机器人程序类型
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - 管理规则 — [concept] 对已添加规则进行管理的操作规则
  - 匹配记录 — [concept] 规则的命中记录
  - 防DDoS — [concept] 防止分布式拒绝服务攻击的功能
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 批量添加网站 — [concept] 一次性添加多个网站的功能
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 域名选择 — [concept] 批量配置中的域名选择步骤
  - 手动选择 — [concept] 手动选择域名的方式
  - 按组选择 — [concept] 按组选择域名的方式
  - 域名节点调度 — [concept] 批量修改域名节点状态的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - TCP安全加速网络 — [concept] TCP安全加速的网络类型
  - TCP安全加速套餐 — [product] 一种安全加速服务套餐，针对TCP协议
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 防护策略 — [concept] 用于配置防护行为的策略
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - Web安全加速网络 — [contact] Web安全加速的网络类型
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 5.1.6.2.内容替换
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持YUNDUN 默认词库、定制专属敏感词库，可避免因敏感信息导致的业务系统被关停的风险。
开启自名单后只允许自名单中城名访词，开启黑名单后只禁止墨名单中城名访间
过滤和替换敏感信息、反动言论和淫秽内容 
1.默认模式·使用 YUNDUN专人定期画新的教感词岸 
2. 自定义模式：用户需要设置自定义敏感词，系统仅对自定义敏感词进行检测 
3. 温合模式：敏感词座取 YUNDUN默认词座与用户自定义敏感词并集 
4. 敏感词默认替换为\* 
5.自定义敏感词的设置上限为100个，单个敏感词长度上限为25个字 
自定义敏感词 添加 
数感词替换为
## 5.1.7. 业务安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【业务安全】；
## 5.1.7.1.防盗链
保护网站资源不被外部盗用；
## 5.1.7.2.区域屏蔽
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问；
区域屏蔽 可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
开启白名单后只允许白名单中地区访间，开启黑名单后只禁止黑名单中地区访问城名 
支持按国家、省市维度进行配置 
电踏准访问控制引整驱动，开启防御后具体防御策略配置请至随准访问控制引警处查看
## 5.1.7.3.源站保护
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的请求将被丢弃，可有效防止回源请求过大导致服务器过载
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的清求格被丢弃，可有效防止回源清求讨大导致服务器过载 
2. 设置前请确认正常业务回源请求大小，否则可能影响业务使用体验 
回源请求数
## 5.1.7.4.防 CC
有效防止 CC 攻击。YUNDUN 全局默认对搜索引擎放行，防护等级分为默认、普通、严格和验证码四种，防护的严格程度层层递进，适合对服务体验和安全性侧重不同的用户。
置 
默认：系统只对灾难性攻击行为为用户进行安全拦截 
普通：系统会智能识别出可疑请求，并且自动选择合适的验证方式（建议正在遗受到CC攻击时开启） 
严格：建议仅在正在受到CC攻击且防御不佳时开启
## 5.1.7.5.访客鉴权
通过算法签名对请求进行校验，可 100%识别针对应用的各种 CC攻击，无漏报误报，适用于 APP和API 场景；
注：访客鉴权一旦开启，该域名下的所有请求必须鉴权通过才能正常访问，斗则请求将被拒绝，务必对接测试通过后再切业务。
访客鉴权 
开启访问鉴权功能前，请将生成的密钥部署到请求中，并按援入文档步逐完成清求签名。 
开启此功能后，安全节点将开启访问校验，校验通过的予以放行，未通过校验的请求将被拦截。接入幕助
## 5.1.7.6.Bot 行为管理
使用 ATD 智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略；
系统预设 12 种 Bots 类型，用户可以选择相应的 Bots 进行处置方式的选择，处置方式有：通用、观察、阻断、封禁、人机验证、密网牵引；
## 5.1.8. 精准访问控制
【Web 安全加速-业务列表】点击【控制台】按钮，进入【精准访问控制】；
## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
表格：匹配字段 字段描述 匹配逻辑 URL 访问请求的 URL 地址 包含不包含等于不等于 IP 访问请求的来源IP，支持填写IP或IP段 等于不等于 Referer 访问请求的来源网址，即该访问请求是从哪个页面跳转产生的 包含不包含不存在长度大于长度等于长度小于 来路域名 访客通过该域名搜索或浏览目标域名 等于不等于 访客区域 访客所在区域 属于不属于 User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息 包含不包含等于不等于不存在长度大于长度等于长度小于 请求类型 访问请求的类型，常用的包括 POST、GET 等 属于不属于 URL 请求参数 URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等 包含不包含等于不等于不存在长度大于长度等于长度小于 POST 请求参数 请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对 包含不包含等于不等于不存在长度大于长度等于长度小于 URL 查询字符串 URL 查询字符串：请求URL“？”之后的部分，如a=1&b=2 包含不包含等于不等于不存在长度大于长度等于长度小于 请求头 HTTP 请求头部字段，可指定某一个字段设置策略 包含不包含等于不等于不存在长度大于 请求时间 访问云安全节点的请求 长度等于 长度小于 属于 不属于 请求方法 发起时间 访问云安全节点的请求 方法，如 HEAD、GET、 等于 不等于 请求协议 POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等 属于 不属于 设备类型 访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等 等于 不等于 IP类型 访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵 等于 不等于 后缀 尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等 等于 不等于 服务端口 请求的云安全节点的服 务器端口，如 80，443 等于 不等于 IP请求频率 单IP 单 URL 请求频率 客户端发出请求的频率 客户端发出单个 URL 的 • 大于 X秒Y次 • 大于 X秒Y次 源响应状态码 源服务器响应的请求状 态码，如403，404，405 等 状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次
表格1：
列包括：匹配字段、字段描述、匹配逻辑。
匹配字段为URL；字段描述为访问请求的 URL 地址；匹配逻辑为包含不包含等于不等于。
匹配字段为IP；字段描述为访问请求的来源IP，支持填写IP或IP段；匹配逻辑为等于不等于。
匹配字段为Referer；字段描述为访问请求的来源网址，即该访问请求是从哪个页面跳转产生的；匹配逻辑为包含不包含不存在长度大于长度等于长度小于。
匹配字段为来路域名；字段描述为访客通过该域名搜索或浏览目标域名；匹配逻辑为等于不等于。
匹配字段为访客区域；字段描述为访客所在区域；匹配逻辑为属于不属于。
匹配字段为User-Agent；字段描述为发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求类型；字段描述为访问请求的类型，常用的包括 POST、GET 等；匹配逻辑为属于不属于。
匹配字段为URL 请求参数；字段描述为URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为POST 请求参数；字段描述为请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为URL 查询字符串；字段描述为URL 查询字符串：请求URL“？”之后的部分，如a=1&b=2；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求头；字段描述为HTTP 请求头部字段，可指定某一个字段设置策略；匹配逻辑为包含不包含等于不等于不存在长度大于。
匹配字段为请求时间；字段描述为访问云安全节点的请求；匹配逻辑为长度等于 长度小于 属于 不属于。
匹配字段为请求方法；字段描述为发起时间 访问云安全节点的请求 方法，如 HEAD、GET、；匹配逻辑为等于 不等于。
匹配字段为请求协议；字段描述为POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等；匹配逻辑为属于 不属于。
匹配字段为设备类型；字段描述为访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等；匹配逻辑为等于 不等于。
匹配字段为IP类型；字段描述为访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵；匹配逻辑为等于 不等于。
匹配字段为后缀；字段描述为尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等；匹配逻辑为等于 不等于。
匹配字段为服务端口；字段描述为请求的云安全节点的服 务器端口，如 80，443；匹配逻辑为等于 不等于。
匹配字段为IP请求频率 单IP 单 URL 请求频率；字段描述为客户端发出请求的频率 客户端发出单个 URL 的；匹配逻辑为• 大于 X秒Y次 • 大于 X秒Y次。
匹配字段为源响应状态码；字段描述为源服务器响应的请求状 态码，如403，404，405 等；匹配逻辑为状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次。
## 5.1.8.2.新增精准访问控制策略
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略；
## 匹配条件
处置方式
## ➢ 管理规则
用户可对已添加的规则进行暂停、启用、删除、刷新、优先级排序等操作、以及通过处置方式或者匹配条件进行搜索
## ➢ 策略管理页面-匹配记录
点击匹配记录按钮，将跳转至统计报表-精准访问控制页面，并默认筛选该规则的命中记录；
## 5.1.9.1.防 DDoS
体验版不支持防 DDoS，如遇 DDoS 攻击，YUNDUN 会将域名解析回源停止服务；
已开启套餐所分配的资源池内全力防御服务；
## 5.1.9.2.网络安全
基于 DNS 安全流量接管，隐藏源服务器 IP；
## 5.1.10.1. 批量添加网站
在【Web 安全加速-业务列表】处点击“批量添加网站”按钮，进入“批量添加网站”页面；
批量添加网站：一次性最多添加 500 个网站，使用回车键分隔多个网站；
➢ 是否为网站添加源 IP：选中后，会弹出添加源站操作，点击添加，弹出新增源站设置窗口；
➢ 是否添加到分组：选中后，会弹出添加到分组操作，点击添加，弹出新增源站设置窗口；
注意：本次添加源站仅允许添加 80、443 端口的源站；即在批量添加网站时，
网站所能添加源 IP最多有两个监听端口的源站数据；
## 5.1.10.2. 批量配置
用户勾选需要批量配置的网站，勾选完成后，点击“批量配置”按钮，跳转至批量配置页面；（可提前勾选或进入批量配置后再次选择确认）
注：仅允许审核通过、审核中的域名进行批量配置；
## 5.1.10.2..1. 批量配置-域名选择
在批量配置页面，用户可根据自己的需求通过【手动选择】和【按组选择】的方式重新筛选域名；
当用户通过【手动选择】的方式点击清空已选后，用户可选择全选，也可查询后全选；（无法选择非审核通过、审核中的网站）
域名节点调度可批量修改域名节点状态；
保留原配置:针对所选网站，不做节点状态的修改；
回源：针对所选网站，网站批量回源；
Web安全加速网络：针对所选网站，批量修改为 Web安全加速网络；
TCP安全加速网络：针对所选网站，批量修改为 TCP安全加速网络；
注：当网站已开通 TCP安全加速套餐时，只能选择回源、TCP 安全加速网络，当切换为Web安全加速网络时会切换失败；
所选网站含有审核中网站时，不可点击域名节点调度配置按钮；
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.