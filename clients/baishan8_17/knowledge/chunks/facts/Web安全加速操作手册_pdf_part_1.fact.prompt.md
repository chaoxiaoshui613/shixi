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

Document: Web安全加速操作手册.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - 黑客渗透 — [concept] 黑客对系统的渗透攻击。
  - AI+语义+智能规则多引擎 — [concept] aliases=AI+语义+规则多引擎 结合AI、语义分析和智能规则的多引擎驱动机制
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - Bot风险管理 — [concept] 针对爬虫Bot的安全风险管理功能
  - 智能人机识别 — [concept] 智能区分人类用户和机器人的技术
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - cname值 — [concept] 用于解析高防IP的CNAME记录值，客户需在代码中调整
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - A记录 — [concept] 将域名解析到IP地址的DNS记录类型
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - YUNDUNDNS — [product] YUNDUN提供的DNS服务器名称
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 泛域名 — [concept] 支持添加的域名类型，可覆盖所有次级域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 子域名 — [concept] 主域名下的二级或更次级域名
  - DNSpod — [product] 一个DNS服务提供商
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 替身的攻防思想 — [concept] 一种安全防护理念，通过替身方式抵御攻击
  - 大数据 — [concept] 用于安全分析的技术
  - AI技术 — [concept] 人工智能技术，用于安全防护
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 添加网站 — [concept] 将网站接入Web安全加速的操作
  - 加速域名 — [concept] 用于加速的域名，支持泛域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 技术支持 — [concept] 提供技术帮助的团队
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - 付费版套餐 — [product] Web安全加速的付费服务套餐
  - 源站配置 — [concept] 配置源站信息的页面
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - TCP安全加速-高防IP — [product] 支持特殊端口需求的付费服务
  - 取源协议 — [concept] 从源站获取内容时使用的协议
  - 负载均衡方式 — [concept] 多源站取源时的负载均衡策略
  - COOKIE粘住 — [concept] COOKIE粘住，一种会话保持策略，基于Cookie将请求定向到同一服务器。
  - 回源设置 — [concept] 配置网站回源类型的设置
  - 源站类型 — [concept] 源站的类型，支持IP或域名
  - 源站线路类型 — [concept] 源站线路的主备类型
  - 主备线路 — [concept] 源站线路分为主线路和备线路
  - 域名审核 — [concept] 对添加的域名进行人工审核的过程
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - CNAME模式 — [concept] 通过CNAME记录实现网站加速的接入方式
  - CNAME域名 — [concept] 分配给用户的CNAME别名域名
  - NS模式 — [concept] 通过托管到YUNDUN DNS安全加速实现网站加速的接入方式
  - 显隐性转发 — [concept] 一种将请求自动重定向到指定 URL 的功能
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源HOST — [concept] 自定义回源时访问的 WEB 服务器域名
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 域名节点调度 — [concept] 批量修改域名节点状态的功能
  - 缓存 — [concept] 缓存数据
  - 接入模式 — [concept] 域名接入的方式
  - 源站信息 — [concept] 源站的相关信息
  - 分组管理 — [concept] 对域名分组进行管理的功能
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 分组批量配置 — [concept] 按分组进行批量配置的功能
  - 分组清理缓存 — [concept] 按分组清理缓存的功能
  - 清理缓存 — [concept] 清除缓存的操作
  - 删除分组 — [concept] 删除分组的功能
  - 预热刷新 — [concept] 预热和刷新缓存的功能
  - 缓存预热 — [concept] 一种预先将内容缓存到节点以提升访问速度的功能
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 带宽峰值 — [concept] 带宽使用的最高值指标
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 高防 — [jargon] 高防IP或高防服务
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 协议优化 — [concept] 优化网络协议以提升性能
  - 内容优化 — [concept] 对内容进行优化以提升访问体验。
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - Web/API — [contact] 在线业务类型，指Web应用和API接口
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - YUNDUNWeb安全防护解决方案 — [contact] 针对Web/API在线业务的一站式安全解决方案
  - Web安全加速体验版套餐 — [contact] Web安全加速的体验版套餐，域名添加无限制但功能模块有限
  - Web安全加速网络 — [contact] Web安全加速的网络类型
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# Web 安全加速操作手册
上海云盾信息技术有限公司
2020 年 12 月 16 日
1 / 60
## 目录
产品说明.. . 5 
二、 产品定位 .. . 5 
三、 产品特色 . 5 
四、 快速接入 . 6 
4.1. 添加网站 . . 6 
4.1.1. 添加网站 . . 6 
4.1.2. 加速域名说明 
4.2. 设置源站配置. 
4.2.1. 配置源站信息 
4.2.2. 源站配置说明 . 8 
4.3. 开启加速开关 .. 9 
4.3.1. 域名审核 . .. 9 
4.3.2. 接入方式 . .. 9 
4.4. 开启加速开关. .. 11 
五、 功能详解 .. 11 
5.1. 业务列表 .. 11 
5.1.1. 显隐性转发. ... 11 
5.1.2. 回源配置 ... 12 
5.1.3. 性能优化 . ... 14 
5.1.4. 高级缓存 . ... 17 
5.1.5. 应用安全 . ... 20 
5.1.6. 内容安全 .22 
5.1.7. 业务安全 . ... 25 
5.1.8. 精准访问控制 .. 27 
5.1.9. 网络安全 . ... 32 
5.1.10. 批量操作 . .. 33 
5.2. 分组管理 . .. 48 
5.2.1. 分组管理 . ... 48 
5.2.2. 分组批量配置 . ... 48 
5.2.3. 分组清理缓存 . ... 49 
5.2.4. 分组管理 . ... 49 
5.2.5. 删除分组 . ... 50 
5.3. 预热刷新 .. ... 50 
5.3.1. 清理缓存 . ... 51 
5.3.2. 缓存预热 . ... 52 
5.4. 配置模板 .. ...... 52 
5.4.1. 新增/修改配置模板. ... 52 
5.4.2. 绑定至业务. ... 53 
5.5. 证书管理 . ... 54 
5.5.1. 申购证书 . ... 54 
5.5.2. 上传证书 . .. 54 
5.5.3. 下载证书 . ... 55 
5.5.4. 证书关联 .. .. 55 
5.5.5. 编辑证书 ... 56 
5.5.6. 删除证书 . ... 56 
5.6. 任务列表 . ... 57 
5.6.1. 批量任务 . ... 57 
5.6.2. 清理缓存 . ... 58 
5.6.3. 缓存预热 ... 58 
5.7. 统计报表 . ... 58 
5.8. 操作记录 . ... 60
## 一、 产品说明
表格：文档目的 说明“Web安全加速”的操作流程。 文档概要 本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等 文档读者 销售、售后、客户 名词解释 无
表格1：
列包括：文档目的、说明“Web安全加速”的操作流程。。
文档目的为文档概要；说明“Web安全加速”的操作流程。为本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等。
文档目的为文档读者；说明“Web安全加速”的操作流程。为销售、售后、客户。
文档目的为名词解释；说明“Web安全加速”的操作流程。为无。
## 二、 产品定位
YUNDUN Web 安全防护解决方案是针对 Web/API 等在线业务提供的一站式安全解决方案。以替身的攻防思想，基于大数据、AI技术和健壮的全球网络资源，一站式解决在线业务的应用漏洞、黑客渗透、爬虫 Bot、DDoS 等安全威胁，满足合规要求，并可保持或提高服务质量，全面提高用户体验。目前方案支持IPv4/IPv6 双栈自适应。
## 三、 产品特色
➢ 性能优化：前端优化、链路优化；
➢ 移动优化：协议优化，内容优化，高效链路；
➢ 统计报告：精细化的服务统计报表，提供原始日志下载；
➢ 免费 5Mbps/月的带宽峰值，不限流量，节点根据网站信誉度分配；
➢ AI+语义+智能规则多引擎驱动，支持定向威胁诱捕；
➢ 网站快照，内容防篡改，多次大型网络安保无一被黑；
➢ Bot风险管理、智能人机识别、精细化访问控制；
## 四、 快速接入
将网站快速接入 Web 安全加速，具体步骤如下：
## 4.1.1. 添加网站
登录上海云盾控制台，选择【云安全加速--Web 安全加速—业务列表】，点击【添加网站】按钮，在弹出的窗口中输入域名，点击添加按钮；
## 4.1.2. 加速域名说明
➢ 支持泛域名添加，添加后将实现对其所有次级域名加速的效果；
➢ 加速域名不支持重复添加，若遇到“域名已经存在”的问题，请联系技术支持处理；
➢ Web 安全加速体验版套餐支持添加域名无限制，但功能配置模块有限；
➢ Web安全加速付费版套餐默认仅能添加 10个域名（1 个主域名、9 个子域名），但支持更多功能配置；
## 4.2.1. 配置源站信息
点击【控制台】进入网站源站配置页面，在【回源配置】点击【新增】，填写源站配置。
## ➢ 协议类型说明
表格：协议类型 说明 HTTP 以HTTP方式进行网站加速 HTTPS 以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书
➢ 监听端口说明：
监听端口为 Web 安全加速节点上开启的端口，默认支持 80、443，若有其他特殊端口需求，可通过购买 Web 安全加速商业版及以上套餐或 TCP安全加速-高防IP支持；
➢ 取源协议说明：
客户端请求网站资源时，当 Web安全加速节点上未缓存该资源，会使用指定的协议与源建立连接获取资源。
表格：取源协议 说明 HTTP Web 安全加速节点取源获取资源时使用HTTP协议 HTTPS Web 安全加速节点取源获取资源时使用 HTTPS 协议 协议跟随 Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。
表格1：
列包括：协议类型、说明。
协议类型为HTTP；说明为以HTTP方式进行网站加速。
协议类型为HTTPS；说明为以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书。
表格2：
列包括：取源协议、说明。
取源协议为HTTP；说明为Web 安全加速节点取源获取资源时使用HTTP协议。
取源协议为HTTPS；说明为Web 安全加速节点取源获取资源时使用 HTTPS 协议。
取源协议为协议跟随；说明为Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。。
## ➢ 负载均衡方式说明：
添加多源站地址时，支持以下三种方式取源。
表格：负载均衡方式 说明 轮询 选择该模式时，将根据源站设置的优先级进行取源，设 置的权重和访问该源站的比例成正比。 IP哈希 客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。 COOKIE 粘住 类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。
表格1：
列包括：负载均衡方式、说明。
负载均衡方式为轮询；说明为选择该模式时，将根据源站设置的优先级进行取源，设。
说明为置的权重和访问该源站的比例成正比。。
负载均衡方式为IP哈希；说明为客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。。
负载均衡方式为COOKIE 粘住；说明为类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。。
## ➢ 回源设置：
网站回源支持 IP和域名类型。
表格：源站类型 说明 IP 支持多个外网IP 域名 支持单个源站域名
源站线路类型分主备线路，节点取源根据负载均衡方式取主线路源，当取主线路源站均失败时，才会取备用线路源；
⚫ 节点取源时将智能检测链路速度，配合负载均衡方式保障最优取源链路。
表格1：
列包括：源站类型、说明。
源站类型为IP；说明为支持多个外网IP。
源站类型为域名；说明为支持单个源站域名。
## 4.3.1. 域名审核
添加完域名和回源设置后，需待网站人工审核通过，最长时间需要 1 天。
## 4.3.2. 接入方式
➢ CNAME 模式
该模式下，网站审核通过后，您将被分配一个 CNAME 域名，通过在您
的DNS服务商添加该CNAME记录，则可实现网站加速。具体步骤如下：
a) 域名审核通过后，在网站列表开启功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）；
b) 点击复制分配给您的 CNAME 别名，至您的域名 DNS 服务商处，如万网、阿里云解析、DNSPod、新网），添加该 CNAME 记录。
## ➢ NS 模式
该模式的使用前提是，须将网站托管到 YUNDUN DNS 安全加速，且已添加 A 记录或 CNAME 记录。开启功能开关（域名节点调度处，回源状态设置为 Web 安全加速网络），则控制域名解析到 Web 安全加速节点；关闭功能开关（域名节点调度处，状态设置回源），域名解析恢复到您在YUNDUN -云安全加速-DNS安全加速处添加的设置。
a) 将域名托管到 YUNDUN DNS 安全加速，并添加相应主机头的 A 记录或 CNAME 记录，详见 DNS 安全加速操作文档；
b) 网站审核通过后，选择 NS模式，并开启网站功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）。
## 4.4. 开启加速开关
验证 Web 安全加速服务是否生效：在添加完 CNAME 记录或开启 NS 模式后，一般会在 3-5 分钟生效。您可以本地 ping 所添加的加速域名，ping 出的结果为对应的CNAME 值或解析到Web安全加速节点，即表示 Web 安全加速功能生效。
## 5.1. 业务列表
在Web安全加速网站控制台，支持对添加的加速域名，进行【显隐性转发】【回源配置】、【性能优化】、【高级配置】、【应用安全】、【内容安全】、【业务安全】、【精准访问控制】、【网络安全】设置。
## 5.1.1. 显隐性转发
【Web 安全加速-业务列表】点击更多按钮，弹出显隐性转发按钮，点击显隐性转发按钮后，弹出显隐性转发配置窗口；
将请求自动重定向到指定 URL；
开启该功能后，控制台内相关功能配置将不再生效
表格：网站 接入状态/服务状态 接入模式 域名节点调究 操作 ① 审核中 0 CNAME O NS 回源√ 控制台 更多 © 未接入 O CNAME O NS WEB安全加速网络 控制台更多 0 未启用 CNAME NS 0 O 回源 显隐性转发
表格1：
列包括：网站、接入状态/服务状态、接入模式、域名节点调究、操作。
接入状态/服务状态为① 审核中；接入模式为0 CNAME O NS；域名节点调究为回源√；操作为控制台 更多。
接入状态/服务状态为© 未接入；接入模式为O CNAME O NS；域名节点调究为WEB安全加速网络；操作为控制台更多。
接入状态/服务状态为0 未启用；接入模式为CNAME NS 0 O；域名节点调究为回源；操作为显隐性转发。
## 5.1.2. 回源配置
【Web安全加速-业务列表】点击【控制台】按钮，进入【回源配置】；
## 5.1.2.1.源站设置
支持指定回源地址和监听端口，支持回源到 IP 及域名。具体信息请参考快速接入-源站设置；
## 5.1.2.2.回源 HOST
自定义 Web安全加速节点取源站数据时所需访问的 WEB 服务器域名；
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.