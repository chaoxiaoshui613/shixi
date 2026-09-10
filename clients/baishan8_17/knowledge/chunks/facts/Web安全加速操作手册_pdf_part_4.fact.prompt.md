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

Document: Web安全加速操作手册.pdf [part 4]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 精准访问控制规则 — [concept] 用于精准访问控制的核心规则，由匹配条件和处置方式构成
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 泛域名 — [concept] 支持添加的域名类型，可覆盖所有次级域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 子域名 — [concept] 主域名下的二级或更次级域名
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 源站配置 — [concept] 配置源站信息的页面
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 取源协议 — [concept] 从源站获取内容时使用的协议
  - 负载均衡方式 — [concept] 多源站取源时的负载均衡策略
  - 回源设置 — [concept] 配置网站回源类型的设置
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 缓存命中率 — [concept] 缓存命中的比例
  - 移动端跳转 — [concept] 将来自移动端的请求自动重定向到指定URL的功能
  - 浏览器缓存优化 — [concept] 通过移除请求头中Entity Tags优化前端性能的功能
  - HTTP跳转HTTPS — [concept] 一种配置项，用于将HTTP请求重定向到HTTPS。
  - 自定义HTTP响应头 — [concept] aliases=HTTP自定义响应头 允许用户自定义HTTP响应头中的header信息的功能。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - WAF拦截页面定制 — [concept] 一种配置功能，用于定制WAF拦截页面。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - 浏览器渲染抓取 — [concept] 一种抓取方式，开启后爬虫以JS方式抓取页面内容。
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - 线路设置 — [concept] 线路的配置设置
  - 追加 — [concept] 在现有基础上新增的添加方式
  - 缓存 — [concept] 缓存数据
  - 不缓存 — [concept] 不缓存数据
  - HSTS — [acronym] aliases=HTTPStrictTransportSecurity 一种安全机制，强制浏览器使用HTTPS连接。
  - TLS — [acronym] aliases=TransportLayerSecurity 一种加密协议，用于在网络通信中提供安全性。
  - 红网通用后台诱导 — [concept] 一种Web蜜网配置模式，用于诱导攻击者。
  - YUNDUN页面 — [product] 一种默认的WAF拦截页面，由YUNDUN提供。
  - 批量删除 — [concept] 一种操作，用于批量删除配置。
  - NS接入 — [concept] 通过NS（Name Server）方式接入域名的模式
  - TCP安全加速套餐 — [product] 一种安全加速服务套餐，针对TCP协议
  - 批量导出域名 — [concept] 批量导出域名列表的功能
  - 导出字段 — [concept] 导出操作中包含的数据字段
  - 所属主域名 — [concept] 域名所属的主域名
  - 接入模式 — [concept] 域名接入的方式
  - CNAME记录值 — [concept] CNAME记录的值
  - 回源类型 — [concept] 回源的类型
  - 源站信息 — [concept] 源站的相关信息
  - 分组管理 — [concept] 对域名分组进行管理的功能
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 域名分组 — [concept] 将域名进行分组管理
  - 分组批量配置 — [concept] 按分组进行批量配置的功能
  - 分组清理缓存 — [concept] 按分组清理缓存的功能
  - 清理缓存 — [concept] 清除缓存的操作
  - 整站刷新 — [concept] 刷新整个网站缓存的操作
  - 删除分组 — [concept] 删除分组的功能
  - 预热刷新 — [concept] 预热和刷新缓存的功能
  - 缓存预热 — [concept] 一种预先将内容缓存到节点以提升访问速度的功能
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 自有定制Web蜜网 — [contact] 一种Web蜜网配置模式，允许用户自定义蜜网。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 5.1.10.2..3. 回源配置-源站设置
可批量修改所选网站的源站设置；
源站设置策略分为：保留原配置、新增、修改
保留原配置：不对当前所选网站的源站做变更；
若用户仅使用 Web 安全加速体验版、高级版，用户网站所能添加的监听端
口为 80、443；
若用户使用 Web 安全加速商业版及以上或高防 IP 旗舰版及以上套餐，用户网站可添加非标端口；
修改-回源设置变更：基于监听端口修改源站配置，当所选网站未添加该端口时无效；
修改-监听端口变更：批量修改已有监听端口信息；（请您知悉：当变更后监听端口为多个时，线路设置中端口配置无效）
当回源设置变更时，线路设置的添加策略分为追加、覆盖添加；
追加：在当前端口已有源站的基础上新增主线路或备线路；
覆盖添加：删除当前端口已配置的源站，重新添加源 IP；
## 5.1.10.2..4. 性能优化-高级缓存
高级缓存开关新增保留原配置选项，即不对所选网站是否开启做调整；
缓存或不缓存的添加方式分为追加、覆盖添加两种；
追加：即在当前的基础上新增缓存或不缓存的数据；
覆盖添加：即删除当前配置，重新添加缓存或不缓存的数据；
## 5.1.10.2..5. 性能优化-WebP 自适应
WebP自适应仅新增保留原配置选择项；
移动端跳转新增保留原配置选择项；
用户仅能在开启移动端跳转时才能进行配置，每次批量配置会把之前的配置覆盖掉；
## 5.1.10.2..7. 性能优化-浏览器缓存优化
浏览器缓存优化仅新增保留原配置选择项；
## 5.1.10.2..8. 高级配置-HTTPS
HTTPS批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的 HTTPS配置，不做任何修改；
OFF：关闭所选域名的HTTPS配置；
ON：支持证书保留原配置或选择新的证书，且支持对 HTTP 跳转 HTTPS、HTTP2、HSTS、支持的最小 TLS版本进行修改；
## 5.1.10.2..9. 高级配置-设置 HTTP 自定义响应头
设置 HTTP自定义响应头，批量操作时开关项新增保留原配置项； 
在添加自定义响应头时，存在追加、覆盖添加两种添加方式；
## 5.1.10.2..10. 高级配置-500 页面定制
500 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做调整；
## 5.1.10.2..11. 高级配置-502/504 页面定制
502/504 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做 调整；
公益 404 批量操作时仅新增保留原配置项；选择保留原配置时不做调整；
## 5.1.10.2..13. 应用安全-漏洞攻击防护
漏洞攻击防护批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的漏洞攻击防护配置，不做任何修改；
OFF：关闭所选域名的漏洞攻击防护配置；
ON：对域名的漏洞攻击防护模式保留原配置或选择新的模式，且支持对等级选择、AI 引擎进行配置；
## 5.1.10.2..14. 应用安全-Web 蜜网
Web蜜网批量配置支持保留原配置、OFF、红网通用后台诱导、自有定制 Web蜜网；
保留原配置：即针对所选域名的 Web蜜网配置不做任何修改；
OFF：针对所选域名的Web蜜网，统一 OFF；
红网通用后台诱导、自有定制 Web蜜网可参考 Web蜜网配置；
## 5.1.10.2..15. 应用安全-WAF 拦截页面定制.
WAF 拦截页面定制批量配置支持保留原配置、默认 YUNDUN 页面、自定义HTML；
## 5.1.10.2..16. 内容安全-网站快照
网站快照批量配置支持保留原配置、ON、OFF 三项配置；
其中保留原配置为所选域名的网站快照配置不做任何修改；
OFF 为所选域名的网站快照配置全部 OFF；
ON 支持为所选域名修改备份内容、浏览器渲染抓取、每日定时更新、快照时间时间、区域模式进行修改；
## 5.1.10.2..17. 内容安全-内容替换
内容替换批量配置支持保留原配置、OFF、默认、自定义、混合模式；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭内容替换；
默认：所选域名的内容替换配置均修改为默认；
自定义：所选域名的内容替换配置均修改为自定义，支持追加或覆盖添加敏感词；
混合模式：所选域名的内容替换配置均修改为混合模式，支持追加或覆盖添加敏感词；
防盗链批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭防盗链；
ON：所选域名均开启防盗链，且支持对防盗链追加/覆盖添加策略；
区域屏蔽批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭区域屏蔽；
ON：所选域名均开启区域屏蔽，且支持修改屏蔽模式、区域、访问控制时间策略；
防CC批量配置支持保留原配置、OFF、默认、普通、严格、验证码模式；
## 5.1.10.2..21. 业务安全-源站保护
源站保护批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭源站保护；
ON：所选域名均开启源站保护，且支持修改回源请求数；
## 5.1.10.2..22. 精准访问控制
精准访问控制批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭精准访问控制；
ON：所选域名均开启精准访问控制，且支持追加、覆盖添加精准访问控制规则；
追加：即在已有规则的基础上新增精准访问控制策略；
覆盖添加：即删除已有规则后再新增精准访问控制策略；
新增规则操作请参考精准访问控制配置；
## 5.1.10.3. 批量删除
客户输入需要删除的域名，点击提交按钮，会生成一条批量任务，任务详情请前往任务列表中查看；
其中使用 NS接入的域名需要先修改为回源、已添加至 TCP 安全加速套餐的需要先解除与TCP 安全加速套餐的绑定关系方可删除成功。
## 5.1.10.4. 批量导出域名
导出字段包括：域名、所属主域名、接入模式、CNAME记录值、协议类型、监听端口、协议类型、监听端口、取源协议、负载均衡方式、回源类型、源站信息；
批量导出域名默认导出全部域名，并支持选中勾选、证书绑定、分组、域名节点状态、输入域名模糊查询的筛选导出；
## 5.2. 分组管理
登录云盾控制台，选择【云安全加速—Web 安全加速—业务列表】，点击进入【分组管理】
## 5.2.1. 分组管理
用户根据自己业务需要，新增域名分组；
## 5.2.2. 分组批量配置
用户可以按照分组对组内域名进行批量配置，点击【批量配置】后会跳转到
批量配置按分组配置的页面。
## 5.2.3. 分组清理缓存
用户可以按照分组对组内域名进行缓存清理，点击【清理缓存】后针对分组中域名提交清理缓存认证。（因分组只能添加域名，所提交的清理缓存任务均为整站刷新。）
## 5.2.4. 分组管理
用户可对已有分组进行编辑，可以修改组名、备注及增删组内域名；组外域名可通过【手动输入】或【选择框】来进行选中，选中的域名可以通过穿梭按钮添加进组；组内域名选中后可以通过穿梭按钮移出分组。
## 5.2.5. 删除分组
删除分组时，会进行二次确认，且分组中已有域名时，不允许用户删除；
## 5.3. 预热刷新
登录云盾控制台，选择【云安全加速—Web 安全加速—预热刷新】
## 5.3.1. 清理缓存
强制取源拉取更新的文件，并更新 Web 安全加速节点上的指定文件。支持对指定域名整站、指定 URL 及指定目录刷新。
## 5.3.1.1.整站刷新
单账号每分钟仅支持添加 2 次整站刷新任务，单次最多支持提交 200 条，每天最多支持2000 条整站刷新任务。
## 5.3.1.2.指定 URL 刷新
单账号每分钟仅支持添加 2 次指定 URL 刷新任务，单次最多支持提交 200条，每天最多支持 2000 条指定 URL 刷新任务。
## 5.3.1.3.指定目录刷新
单账号每分钟仅支持添加2次指定目录刷新任务，单次最多支持提交200条，每天最多支持2000 条指定目录刷新任务。
## 5.3.2. 缓存预热
提前将需要缓存的资源预热到节点上，提升缓存命中率和请求速度；
## 5.4. 配置模板
登录云盾控制台，选择【云安全加速—Web 安全加速—配置模板】
## 5.4.1. 新增/修改配置模板
点击【新增模板】按钮，进入“新增配置模板”页面；
新增模板后，点击【修改】按钮，进入“修改配置模板”窗口。
## 5.4.2. 绑定至业务
在【Web安全加速-配置模板】处点击“绑定至业务”按钮，进入“业务绑定”页面；
## 5.5. 证书管理
登录云盾控制台，选择【云安全加速—Web 安全加速—证书管理】
## 5.5.1. 申购证书
点击申购按钮，弹出申购证书窗口，输入需要申购证书的域名，点击确认按 钮即可；
➢ 申请证书前请保证域名已接入 WEB 安全加速；
➢ 如您需要为泛域名申购证书，请确保泛域名的主域名已接入 DNS安全加速；
➢ 免费证书只支持 Let‘s Encrypt 的域名型证书，有效期为 3 个月，到期自动续签；
## 5.5.2. 上传证书
点击【上传自有证书】按钮，进入“创建证书”窗口，在弹窗中填写证书名称并上传证书；
证书名称支持 4-50 位的汉字、英文字母、数字、特殊字符；
上传证书支持手动输入证书、上传文件提交证书公钥和私钥；
注意：
➢ 证书可以重复上传，但是证书名称不可重复。
➢ 证书支持手动输入、文件上传 2 种方式。
➢ 如您的证书需要被多个 Web 安全加速-业务列表中子域名使用，请您上传多次不同名称的相同证书，以保证您的使用。
## 5.5.3. 下载证书
在证书列表中选择想要下载的证书，点击下载按钮即可；
## 5.5.4. 证书关联
证书关联业务时，仅针对证书绑定的且已经添加到 Web安全加速-业务列表中的域名；
## 5.5.5. 编辑证书
对证书信息编辑时，新证书绑定域名需包含原证书所绑定的域名；
注意：
➢ 仅支持上传托管的证书进行编辑；
➢ 在修改时， \*.demo.com 包含 www.demo.com
## 5.5.6. 删除证书
客户可根据需要选中需要删除的证书，点击删除即可，但已绑定域名的证书不允许删除；
## 5.6. 任务列表
登录云盾控制台，选择【云安全加速—Web 安全加速—任务列表】
## 5.6.1. 批量任务
展示批量配置任务与模板配置任务及详情；
## 5.6.3. 缓存预热
展示预热刷新任务进度及详情
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.