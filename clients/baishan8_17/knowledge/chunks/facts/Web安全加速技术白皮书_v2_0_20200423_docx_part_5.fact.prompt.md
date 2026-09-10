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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 5]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 红网卫士 — [product] YUNDUN发布的新一代云WAF产品。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 云安全节点 — [concept] 提供云安全服务的节点
  - 集团CDN — [concept] YUNDUN所依附的集团CDN资源能力，覆盖全球。
  - CDN动态加速 — [concept] CDN的一种加速能力，用于动态内容加速。
  - 链路优化技术 — [concept] 用于CDN动态加速的技术，包括TCP防拥塞、动态路由选路和内容压缩等。
  - 内容优化技术 — [concept] 用于CDN动态加速的技术，与链路优化技术共同实现链路优化。
  - TCP防拥塞 — [concept] 链路优化技术中的一种算法，用于防止TCP拥塞。
  - 动态路由选路 — [concept] 链路优化技术中的一种技术，用于动态选择路由。
  - 内容压缩技术 — [concept] 链路优化技术中的一种技术，用于压缩内容。
  - 精细化Cache能力 — [concept] YUNDUN云安全节点提供的静态内容缓存能力，可按照客户需求进行缓存。
  - 秒刷技术 — [concept] CDN自带的技术，用于全网在秒级快速更新内容。
  - 递归DNS — [concept] aliases=LDNS 域名解析中的一种DNS类型，负责向终端返回域名解析结果。
  - 权威DNS — [concept] 域名解析中的一种DNS类型，负责解析域名并返回CNAME记录。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - YUNDUNDNS调度系统 — [product] YUNDUN的DNS调度系统，负责为请求分配最佳边缘节点IP地址。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - 智能调度系统 — [product] YUNDUN的智能调度系统，根据多种信息为站点调取最优边缘节点和中心节点资源。
  - 智能风控调度策略 — [concept] 智能调度系统使用的策略，用于结合攻击数据等信息进行调度。
  - 页面加速 — [concept] YUNDUN提供的一种加速服务，用于页面加速。
  - YUNDUN云安全节点 — [product] YUNDUN提供的云安全节点，用于缓存和加速服务
  - 缓存策略 — [concept] 配置缓存行为的策略，包括缓存类型和缓存时间等
  - 缓存类型 — [concept] 缓存策略中的分类，如后缀名、精准匹配等
  - 忽略URL — [concept] 缓存策略中忽略URL参数的选项
  - 页面优化 — [concept] 优化网页页面以减少传输大小的功能
  - HTTPS安全加速 — [product] 基于HTTPS的安全加速服务
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - 全链路https安全加速方案 — [concept] 覆盖全链路的HTTPS安全加速解决方案
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 多路复用 — [concept] HTTP2的特性，允许多个请求共享一个连接
  - Header压缩 — [concept] HTTP2的特性，压缩请求头以减少传输量
  - 请求优先级 — [concept] HTTP2的特性，可划分请求的优先级
  - 动态回源 — [concept] 动态内容回源加速的机制
  - 动态智能路由系统 — [concept] 动态选择最优回源路径的路由系统
  - 私有传输协议 — [concept] 用于加速的私有传输协议
  - 专属私有链路 — [concept] 专用的私有网络链路
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - NS方式 — [concept] 通过NS记录接入的方式
  - CNAME方式 — [concept] 通过CNAME记录接入的方式
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - A记录 — [concept] 将域名解析到IP地址的DNS记录类型
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - MX记录 — [concept] DNS记录类型，用于邮件交换
  - TXT记录 — [concept] DNS记录类型，用于文本信息
  - CNAME接入 — [concept] 通过CNAME记录将域名解析到服务别名以接入Web安全加速的接入方式
  - YUNDUNDNS — [product] YUNDUN提供的DNS服务器名称
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 泛域名 — [concept] 支持添加的域名类型，可覆盖所有次级域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 子域名 — [concept] 主域名下的二级或更次级域名
  - DNSpod — [product] 一个DNS服务提供商
  - 新网DNS — [product] 新网提供的DNS服务
  - 万网DNS — [product] 万网提供的DNS服务
  - 解析记录 — [concept] DNS中用于域名解析的记录
  - 别名解析 — [concept] 通过别名记录进行域名解析的方式
  - 免费DNS安全加速 — [product] YUNDUN提供的免费DNS安全加速服务
  - 加速域名 — [concept] 用于加速的域名，支持泛域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - 模糊匹配 — [concept] 缓存规则中的模糊匹配类型
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 缓存 — [concept] 缓存数据
  - TLS — [acronym] aliases=TransportLayerSecurity 一种加密协议，用于在网络通信中提供安全性。
  - 接入模式 — [concept] 域名接入的方式
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 调度系统 — [concept] 负责节点调度分配的系统
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - 访客分布 — [concept] 访客的地理或来源分布
  - 调度策略 — [concept] 决定流量调度方式的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - HTTP/HTTPS — [concept] 超文本传输协议及其安全版本
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - .NET — [product] 微软公司的软件开发框架
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - 协议优化 — [concept] 优化网络协议以提升性能
  - 智能路由 — [concept] 根据网络状况自动选择最优路径的技术
  - 域名管理 — [concept] 管理域名的功能
  - 内容优化 — [concept] 对内容进行优化以提升访问体验。
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - WebP图片优化 — [contact] 对WebP格式图片进行优化的功能
  - Web安全加速节点IP — [contact] Web安全加速服务的节点IP地址
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **2.5.1 模块说明**
业务系统在接入一般的云安全服务后，由于所有请求均先跳转到云安全防护节点再根据检测结果回源，所以云安全节点是影响业务连续性和服务质量的关键因素。若云安全节点无法对于请求回源和内容分发做出优化，则业务系统服务质量会受到较大影响，若云安全节点分布不均，或资源不稳定，则会造成业务连续性降低的问题，从而影响原本业务的访问体验。
该问题YUNDUN依靠集团CDN能力的结合得到解决。首先，YUNDUN的资源依附于集团资源能力，集团CDN的资源能力覆盖全球，覆盖全国所有省市运营商，服务质量无明显差异，另外，在东南亚、北美、印度、欧洲，CDN节点也覆盖当地主流运营商，可保证服务质量，全球具备400+边缘节点。
除此之外，YUNDUN的云安全节点还拥有应用于CDN动态加速的链路优化技术和内容优化技术，可依据算法实现TCP防拥塞，并配合动态路由选路以及内容压缩技术共同实现链路优化。因此对于接口或动态内容，平台节点可做到堪比CDN节点的回源优化能力。
另外，对于静态内容，YUNDUN云安全节点也提供精细化Cache能力，可按照客户需求对内容进行缓存，并利用CDN自带的秒刷技术，全网在秒级快速更新内容。
### **工作原理**
假设加速域名为www.demo.com，使用加速服务后，访问流程如下：
• 1. 当终端访客向www.demo.com下的某资源发起请求时，首先向递归DNS（LDNS）发起域名解析请求；
• 2. LDNS检查缓存中是否有www.demo.com的IP地址记录。如果有，则直接返回给终端；如果没有，则向权威DNS查询；
• 3. 当权威DNS解析www.demo.com时，返回域名CNAME 649977d7.demo.com.cname.yunduncdn.com对应IP地址；
• 4. 域名解析请求发送至YUNDUN DNS调度系统，并为请求分配最佳边缘节点IP地址；
• 5. LDNS获取DNS返回的边缘节点IP地址；
• 6. 终端获取边缘节点IP地址；
• 7. 终端向获取的IP地址发起对该资源的访问请求。
如果该边缘节点已缓存该资源，则会将数据直接返回给用户，请求结束。
如果该边缘节点未缓存该资源，则节点向源站发起对该资源的请求。获取资源后，根据控制台自定义配置的缓存策略，将资源缓存至节点。
### **智能调度**
不同区域、不同运营商终端在同边缘节点进行数据交互时，受地理位置、节点质量、运营商等因素影响，导致业务响应缓慢。YUNDUN智能调度系统根据业务系统访客分布、全局边缘节点质量、源站线路、运营商分布、攻击数据等信息结合智能风控调度策略为站点调取最优边缘节点和中心节点资源，解析最优线路，确保房客访问到就近的优质节点，兼顾安全和加速能力。在保证安全的同时，为业务系统提供不受地理位置和网络限制的快速、可靠的访问体验。
### **2.5.2.1 页面加速**
将静态资源缓存至边缘节点，访客可以快速获取请求资源，降低源站压力。YUNDUN云安全节点提供精细化缓存能力，客户可按需配置缓存策略，支持后缀名、精准匹配、模糊匹配、目录、游客等多种缓存类型，支持秒级缓存时间。支持HTTP/HTTPS缓存共用、忽略URL等多种缓存策略，提升缓存效率。
缓存资源的同时，支持JS/CSS/HTML网页资源压缩、WebP图片优化、页面优化等功能，有效减少网络传输资源大小，提高访问速度。
支持HTTPS安全加速，提供证书管理和全链路https安全加速方案。自动启用HTTP2，HTTP2的多路复用、Header压缩、划分请求优先级、服务端推送等特性，优化了请求性能、提高了传输效率和速度，从而优化了访客访问体验。
### **2.5.2.2 动态回源**
内容缓存有效的解决了静态内容问题，但动态内容无法依赖缓存解决，动态内容也受跨地域跨运营商传输等问题困扰。
YUNDUN加速服务，终端先通过智能调度系统访问到最优边缘节点后，边缘节点在接到请求转发回源过程中，会基于动态智能路由系统，选择探测结果中最优的回源路径。边缘服务节点会实时探测不同的回源路径，比较经过各个不同智能路由节点和直接回源的路由对比，考量节点间传输效率和节点回源效率等，综合判定最优路径。通过私有传输协议优化和专属私有链路，保障动态内容加速及关键内容的快速同步。
## **3.1 分发过程**
YUNDUN Web安全加速是完全基于SaaS(软件即服务)模式为用户业务系统提供安全服务，它消除了用户购买、安装、维护基础设施和软件的繁杂过程和费用，也就是“三个零”服务，零部署、零维护、零修改。在“三个零”的情况下，Web安全加速强力保障业务系统的安全。用户所需要做的仅仅是将业务系统域名接入Web安全加速。
## **3.2 接入方式**
Web安全加速提供两种接入方式NS方式和CNAME方式，使用NS方式接入的域名可以额外免费享受DNS安全加速服务。以下是两种接入方式的流程图：
在使用任何方式前，建议做如下操作：
(1) 获取账号
登录[http://www.yundun.com](http://www.yundun.com)，注册账户；
(2) 提交实名信息
在用户中心页面选择用户认证，提交实名信息进行认证；
### **3.2.1 NS方式接入**
(1) 添加域名。登录YUNDUN账号，在DNS安全加速的域名列表中选择“添加域名”或“批量添加域名”。添加业务系统主域名，如添加example.com，域名最长长度为64位，不允许添加超过64位长度的域名。添加时确保有域名管理员权限，否则后续操作无法继续；
(2) 配置域名解析记录。点击添加记录按钮，可以添加解析记录，如添加A记录如下图，添加时需要保证有默认线路，不然部分线路用户解析不了。添加后，点击保存按钮即可保存该记录。主机记录支持泛解析。记录类型YUNDUN支持A记录、CNAME记录、MX记录、TXT记录，NS记录、AAAA记录以及SRV记录。A记录记录值填写服务器IP地址，CNAME记录记录值填写别名。MX记录记录值填写域名或IP。TXT记录记录值可以为任意字符长度为255。NS记录记录值为NS地址。AAAA记录记录值为IPV6，记录了哪台计算机提供了哪个服务。格式为：服务的名字、点、协议的类型，例如：\_xmpp-server.\_tcp。DNS安全加速智能解析线路支持分大区/运营商/SEO/分省份/分大洲/分国家，并且提供自定义线路功能。如果有需要，可以自定义解析线路。TTL值需要为1-604800之间的整数。添加完记录值点击保存按钮即可保存相应的解析线路。提供搜索功能，可以对知道的子域名进行搜索。也可以对添加够的域名进行暂停、删除、启用、备注等操作。并且可以进行分类显示。
(3) 修改NS服务器。添加域名后请到您的域名解析服务商那里，将域名修改为YUNDUN提供的NS地址。
(4) 等待DNS解析生效。全国同步最迟48小时，全球最迟同步时间为72小时。
(5) 域名进入审核状态，等待审核；
(6) 审核通过后，在Web安全加速页面业务列表中添加主域名下的特定域名，选择NS方式接入。
(7) 修改DNS。修改DNS解析服务器地址时，需要到域名所在的DNS解析服务商处进行修改，以下列举了常用运营商解析步骤。
• - 美晨互联：
第一步，登陆http://www.cndns.com/到域名管理，点击域名。
第二步，点击修改DNS
第三步，修改DNS服务器为YUNDUNDNS：ns1.hwws.cn，ns2.hwws.cn，美橙互联默认有六个ns地址输入框，只需要将红网卫士的ns地址填写在前两个输入框即可。
• - 新网DNS：
第一步，登陆http://dcp.xinnet.com，打开域名管理。
第二步，点击修改域名DNS为YUNDUNDNS：ns1.hwws.cn，ns2.hwws.cn，默认是新网的DNS服务器。
• - 万网DNS：
第一步，登陆到万网账号，进入域名列表。
第二步，选择域名，点击修改DNS
第三步，修改DNS为YUNDUNDNS,例如：ns1.hwws.cn，ns2.hwws.cn，然后点击确定按钮。
(8) 经审核通过并等待解析记录生效后，可测试接入状况。
测试方法：本地ping 您的域名，返回Web安全加速节点IP即表明已接入YUNDUN ，或用一些测试工具测试也可以。
### **3.2.2 CNAME接入**
(1) 添加域名。登录YUNDUN账号后，在Web安全加速的业务列表中选择“添加域名”。支持添加主域名、子域名和泛域名，不允许添加超过64位长度的域名。
(2) 设置回源。在控制台的回源配置中对源站进行设置，其中注意项目为：
• - http 协议默认开 80、8080 端口，https 协议默认开 443、8443 端口，不可更改使用
• - 除 80、8080 和 443、8443 端口指定协议外，其他允许使用的非标端口具有优先占用原则
• - 回源到 IP 请填写服务器 IP 地址，回源到域名请填写对应域名（支持一条域名并且不能是源站域名本身）
• - 使用HTTPS协议请上传 SSL&TLS 并开启 HTTPS，否则将影响站点正常访问
• - 不支持端口：21, 22, 23, 25, 68, 135, 139, 445, 593, 873, 1068, 1111, 1434, 1871, 2121, 3208, 4331, 4334, 4444, 4510, 4557, 5152, 5153, 5154, 5554, 5800, 5900, 9995, 9996, 45050, 45060, 65432, 65050, 64150, 64151, 61081, 10050, 32767
(3) 等待审核。配置成功后，等待审核，在域名列表页面中可以查看到当前域名所使用的接入方式；
(4) 审核通过后点击复制别名按钮，复制后转到该域名的DNS下修改解析记录，解析生效后，复制业务列表域名接入模式中CNAME旁边小图标；
(5) 修改DNS解析记录。
• - DNSpod的DNS：
第一步，登陆自己域名的DNS账号，点击域名。
第二步.添加解析记录
例如：您要将www.test.com、test.com解析到红网卫士，只需删除www和@（@代表顶级域名test.com）的A记录，然后添加www和@的cname解析记录。（记录值为对应的红网卫士服务别名。）
• - 新网DNS：
第一步，登陆http://dcp.xinnet.com，点击mydns ,点击添加别名解析记录。
例如：www.test.com 添加别名为www，别名主机为对应的红网卫士服务别名。
其他主机记录同上。
备注：新网DNS不支持@做别名解析。
• - 万网DNS：
第一步，登陆我的万网账号，点击域名列表。
第二步，选择域名，点击域名解析。
第三步，新增相应的cname解析记录，记录值处输入YUNDUN服务别名（进行此操作前，需要删除要解析的主机记录的A记录）。
注1：如果您的域名提供商不在上述例子内，也可参考以上操作步骤。
注2：如果您的域名使用的DNS不支持@做别名解析，也可以只接入除@之外的其他主机记录。但这样操作的话，您域名的@记录并不在Web安全加速服务的保护范围内，黑客有可能由此绕过防护直接攻击您的源。我们建议您修改DNS，选择支持@做别名解析的DNS服务商，例如DNSpod，也可使用YUNDUN的免费DNS安全加速。
(6) 审核通过并等待解析生效后，可自行测试是否接入。
测试方法：使用ping命令，ping您的域名，返回Web安全加速节点IP即表明已接入Web安全加速服务。或用测试工具测试也可以。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.