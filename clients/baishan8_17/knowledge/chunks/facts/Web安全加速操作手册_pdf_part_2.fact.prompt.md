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

Document: Web安全加速操作手册.pdf [part 2]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - 大数据人工智能攻击识别引擎 — [concept] 基于大数据和人工智能的攻击识别引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 缓存策略 — [concept] 配置缓存行为的策略，包括缓存类型和缓存时间等
  - 缓存类型 — [concept] 缓存策略中的分类，如后缀名、精准匹配等
  - 忽略URL — [concept] 缓存策略中忽略URL参数的选项
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - Range回源 — [concept] 支持 Range 请求的回源功能，可提高缓存命中率
  - 回源请求时长 — [concept] 安全节点回源请求的 TCP 建连超时等待时间
  - 回源健康检查 — [concept] 对多个源 IP 进行健康检查，失败次数超限时禁用该源 IP
  - 回源保持长连接 — [concept] 回源时复用现有连接的功能，需源服务器支持 keepalive
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 静态资源缓存规则 — [concept] 控制台默认添加的静态资源缓存规则
  - 缓存策略优先级 — [concept] 设置缓存策略的优先级
  - 精确匹配 — [concept] 缓存规则中的精确匹配类型
  - 模糊匹配 — [concept] 缓存规则中的模糊匹配类型
  - 游客缓存类型 — [concept] 缓存规则中的游客缓存类型
  - 回源失败次数 — [concept] 回源健康检查中设置的失败次数阈值
  - 回源失败统计时间间隔 — [concept] 回源健康检查中统计失败次数的时间间隔
  - 回源失败禁用不可用IP时间 — [concept] 回源健康检查中禁用不可用 IP 的时间
  - TCP建连超时 — [concept] TCP 连接建立的超时时间
  - keepalive — [concept] TCP 连接保活机制
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 缓存命中率 — [concept] 缓存命中的比例
  - 响应速度 — [concept] 系统响应的速度
  - 缓存优先级 — [concept] 设置缓存优先级的顺序，从上往下优先级由高到低
  - Cache-Control — [concept] HTTP请求头，控制缓存行为
  - Pragma — [concept] HTTP请求头，控制缓存行为
  - 缓存时忽略URL中的参数 — [concept] 控制缓存时是否忽略用户请求URL中问号之后的参数
  - 参数顺序识别 — [concept] 忽略URL中参数的排序，只缓存一份资源的功能
  - 遵循源站响应头部缓存规则 — [concept] 客户端缓存时间遵循源站设置的生效时长的规则
  - 页面压缩 — [concept] 对静态文件进行压缩的功能
  - Gzip — [concept] 一种网页资源压缩格式
  - 异步加载 — [concept] 使页面渲染不被长时间运行的脚本阻断的功能
  - 全链路优化 — [concept] 优化网站访问链路，提升访问性能的功能
  - 移动端跳转 — [concept] 将来自移动端的请求自动重定向到指定URL的功能
  - 永远在线 — [concept] 源站宕机时提供网站快照内容的功能
  - 浏览器缓存优化 — [concept] 通过移除请求头中Entity Tags优化前端性能的功能
  - EntityTags — [concept] HTTP实体标签，用于缓存验证
  - 搜索引擎优化 — [concept] 指定IP让蜘蛛爬取，提高搜索引擎检索效率的功能
  - 搜索引擎回源IP — [concept] 搜索引擎回源使用的IP地址
  - HTTP跳转HTTPS — [concept] 一种配置项，用于将HTTP请求重定向到HTTPS。
  - 全量跳转 — [concept] 对所有HTTP请求强制重定向为HTTPS的方式
  - 指定浏览器跳转 — [concept] 仅对支持SNI的浏览器的HTTP请求重定向为HTTPS的方式
  - SNI — [acronym] SNI，服务器名称指示，用于在TLS握手时指定主机名。
  - OCSPStapling — [concept] 由优化节点获取网站证书状态并主动推送给浏览器的功能
  - OCSP — [acronym] OCSP，在线证书状态协议，用于检查证书状态。
  - 高防IP套餐 — [product] 提供高防IP服务的套餐
  - 自定义HTTP响应头 — [concept] aliases=HTTP自定义响应头 允许用户自定义HTTP响应头中的header信息的功能。
  - 观察模式 — [concept] 漏洞攻击防护的一种模式，实时检测分析攻击但不进行拦截。
  - 拦截模式 — [concept] 漏洞攻击防护的一种模式，发现攻击时进行实时拦截。
  - 封禁模式 — [concept] 漏洞攻击防护的一种模式，实时拦截攻击并将攻击IP加入黑名单。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - WAF拦截页面定制 — [concept] 一种配置功能，用于定制WAF拦截页面。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 创建快照 — [concept] 创建网站快照的操作，支持备份首页或全站内容。
  - 快照操作 — [concept] 对网站快照进行立即刷新、预览、配置、删除等操作。
  - 快照使用 — [concept] 使用网站快照的相关功能或流程。
  - 默认YUNDUN错误页面 — [concept] 由YUNDUN提供的默认错误页面。
  - 默认源站错误页面 — [concept] 由源站提供的默认错误页面。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - 浏览器渲染抓取 — [concept] 一种抓取方式，开启后爬虫以JS方式抓取页面内容。
  - 黑名单URL — [concept] 在网站快照配置中，指定不抓取的URL列表。
  - 快照服务 — [concept] 提供分时、分区的数据快照功能，用于保障业务系统安全
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 缓存 — [concept] 缓存数据
  - 不缓存 — [concept] 不缓存数据
  - Gzip压缩 — [concept] Gzip压缩，一种文件压缩技术，用于减少传输数据量。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 高防 — [jargon] 高防IP或高防服务
  - HTTP/HTTPS — [concept] 超文本传输协议及其安全版本
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - Shell — [concept] 操作系统的命令行解释器
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - ISO — [acronym] 国际标准化组织认证
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 5.1.2.3.Range 回源
需要源站支持 Range请求，开启后可以按块缓存，按需回源，提高缓存命中率和相应速度；
Range 回源 需要源站支持Ranqe请求，开启后可以按块缓存，按需回源，提高缓存命中率和响应速度 
OFF 
只对下面这些文件后缀名生效 
视频：AVI,MP4、RMVBFLV、WMV,MOV,3GP、ASF、MPG,F4V、MKV,VOB、M3U8、TS、DAT、RM 
音频：MP3、OGG、M4A、WMA、AIF、AU 
安装包：APK、ZIP、EXE、RAR、IPA、PXL、DEB、SIS、JAR、XAP 
其他: SO. CUE. CCD. MDS. IMG. 7Z. CAB. DHP. GZ. ISO. MPO. PBCV. PXL. ONP. P00, XY. XY2
## 5.1.2.4.回源请求时长
安全节点的回源请求 TCP 建连超时等待时间。默认值为 30 秒，最高不超过300 秒；
回源请求时长 
安全节点的回源清求TCP建连超时等待时间默认为30秒，您可以根据实际需求设置国源清求的最长等待时间，最长不超过300s。
## 5.1.2.5.回源健康检查
对于存在多个源 IP时，当安全节点在指定时间间隔内回源到某个源的失败次数连续超过指定次数时，将在指定时间内禁用此源 IP。
回源健康检查 对于存在多个源IP，当安全节点在指定时间间隔内回源到某个源的失败次数超过指定次数时，将在指定时间内禁用此源IP 
回源失败次数 
回源失败统计时间间隔 
回源失败禁用不可用IP时间
## 5.1.2.6.回源保持长连接
回源使用连接保活可以复用现有的连接（需源服务器支持 keepalive），避免每次请求都重新建立 TCP请求，可大幅提升回源性能，减小延迟。
## 5.1.3. 性能优化
【Web安全加速-业务列表】点击【控制台】按钮，进入【性能优化】；
## 5.1.3.1.高级缓存
该功能可以针对不同“后缀名”和“目录路径”及“精确匹配”的资源进行服务器缓存的设置，您可自定义资源的缓存过期时间，且支持设置缓存策略优先级。
➢ 控制台里默认添加了一条静态资源缓存规则，点击编辑可进行修改。
➢ 点击【新增】，增加缓存规则，下拉选择后缀名、精确匹配、模糊匹配、目录、游客缓存类型。
## ➢ 说明
⚫ 通过上下按钮调整顺序设置缓存优先级，从上往下优先级由高到低。不缓存优先级>缓存优先级(由上往下)
⚫ 忽略请求头中 Cache-Control 和 Pragma：默认开启，忽略本请求头在有缓存的情况下使用缓存响应，而不向源服务器请求
⚫ HTTP / HTTPS 缓存共用：同一份资源文件，HTTP 和 HTTPS 下共用缓存，可提升缓存命中率
⚫ 缓存时忽略 URL 中的参数：控制缓存时是否忽略用户请求 URL 中问号之后的参数，默认情况下不会忽略“？”之后的参数
⚫ 参数顺序识别：可将URL中参数相同，但是顺序不同的资源内容，忽略参数的排序，只缓存一份，可有效提高缓存命中率
⚫ 遵循源站响应头部缓存规则：客户端缓存时间遵循源站设置的生效时长；
## 5.1.3.2.页面压缩
支持对静态文件进行压缩，有效减小用户传输内容大小，优化内容分发效率，目前支持缓存JS、CSS、HTML文件类型。
页面压缩 Gzip压缩网页资源，节约传输内容，提高访问速度，有效改善动态页面的加速支持
à JS css HTML
## 5.1.3.3.WebP 自适应
默认关闭，Web 安全加速节点智能判断浏览器是否支持 WebP，来决定返回
WebP 格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度。
WebP自适应 CDN节点智能判断浏览器是否支持 WebP，来决定返回 WebP格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度，此功能需要相应的资源启用了缓存
## 5.1.3.4.异步加载
默认开启并锁定异步加载功能，该功能使得页面渲染不再因为加载长时间而被阻断。
异步加载使页面的渲染不再因为加载长时间运行的脚本而被阻断
## 5.1.3.5.全链路优化
默认开启并锁定全链路优化功能，该功能优化网站访问链路，提升网站访问 性能。
全链路优化通过大数据网络感知智能调度、TCP优化、路由优化、保障访客--CDN网络--源站最佳链路
## 5.1.3.6.移动端跳转
将来自移动端的请求自动重新定向到指定的 URL，输入带协议头的 URL并开启开关，则可实现移动端跳转功能。
移动端跳转 
将来自移动终端的请求自动重定向到指定的URL 
输入跳转后的URL，以http(https)开头
## 5.1.3.7.永远在线
该功能需配合网站快照使用，该功能开启后，当检测到源站宕机，则立即将网站快照里爬取的网站静态内容对外提供展示，保证网站永远在线。
永远在线 当源站出现宕机，将已存在的网站快照内容提供访客访问。 
请联系商务创建相应快照后，开启本功能
创建网站快照后开启永远在线功能；
## 5.1.3.8.浏览器缓存优化
当网站部署在多台服务器上，建议开启该功能，提升前端性能。
浏览器缓存优化 通过移除请求头中 Entity Tags优化前端性能
## 5.1.4. 高级缓存
【Web安全加速-业务列表】点击【控制台】按钮，进入【高级配置】；
## 5.1.4.1.搜索引擎优化
支持输入指定 IP 让搜索引擎线路访问(如接入方式为 NS，则可直接在云安全加速—DNS 安全加速模块内进行搜索引擎线路的添加)
搜索引擎优化 指定IP让蜘蛛爬取，提高搜索引擎检索效率 
搜索引擎回源IP 更新
## 5.1.4.2.HTTPS
回源配置里添加 HTTPS协议类型加速的域名及源站设置，然后在证书管理模块中上传证书。上传后须在 Web安全加速-业务列表控制台—高级配置—HTTPS版块里选择证书并进行相应配置，方可开启 HTTPS加速。
表格：HTTP 跳转 HTTPS 方式 说明 关闭 不对用户请求进行强制跳转 全量跳转 对所有 HTTP 请求强制重定向为 HTTPS 指定浏览器跳转 仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS
表格1：
列包括：HTTP 跳转 HTTPS 方式、说明。
HTTP 跳转 HTTPS 方式为关闭；说明为不对用户请求进行强制跳转。
HTTP 跳转 HTTPS 方式为全量跳转；说明为对所有 HTTP 请求强制重定向为 HTTPS。
HTTP 跳转 HTTPS 方式为指定浏览器跳转；说明为仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS。
## 5.1.4.3.OCSP Stapling
浏览器需要使用 OCSP 服务检验网站证书的合法性，这里由优化节点获取网站证书的状态，主动推送给浏览器，避免因此造成的用户访问延迟；
## 5.1.4.4.WebSocket
开启开关后，即可支持 WebSocket 协议。
（仅限开通Web安全加速高级版及以上或高防 IP套餐后支持WebSocket）
WebSocket 开启WebSocket服务 开启开关 OFF
## 5.1.4.5.自定义 HTTP 响应头
设置 HTTP 响应头中的 header 信息，目前已预设9 个HTTP 请求参数且支持自定义HTTP响应头；
## 5.1.4.6.500 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
500页面定制 
当启用自定义 HTML 模式，可以通过编辑 HTML 代码自定义500页面，代码中不能包含JS
## 5.1.4.7.502/504 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
502 /504 页面定制
## 5.1.4.8.公益 404
定制专属 404 页面，当前支持默认源站错误页面、自定义 HTML、公益404；
## 5.1.5. 应用安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【应用安全】；
## 5.1.5.1.漏洞攻击防护
基于大数据人工智能攻击识别引擎，可防御 SQL 注入、XSS 攻击、恶意扫描等各种漏洞攻击。同时通过访客行为和安全大数据分析，深层次拦截 WebShel。可以在左上角下拉菜单栏里选择更换防护模式。
## ➢ 模式分为观察模式、拦截模式和封禁模式
观察模式：实时检测分析攻击，但不对攻击进行拦截
拦截模式：发现有攻击时，YUNDUN 进行实时拦截
封禁模式：发现有攻击时，YUNDUN 进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中
➢ 等级分为普通和严格
普通：较为宽松，基本无误防
严格：严格检查，综合多方面因子，可能导致误防
当您发现在严格模式下存在较多误拦截，或者业务存在较多不可控的用户输
智能算法模型，深度检测系统中存在的网站后门
入（例如富文本编辑器、技术论坛等），建议您选择普通模式
当您需要更严格地防护 SQL注入、命令执行、路径穿越时，建议您选择严格模式。
注：Web安全加速-体验版仅支持观察模式，且不支持开启 AI 引擎；
漏洞攻击防护 基于大数据人工智能攻击识别引警，可防御SOI注入 XSS攻击，恶意扫描等各种漏洞攻击，同时通过访客行为和安全大数据分 
析，深层次拦截WebShel 
如需具体配置，请跳转至精准访问控制 
1. 模式分为观察模式、拦截模式和封禁模式 观察模式 
观察模式：实时检测分析攻击，但不对攻击进行拦截 拦截模式 
拦截模式：发现有攻击时，YUNDUN进行实时拦截 
封禁模式：发现有攻击时，YUNDUN进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中 
2. 等级分为普通和严格 
普通：较为宽松，基本无误防 
严格：严格检查，综合多方面因子，可能导致误防 
当您发现在严格模式下存在较多误拦载，或省业备存在较多不可控的用户输入（例如富文本编报器，技术论坛等），建议您选择普通模式 
等级选择 普通 9 严格 
AI引擎
## 5.1.5.2.WebShell
智能算法模型，深度检测系统中存在的网站后门。
## 5.1.5.3.Web 蜜网
依多年攻防实战经验，推出了针对高风险攻击者使用的工具及其攻击手法的诱捕技术，同时支持多种实施部署方案。
开启 Web密网，选择开启模式，根据提示填写内容。
## 5.1.5.4.WAF 拦截页面定制
定制专属WAF拦截页面，不开启是默认使用Web安全加速提供的拦截页面。
WAF拦截页面定制 定制专属WAF拦截页面，不开启是默认使用Web应用防火墙提供的拦截页面 默认YUNDUN错误页面 
当启用自定义HTML模式，可以通过编辑HTML代码自定义拦截页面，代码中不能包含JS 默认YUNDUN错误页面
## 5.1.6. 内容安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【内容安全】；
## 5.1.6.1.网站快照
分区域、分时间对外提供快照访问控制，强烈建议在敏感时期启用网站快照访问控制，可100%保障内容安全。
## ➢ 创建快照
备份内容支持首页、全站；
支持每日定时抓取页面内容；
## ➢ 快照操作
支持立即刷新、预览、配置、删除网站快照；其中配置支持修改备份内容（首页/全站）、浏览器渲染抓取（需要网站支持浏览器渲染，开启后爬虫会以 JS方式抓取，但需明白，开启后会加大整体爬取时长）、每日定时更新（采取独家智能算法，每日定时抓取页面内容，若抓取失败，访客继续访问时，会再次抓取页面内容）、起始抓取页面、黑名单 URL；
## ➢ 快照使用
提供分时、分区的快照服务，保障业务系统的安全。网页遭受破坏和篡改后，自动调用备份内容对外提供服务，避免篡改页面流出，以免对业务系统信誉造成不良影响。当业务系统宕机或服务不可用时可以自动调用镜像内容对外提供服务，保证业务系统永远在线。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.