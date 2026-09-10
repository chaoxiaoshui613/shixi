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

Document: 白山云渗透测试服务方案.pptx [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 世界互联网大会 — [concept] 国际性互联网大会，YUNDUN参与其网络安保。
  - G20峰会 — [concept] 二十国集团峰会，YUNDUN参与其网络安保。
  - 世界健康大会 — [concept] 全球健康大会，YUNDUN参与其网络安保。
  - 金砖五国会议 — [concept] 金砖国家会议，YUNDUN参与其网络安保。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 高防 — [jargon] 高防IP或高防服务
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Linux — [product] 一种开源的操作系统内核及发行版
  - AIX — [product] IBM公司开发的Unix操作系统
  - Solaris — [product] Sun Microsystems开发的Unix操作系统
  - FreeBSD — [product] 一种类Unix的开源操作系统
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - MySQL — [product] 一种开源的关系型数据库管理系统
  - MSSQL — [product] 微软的SQL Server数据库
  - Sybase — [product] 一种关系型数据库管理系统
  - DB2 — [product] IBM公司开发的关系型数据库管理系统
  - Informix — [product] IBM公司开发的关系型数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - IIS — [product] 微软公司的Web服务器软件
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
  - FTP — [acronym] aliases=文件传输协议 文件传输协议
  - ASP — [acronym] 微软公司开发的动态网页技术
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - JSP — [acronym] Java服务器页面技术
  - .NET — [product] 微软公司的软件开发框架
  - Perl — [product] 一种编程语言，常用于编写渗透测试脚本
  - Python — [product] 一种广泛使用的编程语言
  - Shell — [concept] 操作系统的命令行解释器
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 反序列化漏洞 — [concept] 程序在处理反序列化数据时存在的安全漏洞
  - 注入类 — [concept] 注入攻击类漏洞的统称
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 用户密码重置漏洞 — [concept] 用户密码重置流程中的安全漏洞
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - 链接注入 — [concept] 一种通过向链接中注入恶意参数或代码的攻击方式
  - 重放漏洞 — [concept] 认证或交易数据被重放攻击的漏洞
  - 存储型XSS — [concept] 一种将恶意脚本持久化存储在服务器端，当用户访问时执行的跨站脚本攻击
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - jQuery版本漏洞 — [concept] jQuery库的特定版本存在已知安全漏洞
  - 反射型XSS — [concept] 一种将恶意脚本通过URL参数反射回用户浏览器的跨站脚本攻击
  - 跨站类 — [concept] 跨站脚本攻击类漏洞的统称
  - DOM型XSS — [concept] 一种通过修改页面DOM结构触发恶意脚本执行的跨站脚本攻击
  - Robots文件配置 — [concept] 网站robots.txt文件的配置，可能泄露敏感路径
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 敏感信息未模糊化 — [concept] 指敏感信息在输出时未进行脱敏处理的安全问题
  - 后台管理界面外网暴露 — [concept] 后台管理界面可直接从外网访问，增加被攻击风险
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - js文件敏感信息泄露 — [concept] 指JavaScript文件中包含敏感信息的安全问题
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 短信验证码重复利用 — [concept] 指同一短信验证码可被多次使用的安全漏洞
  - 短信验证码未绑定 — [concept] 指短信验证码未与特定用户或会话绑定的安全漏洞
  - 密码不应返回前端 — [concept] 密码等敏感数据不应返回给前端，否则存在泄露风险
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
  - 短信内容可控 — [concept] 指短信内容可被攻击者控制的安全漏洞
  - 中间件信息泄露 — [concept] 指中间件版本等敏感信息被暴露的安全问题
  - TOMCAT示例文件未删除 — [concept] Tomcat服务器自带的示例文件未删除，可能泄露信息
  - 前端可读的验证码机制 — [concept] 验证码机制在前端可被读取，存在安全风险
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - 验证码长度可控 — [concept] 验证码长度可被控制，降低安全性
  - .svn信息泄露 — [concept] 指.svn目录中的版本控制信息被泄露的安全问题
  - 安全功能设计不健全 — [concept] 安全功能设计存在缺陷，不够完善
  - 无图形验证码功能 — [concept] 系统缺少图形验证码功能，存在安全风险
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 验证码机制过于简单 — [concept] 验证码机制设计简单，容易被破解
  - 前端可控的验证码生成机制 — [concept] 验证码生成机制在前端可控，存在安全风险
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 任意文件删除 — [concept] 指允许攻击者删除任意文件的安全漏洞
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 用户凭证暴力破解 — [concept] 通过暴力尝试破解用户凭证的攻击方式
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 单因素认证 — [concept] 仅依赖一种认证因素（如密码）的身份验证方式
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 不安全的数据传输 — [concept] 指数据传输过程中未采取安全措施的安全问题
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - xml注入 — [concept] 一种通过向XML解析器注入恶意内容以操纵XML文档的攻击方式
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 大数据安全 — [concept] 保护大数据环境中的数据安全
  - 智慧城市安全 — [concept] 针对智慧城市基础设施的安全防护
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 安装文件未删除 — [concept] 指安装文件未删除的安全问题
  - 文件遍历 — [concept] 一种通过遍历文件系统路径访问未授权文件的攻击方式
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 网络攻击 — [concept] 针对网络系统的恶意攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## **渗透测试服务解决方案**
白山云科技股份有限公司
目录
Contents
**01**
公司介绍
**02**
网络安全挑战和思考
**03**
渗透测试能力及服务方案
**04**
渗透测试实施过程
**05**
服务优势
**06**
案例分析
• - 01
• - 公司简介
• - 白山云科技
## **关于白山云盾（YUNDUN）**
白山云科技股份有限公司
贵州白山云科技股份有限公司是国内领先的专注于数据服务的云计算服务提供商。YUNDUN安全事业部专注于云安全服务、渗透测试等安全服务。
• - 白山云科技安全板块全资子公司YUNDUN创立于2011年，是新兴的智慧云安全服务商，致力于网络空间安全的观测、保护、治理。专注于Anti-DDoS、应用安全、大数据安全和智慧城市安全等领域，曾先后为93阅兵、三届世界互联网大会、G20峰会、世界健康大会、金砖五国会议、国际进口博览会等重大活动提供全方位网络安全保障。
• - 02
• - 网络安全挑战和思考
• - 白山云科技
## **网络安全挑战和思考**
安全事件频发，安全威胁升级
合规监管加强，监管压力变大
2022年2月，某公司2.1亿条简历数据被窃取
**01**
2022年2月，我国研究人员曝光美国国安局顶级后门
**02**
2022年4月，北京健康宝遭受境外网络攻击
**03**
2022年6月，学习通数据库疑泄露，1.7 亿数据被非法售卖
**04**
2022年7月，上海某机构数据库泄漏10亿公民数据
从法律层面明确网络运营者的相关职责，若发生安全事件不仅需要承担经济损失，更会面临法律风险。
**05**
靠以往堆砌安全防护产品被动地防御，难以抵御新的威胁，难以适应更严格的监管要求。需要主动的进行安全风险检测，提早进行威胁处置，防患于未然。
• - 03
• - 渗透测试能力及服务方案
• - 白山云科技
## **渗透测试能力介绍**
渗透测试服务：通过模拟黑客入侵方式，以人工测试为主，以工具为辅，在保证整个渗透测试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提供修复建议，提升安全能力。
ASP、PHP、JSP、.NET、Perl、Python、Shell 等语言编写的WEB 程序。
Android
IOS
HTML 5
Windows、发行版 Linux、AIX、Solaris、FreeBSD 等主流系统。
主流数据库：Oracle、MySQL、MS SQL、Sybase、DB2、Informix WEB服务：Apache、IIS、Tomcat、Weblogic 等主流WEB 服务
应用服务器：FTP、DNS 等主流应用服务器
## **WEB类-渗透测试检查项**
**10+** 安全分类、**100+** 攻击方法开展渗透，按照不同的业务，针对性灵活调整重点渗透项
表格：注入类 
SQL注入 
高 
xml注入 
高 
命令注入 
高 
Xpath注入 
高 
链接注入 
高 
远程代码执行 
高 
跨站类 
存储型XSS 
高 
反射型XSS 
中 
DOM型XSS 
中 
CSRF跨站 
中 
SSRF服务器端请求伪造 
中 
敏感信息泄露 
敏感信息泄露 
高 
敏感信息未模糊化 
高 
后台管理界面外网暴露 
中 
js文件敏感信息泄露 
中 
密码不应返回前端 
中 
内部IP地址泄露 
中 
WEB.XML配置文件泄露 
高 
中间件信息泄露 
中 
TOMCAT示例文件未删除 
中 
安装文件未删除 
高 
备份文件泄露 
高 
.svn信息泄露 
中 
文件遍历 
中 
目录遍历 
中 
服务器路径泄露 
中 
任意文件上传/下载漏洞 
任意文件上传 
高 
任意文件下载/读取 
高 
任意文件删除 
高 
不安全的数据传输 
启用不安全的HTTP方法 
中 
敏感信息明文传输 
高 
敏感数据GET传输 
中 
会话令牌不应写入URL 
中 
登录信息不应写入URL 
中 
脆弱的加密方式 
中
表格：逻辑权限 
垂直越权访问 
高 
水平越权访问 
高 
未授权访问 
高 
用户密码重置漏洞 
高 
支付漏洞 
高 
重放漏洞（认证、交易数据） 
高 
防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改） 
高 
内网接口无校验访问 
中 
互联网接口无校验访问 
中 
未验证的URL跳转 
中 
安全功能设计不健全 
短信轰炸 
高 
短信验证码重复利用 
高 
短信验证码未绑定 
高 
验证码返回到前端（短信、图形验证码值） 
高 
短信验证码可爆破 
高 
登录认证可被绕过 
高 
短信内容可控 
中 
邮件验证码安全 
中 
前端可读的验证码机制 
中 
验证码可识别 
中 
验证码长度可控 
中 
无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等） 
中 
验证码机制过于简单 
中 
前端可控的验证码生成机制 
中 
验证码机制可以被绕过 
中 
验证码可重复利用 
中 
更改密码时不需要输入原密码 
中 
用户凭证暴力破解 
中 
单因素认证 
中 
用户账户可重复 
中 
弱口令 
高 
不安全的错误提示（单独提示账户、密码错误等） 
中
表格：不安全的配置 
反序列化漏洞 
中 
CORS跨域共享设置不严 
中 
应用程序未容错 
中 
jQuery 版本漏洞 
中 
Robots文件配置（互联网应用） 
中 
会话管理 
会话标识未更新 
中 
登录信息直接写入cookie 
中 
会话固定 
中 
账号可同时登陆 
中 
未启用会话超时功能 
中 
cookie属性安全 
中 
其他 
Apache Struts 2 S2-045远程代码执行漏洞 
高 
Struts2 S2-032任意代码执行 
高 
Struts2 S2-019 远程代码执行 
高 
Oracle WebLogic Server远程代码执行漏洞 
高
表格1：
列包括：注入类、SQL注入、高。
注入类为xml注入；SQL注入为高。
注入类为命令注入；SQL注入为高。
注入类为Xpath注入；SQL注入为高。
注入类为链接注入；SQL注入为高。
注入类为远程代码执行；SQL注入为高。
注入类为跨站类；SQL注入为存储型XSS；高为高。
注入类为反射型XSS；SQL注入为中。
注入类为DOM型XSS；SQL注入为中。
注入类为CSRF跨站；SQL注入为中。
注入类为SSRF服务器端请求伪造；SQL注入为中。
注入类为敏感信息泄露；SQL注入为敏感信息泄露；高为高。
注入类为敏感信息未模糊化；SQL注入为高。
注入类为后台管理界面外网暴露；SQL注入为中。
注入类为js文件敏感信息泄露；SQL注入为中。
注入类为密码不应返回前端；SQL注入为中。
注入类为内部IP地址泄露；SQL注入为中。
注入类为WEB.XML配置文件泄露；SQL注入为高。
注入类为中间件信息泄露；SQL注入为中。
注入类为TOMCAT示例文件未删除；SQL注入为中。
注入类为安装文件未删除；SQL注入为高。
注入类为备份文件泄露；SQL注入为高。
注入类为.svn信息泄露；SQL注入为中。
注入类为文件遍历；SQL注入为中。
注入类为目录遍历；SQL注入为中。
注入类为服务器路径泄露；SQL注入为中。
注入类为任意文件上传/下载漏洞；SQL注入为任意文件上传；高为高。
注入类为任意文件下载/读取；SQL注入为高。
注入类为任意文件删除；SQL注入为高。
注入类为不安全的数据传输；SQL注入为启用不安全的HTTP方法；高为中。
注入类为敏感信息明文传输；SQL注入为高。
注入类为敏感数据GET传输；SQL注入为中。
注入类为会话令牌不应写入URL；SQL注入为中。
注入类为登录信息不应写入URL；SQL注入为中。
注入类为脆弱的加密方式；SQL注入为中。
表格2：
列包括：逻辑权限、垂直越权访问、高。
逻辑权限为水平越权访问；垂直越权访问为高。
逻辑权限为未授权访问；垂直越权访问为高。
逻辑权限为用户密码重置漏洞；垂直越权访问为高。
逻辑权限为支付漏洞；垂直越权访问为高。
逻辑权限为重放漏洞（认证、交易数据）；垂直越权访问为高。
逻辑权限为防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改）；垂直越权访问为高。
逻辑权限为内网接口无校验访问；垂直越权访问为中。
逻辑权限为互联网接口无校验访问；垂直越权访问为中。
逻辑权限为未验证的URL跳转；垂直越权访问为中。
逻辑权限为安全功能设计不健全；垂直越权访问为短信轰炸；高为高。
逻辑权限为短信验证码重复利用；垂直越权访问为高。
逻辑权限为短信验证码未绑定；垂直越权访问为高。
逻辑权限为验证码返回到前端（短信、图形验证码值）；垂直越权访问为高。
逻辑权限为短信验证码可爆破；垂直越权访问为高。
逻辑权限为登录认证可被绕过；垂直越权访问为高。
逻辑权限为短信内容可控；垂直越权访问为中。
逻辑权限为邮件验证码安全；垂直越权访问为中。
逻辑权限为前端可读的验证码机制；垂直越权访问为中。
逻辑权限为验证码可识别；垂直越权访问为中。
逻辑权限为验证码长度可控；垂直越权访问为中。
逻辑权限为无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等）；垂直越权访问为中。
逻辑权限为验证码机制过于简单；垂直越权访问为中。
逻辑权限为前端可控的验证码生成机制；垂直越权访问为中。
逻辑权限为验证码机制可以被绕过；垂直越权访问为中。
逻辑权限为验证码可重复利用；垂直越权访问为中。
逻辑权限为更改密码时不需要输入原密码；垂直越权访问为中。
逻辑权限为用户凭证暴力破解；垂直越权访问为中。
逻辑权限为单因素认证；垂直越权访问为中。
逻辑权限为用户账户可重复；垂直越权访问为中。
逻辑权限为弱口令；垂直越权访问为高。
逻辑权限为不安全的错误提示（单独提示账户、密码错误等）；垂直越权访问为中。
表格3：
列包括：不安全的配置、反序列化漏洞、中。
不安全的配置为CORS跨域共享设置不严；反序列化漏洞为中。
不安全的配置为应用程序未容错；反序列化漏洞为中。
不安全的配置为jQuery 版本漏洞；反序列化漏洞为中。
不安全的配置为Robots文件配置（互联网应用）；反序列化漏洞为中。
不安全的配置为会话管理；反序列化漏洞为会话标识未更新；中为中。
不安全的配置为登录信息直接写入cookie；反序列化漏洞为中。
不安全的配置为会话固定；反序列化漏洞为中。
不安全的配置为账号可同时登陆；反序列化漏洞为中。
不安全的配置为未启用会话超时功能；反序列化漏洞为中。
不安全的配置为cookie属性安全；反序列化漏洞为中。
不安全的配置为其他；反序列化漏洞为Apache Struts 2 S2-045远程代码执行漏洞；中为高。
不安全的配置为Struts2 S2-032任意代码执行；反序列化漏洞为高。
不安全的配置为Struts2 S2-019 远程代码执行；反序列化漏洞为高。
不安全的配置为Oracle WebLogic Server远程代码执行漏洞；反序列化漏洞为高。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.