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

Document: 白山云零信任Access2.0.pdf [part 2]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - A记录 — [concept] 将域名解析到IP地址的DNS记录类型
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 活跃数据分布总览 — [concept] 展示登录次数、活跃用户和活跃应用等数据分布的总览视图
  - 登录日志 — [concept] 记录用户登录时间、用户名、IP等信息的日志
  - 操作日志 — [concept] 记录用户操作行为的日志
  - 访问日志 — [concept] 记录用户访问应用和资源情况的日志
  - 云AD — [concept] 云上的活动目录服务，用于身份认证和权限管理
  - 撤销令牌 — [concept] 安全机制中用于撤销访问令牌的操作
  - 身份认证方式 — [concept] 用于验证用户身份的方法
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 统一门户 — [concept] 作为访问入口的统一界面，集成身份认证
  - 自托管应用 — [concept] 企业自行托管的应用类型
  - 协议应用 — [concept] 支持远程连接服务器的协议类型集合
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 混合云 — [concept] 结合公有云和私有云的环境
  - 私有数据中心 — [concept] 企业自有的数据中心
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - SDK服务 — [concept] 软件开发工具包服务，用于集成安全功能
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - 城域网 — [concept] 覆盖城市范围的网络，边缘节点下沉于此
  - 混合办公 — [concept] 结合远程和现场办公的工作模式
  - 免客户端模式 — [concept] 无需安装客户端即可接入零信任网络的模式
  - 客户端模式 — [concept] 通过安装轻量级客户端接入零信任网络的模式
  - YUNDUN边缘节点 — [product] aliases=白山云边缘节点 白山云提供的边缘节点，用于应用接入和流量转发
  - VNC — [acronym] 虚拟网络计算协议，用于远程桌面控制
  - RDP — [acronym] 远程桌面协议，用于远程桌面连接
  - OIDC — [acronym] 开放ID连接协议，用于身份认证
  - SAML — [acronym] 安全断言标记语言，用于身份认证
  - CAS — [acronym] 中央认证服务，用于单点登录
  - SaaS应用模板 — [concept] 预置的SaaS应用接入模板
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 轻量级客户端 — [product] 轻量级的客户端软件，用于接入网络。
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 数据可视化
提供全面的可视化，提供以用户和应用为中心的可视化报表和全面日志记录
表格：活跃数据分布总览 登录日志 -○- 登录次数 -○- 活跃用户 -- 活跃应用 操作日志 访问日志 登录日志 2 日 开始日期 结束日期 非客户端 V 应用名称 日志关键词 登录时间 用户名 用户信息 访问来源 登录IP 应用名称 应用资源 身份认证方式 结果 操作 1.5 2022-09-0819:52:59 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 应用门户 云AD 允许 撤销令牌 2022-09-0819:52:59 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 dummy_application 0426test.Ivluoyun.com/dummy_application_test 云AD 允许 撤销令牌 1 2022-09-08 19:52:48 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 dummy_application 0426test.Ivluoyun.com/dummy_application_test 云AD 允许 撤销令牌 0.5 2022-09-08 19:52:06 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 dummy_application 云AD 允许 撤销令牌 2022-09-08 19:52:06 gfds 非客户端 zhaoyajing@yundun.com 36.112.105.152 应用门户 云AD 允许 撤销令牌 2022-09-08 19:51:58 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 dummy_application 0426test.Ivluoyun.com/dummy_application_test 云AD 允许 撤销令牌 0 2022-09-08 19:51:25 gfds zhaoyajing@yundun.com 非客户端 36.112.105.152 dummy_application 0426test.Ivluoyun.com/dummy_application_test 云AD 允许 撤销令牌 10月25日0:00 10月25日 4:15 10月25日 8:30 10月25日12 2022-09-08 19:51:25 gfds 非客户端 zhaoyajing@yundun.com 36.112.105.152 应用门户 云AD 允许 撤销令牌
表格1：
列包括：活跃数据分布总览、登录日志。
活跃数据分布总览为-○- 登录次数 -○- 活跃用户 -- 活跃应用；登录日志为操作日志 访问日志 登录日志。
活跃数据分布总览为2；登录日志为日 开始日期 结束日期 非客户端 V 应用名称 日志关键词。
登录日志为登录时间 用户名；第4列为用户信息；第5列为访问来源；第6列为登录IP；第7列为应用名称 应用资源；第9列为身份认证方式；第10列为结果；第11列为操作。
活跃数据分布总览为1.5；第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为1；第3列为2022-09-08 19:52:48；第4列为gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0.5；第3列为2022-09-08 19:52:06 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:52:06；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:51:58；第4列为gfds；第5列为zhaoyajing@yundun.com；第6列为非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0；第3列为2022-09-08 19:51:25 gfds；第5列为zhaoyajing@yundun.com 非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为10月25日0:00 10月25日 4:15 10月25日 8:30；登录日志为10月25日12；第3列为2022-09-08 19:51:25；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
## Access助力便捷混合办公随时随地开展混合办公
以浏览器模式访问服务。Web应用、SaaS应用、RDP、SSH、VNC等
按照原来的服务访问模式。只需提前连接客户端，形成私有通道链路。
## SASE的基石，统一管控：安全+加速
覆盖全球的节点是边缘云的基石，已下沉到城域网，解决全球访问“最后一公里”的问题
1000+全球边缘节点
## 50+Tbps
网络容量
250+
城市
100+
海外运营商
5000亿+ 次 每日处理全球请求数
5000万+ 次 每日阻断CC攻击
## 统一门户精细化集中管控
千人千面：从混乱的个人管理应用，升级为在云端统一门户授权管理。管理方式的升级，从个人管理，转换成由企业统一集中管控。
## 传统方式访问信息系统
• 云上、云下不同服务，需要员工自身手动维护；
• 不同浏览器、不同电脑，存在很大差异；
## 基于Access的统一门户访问
• 企业统一管理，不同用户，不同授权，展示授权界面
• 图形化，自定义，便于应用访问
• 信息存储于云端，无需用户手动保存
## Access助力便捷混合办公
▲Pad办公
## 统一应用管理
• 自托管应用、协议应用、SaaS应用，统一界面，随时增删应用、添加/删除授权
## 统一通路管理
• 多数据连接器，统一管理多数据中心（多云、混合云、多私有数据中心）
## 统一权限管理
• 分组等，按用户权限，授权应用，未授权不可访问
## 统一平台加固安全
• WAF、抗DDoS、SDK服务
## 统一审计管理
• 操作日志、访问日志、登录日志。联动SIEM处理
## 自建应用
免客户端模式接入
各业务系统域名DNS解析A记录/CNAME记录指向到 YUNDUN边缘节点的IP/域名，完成应用接入
客户端模式接入
借助轻量级客户端，将终端访问流量就近转发至白山边缘节点，并执行统一的安全控制策略
支持两种不同模式应用接入
## 协议应用
VNC
RDP
可使用YUNDUN提供的协议应用服务远程连接到服务器，支持的协议类型包括：SSH、VNC、RDP；
支持OIDC、SAML、CAS等协议类型的SaaS应用同时内置上百种 SaaS应用模板适配
## 基于边缘节点的一体化“网络+安全”能力
网络服务+应用服务+零信任服务；全球边缘节点，接管客户的业务系统；
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.