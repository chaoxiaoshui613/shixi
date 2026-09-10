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

Document: 白山云渗透测试服务技术白皮书.pdf [part 5]

Known glossary terms (reference these as subjects):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - .a — [concept] iOS静态库文件格式
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 逆向分析 — [concept] 对程序进行反向工程分析以理解其逻辑
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 信息收集工具 — [concept] 用于收集目标系统信息的工具类别
  - 溢出及口令破解工具 — [concept] 用于溢出攻击和口令破解的工具类别
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
  - ASP — [acronym] 微软公司开发的动态网页技术
  - .NET — [product] 微软公司的软件开发框架
  - Perl — [product] 一种编程语言，常用于编写渗透测试脚本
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
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 短信验证码重复利用 — [concept] 指同一短信验证码可被多次使用的安全漏洞
  - 键盘键入安全性测评 — [concept] 对键盘输入过程安全性进行评估的测试类别
  - 软键盘安全 — [concept] 指软键盘输入的安全性
  - 短信验证码未绑定 — [concept] 指短信验证码未与特定用户或会话绑定的安全漏洞
  - Activity组件本地拒绝服务 — [concept] 指Activity组件存在本地拒绝服务漏洞
  - Activity劫持 — [concept] 指Activity组件被恶意劫持的安全漏洞
  - 密码不应返回前端 — [concept] 密码等敏感数据不应返回给前端，否则存在泄露风险
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - Activity组件绕过 — [concept] 指Activity组件可被绕过的安全漏洞
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
  - 短信内容可控 — [concept] 指短信内容可被攻击者控制的安全漏洞
  - 客户端运行时安全测评 — [concept] 对客户端运行时安全性进行评估的测试类别
  - ContentProvider组件本地拒绝服务 — [concept] 指Content Provider组件存在本地拒绝服务漏洞
  - 中间件信息泄露 — [concept] 指中间件版本等敏感信息被暴露的安全问题
  - Service组件本地拒绝服务 — [concept] 指Service组件存在本地拒绝服务漏洞
  - TOMCAT示例文件未删除 — [concept] Tomcat服务器自带的示例文件未删除，可能泄露信息
  - 前端可读的验证码机制 — [concept] 验证码机制在前端可被读取，存在安全风险
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - 验证码长度可控 — [concept] 验证码长度可被控制，降低安全性
  - 无图形验证码功能 — [concept] 系统缺少图形验证码功能，存在安全风险
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 验证码机制过于简单 — [concept] 验证码机制设计简单，容易被破解
  - 前端可控的验证码生成机制 — [concept] 验证码生成机制在前端可控，存在安全风险
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 第三方SDK安全性检测 — [concept] 对第三方SDK进行安全性检测
  - 任意文件删除 — [concept] 指允许攻击者删除任意文件的安全漏洞
  - 手势密码安全 — [concept] 对手势密码的安全性评估
  - 留存的测试组件或信息 — [concept] 测试后遗留的组件或信息
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 保留的内网地址信息 — [concept] 保留了内网地址信息
  - 用户凭证暴力破解 — [concept] 通过暴力尝试破解用户凭证的攻击方式
  - 手势密码复杂度 — [concept] 手势密码的复杂度要求
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 单因素认证 — [concept] 仅依赖一种认证因素（如密码）的身份验证方式
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 不安全的数据传输 — [concept] 指数据传输过程中未采取安全措施的安全问题
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 手势密码本地信息保存 — [concept] 手势密码在本地保存的信息
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - xml注入 — [concept] 一种通过向XML解析器注入恶意内容以操纵XML文档的攻击方式
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - Sqlmap — [product] 一款自动化SQL注入检测与利用工具
  - Metasploit — [product] 一款开源渗透测试框架，用于漏洞利用与安全评估
  - PowerSploit — [product] 一款基于PowerShell的渗透测试工具集
  - Hydra — [product] 一款在线口令破解工具，支持多种协议
  - JohntheRipper — [product] 一款离线密码破解工具
  - mimikatz — [product] 一款Windows凭据提取与利用工具
  - BurpSuite — [product] 一款Web应用安全测试工具，用于拦截、扫描与测试
  - OWASPZAP — [product] 一款开源的Web应用安全扫描工具
  - Fiddler — [product] 一款HTTP调试代理工具，用于捕获与分析网络流量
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
  - CAS — [acronym] 中央认证服务，用于单点登录
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - WEB漏洞挖掘工具 — [contact] 用于发现Web应用安全漏洞的工具类别
  - WEB扫描器 — [contact] 具备爬虫功能等用于扫描WEB应用的工具
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性
  - 白山云Web扫描器 — [contact] 白山云自研的符合OWASP标准的Web扫描工具
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 4.6.5 其他
上文：漏洞；第6列为高。
第1列为输；第2列为会话令牌不应写入URL；第3列为中；第5列为弱口令。
第5列为不安全的错误提示（单独提示账户、密码错误等）；第6列为中。
表格2：
列包括：安全通信测评、不安全的HTTP协议、高中、、敏感信息泄露、高、短信轰炸、高。
安全通信测评为服务端证书校验；高中为敏感信息未模糊化；第4列为高；敏感信息泄露为短信验证码重复利用；高为高。
安全通信测评为键盘键入安全性测评；不安全的HTTP协议为软键盘安全；高中为中；第4列为后台管理界面外网暴露；敏感信息泄露为中；高为短信验证码未绑定；短信轰炸为高。
安全通信测评为Activity组件本地拒绝服务；不安全的HTTP协议为中；高中为js文件敏感信息泄露；第4列为中；敏感信息泄露为验证码返回到前端（短信、图形验证码值）；高为高。
安全通信测评为Activity劫持；不安全的HTTP协议为高；高中为密码不应返回前端；第4列为中；敏感信息泄露为短信验证码可爆破；高为高。
安全通信测评为Activity组件绕过；不安全的HTTP协议为中；高中为内部IP地址泄露；第4列为中；敏感信息泄露为登录认证可被绕过；高为高。
安全通信测评为Broadcast Receiver组件本地拒绝服务；不安全的HTTP协议为中；高中为WEB.XML配置文件泄露；第4列为高；敏感信息泄露为短信内容可控 邮件验证码安全；高为中。
安全通信测评为客户端运行时安全测评；不安全的HTTP协议为Content Provider组件本地拒绝服务；高中为中；第4列为中间件信息泄露；敏感信息泄露为中；短信轰炸为中。
安全通信测评为Service组件本地拒绝服务；不安全的HTTP协议为中；高中为TOMCAT示例文件未删除；第4列为中；敏感信息泄露为前端可读的验证码机制 验证码可识别；高为中。
安全通信测评为本地数据文件存储安全；不安全的HTTP协议为高；高中为安装文件未删除；第4列为高；高为中。
安全通信测评为调试信息是否关闭；不安全的HTTP协议为中；高中为备份文件泄露；第4列为高；敏感信息泄露为验证码长度可控；高为中。
安全通信测评为应用完整性校验；不安全的HTTP协议为中；高中为文件遍历；第4列为中；敏感信息泄露为无图形验证码功能（登录注册页面、短信及。
安全通信测评为逆向分析；不安全的HTTP协议为中；高中为目录遍历；第4列为中 中；敏感信息泄露为邮箱认证页面、限时抢购类等）；高为中。
安全通信测评为客户端安全防护测评 代码安全测评；不安全的HTTP协议为二次打包；高中为中；第4列为服务器路径泄露；高为验证码机制过于简单；高为中。
安全通信测评为允许任意备份检测；不安全的HTTP协议为中；高中为任意文件上传；敏感信息泄露为前端可控的验证码生成机制；短信轰炸为中。
安全通信测评为硬编码的加密秘钥检测；不安全的HTTP协议为高；高中为任意文件上传/下载 任意文件下载/读取；敏感信息泄露为验证码机制可以被绕过；短信轰炸为中。
安全通信测评为第三方SDK安全性检测；不安全的HTTP协议为中；高中为漏洞 任意文件删除；高为验证码可重复利用；短信轰炸为中。
安全通信测评为手势密码安全；不安全的HTTP协议为留存的测试组件或信息；高中为中；第4列为启用不安全的HTTP方法；敏感信息泄露为高高高 中；高为更改密码时不需要输入原密码；高为中。
安全通信测评为保留的内网地址信息；不安全的HTTP协议为中；敏感信息泄露为用户凭证暴力破解；短信轰炸为中。
安全通信测评为手势密码复杂度；不安全的HTTP协议为中；高中为敏感信息明文传输；第4列为高 中；敏感信息泄露为单因素认证；短信轰炸为中。
安全通信测评为手势密码修改和取消；不安全的HTTP协议为中；高中为敏感数据GET传输 不安全的数据传输；高为用户账户可重复；短信轰炸为中。
安全通信测评为注入类；不安全的HTTP协议为手势密码本地信息保存；高中为高；第4列为会话令牌不应写入URL；敏感信息泄露为中 中；高为弱口令；高为高。
安全通信测评为SQL注入；不安全的HTTP协议为高；高中为登录信息不应写入URL；第4列为中；高为不安全的错误提示（单独提示账户、密码错。
安全通信测评为xml注入；高中为脆弱的加密方式；第4列为高；敏感信息泄露为误等）；短信轰炸为中。
安全通信测评为命令注入；不安全的HTTP协议为高；高中为垂直越权访问 水平越权访问；高为反序列化漏洞；短信轰炸为中。
不安全的HTTP协议为Xpath注入；高中为高；第4列为未授权访问；敏感信息泄露为高高高高高；高为CORS跨域共享设置不严 应用程序未容错；高为中。
不安全的HTTP协议为高；敏感信息泄露为不安全的配置；短信轰炸为中。
安全通信测评为链接注入 远程代码执行；不安全的HTTP协议为高；高中为用户密码重置漏洞；敏感信息泄露为jQuery 版本漏洞；短信轰炸为中。
安全通信测评为存储型XSS；不安全的HTTP协议为高；高中为支付漏洞；敏感信息泄露为Robots文件配置（互联网应用）；短信轰炸为中。
安全通信测评为反射型XSS；不安全的HTTP协议为中；高中为重放漏洞（认证、交易数据）；敏感信息泄露为会话标识未更新；短信轰炸为中。
安全通信测评为跨站类 CSRF跨站；不安全的HTTP协议为DOM型XSS；高中为中；第4列为逻辑权限 防篡改（对影响价格、会员积分 等交易场景的数字参数信息进行；敏感信息泄露为高；高为登录信息直接写入cookie 会话固定；高为中 中。
不安全的HTTP协议为中；高中为效验，保证传输过程不被篡改）；敏感信息泄露为会话管理；高为账号可同时登陆；短信轰炸为中。
安全通信测评为SSRF服务器端请求伪造；不安全的HTTP协议为中；高中为内网接口无校验访问；第4列为中；敏感信息泄露为未启用会话超时功能；短信轰炸为中。
高中为互联网接口无校验访问；第4列为中；敏感信息泄露为cookie属性安全；短信轰炸为中。
高中为未验证的URL跳转；第4列为中；短信轰炸为高。
不安全的HTTP协议为其他；高中为Apache Struts 2 S2-045远程代码执行漏洞 Struts2 S2-032任意代码执行 Struts2 S2-019 远程代码执行；第4列为高；敏感信息泄露为高。
## 五.相关工具
本章节列出部分常见的渗透测试工具，但并不能完整包括真实环境下全部渗透测试工具。
## 5.1 信息收集工具
表格：工具名称 官方地址 Nessus http://www.tenable.com/ Nmap http://nmap.org/ httprecon http://www.computec.ch/projekte/httprecon/ nikto http://cirt.net/nikto2 AWVS https://www.acunetix.com/vulnerability-scanner/download NC http://joncraton.org/files/nc111nt.zip Sqlmap http://sqlmap.org/
表格1：
列包括：工具名称、官方地址。
工具名称为Nessus；官方地址为http://www.tenable.com/。
工具名称为Nmap；官方地址为http://nmap.org/。
工具名称为httprecon；官方地址为http://www.computec.ch/projekte/httprecon/。
工具名称为nikto；官方地址为http://cirt.net/nikto2。
工具名称为AWVS；官方地址为https://www.acunetix.com/vulnerability-scanner/download。
工具名称为NC；官方地址为http://joncraton.org/files/nc111nt.zip。
工具名称为Sqlmap；官方地址为http://sqlmap.org/。
## 5.2 溢出及口令破解工具
溢出及口令破解工具
贵州白山云科技股份有限公司
表格：工具名称 官方地址 Metasploit http://www.metasploit.com/ PowerSploit https://github.com/mattifestation/PowerSploit Hydra http://freeworld.thc.org/thc-hydra/ John the Ripper http://www.openwall.com/john/ mimikatz http://blog.gentilkiwi.com/mimikatz
表格1：
列包括：工具名称、官方地址。
工具名称为Metasploit；官方地址为http://www.metasploit.com/。
工具名称为PowerSploit；官方地址为https://github.com/mattifestation/PowerSploit。
工具名称为Hydra；官方地址为http://freeworld.thc.org/thc-hydra/。
工具名称为John the Ripper；官方地址为http://www.openwall.com/john/。
工具名称为mimikatz；官方地址为http://blog.gentilkiwi.com/mimikatz。
## 5.3 WEB 漏洞挖掘工具
表格：工具名称 官方地址 BurpSuite http://portswigger.net/burp/ OWASP ZAP https://github.com/zaproxy/zaproxy/wiki/Downloads Fiddler http://www.fiddler2.com/fiddler2/ Perl http://www.perl.org/ 白山云 Web 扫描器 白山云自研OWASP 标准web 扫描器
表格1：
列包括：工具名称、官方地址。
工具名称为BurpSuite；官方地址为http://portswigger.net/burp/。
工具名称为OWASP ZAP；官方地址为https://github.com/zaproxy/zaproxy/wiki/Downloads。
工具名称为Fiddler；官方地址为http://www.fiddler2.com/fiddler2/。
工具名称为Perl；官方地址为http://www.perl.org/。
工具名称为白山云 Web 扫描器；官方地址为白山云自研OWASP 标准web 扫描器。
## 六.服务输出
通过对服务结果综合分析，统一输出《安全渗透测试报告》。内容包括安全渗透测试的测试目标、测试依据、测试结论、测试计划、漏洞名称、漏洞描述、漏洞危害、漏洞简述、测试过程、修复建议及整体安全建议等。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.