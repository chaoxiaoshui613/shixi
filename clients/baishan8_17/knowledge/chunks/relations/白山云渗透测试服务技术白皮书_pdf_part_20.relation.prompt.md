You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 白山云渗透测试服务技术白皮书.pdf [part 20]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 逆向分析 — [concept] 对程序进行反向工程分析以理解其逻辑
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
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
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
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
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - 验证码长度可控 — [concept] 验证码长度可被控制，降低安全性
  - 无图形验证码功能 — [concept] 系统缺少图形验证码功能，存在安全风险
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 验证码机制过于简单 — [concept] 验证码机制设计简单，容易被破解
  - 前端可控的验证码生成机制 — [concept] 验证码生成机制在前端可控，存在安全风险
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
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
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 安装文件未删除 — [concept] 指安装文件未删除的安全问题
  - 文件遍历 — [concept] 一种通过遍历文件系统路径访问未授权文件的攻击方式
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - CAS — [acronym] 中央认证服务，用于单点登录
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：信验证码可爆破 高 Activity组件绕过 中 内部IP地址泄露 中 登录认证可被绕过 高 Broadcast Receiver组件本地拒绝服务 中 WEB.
XML配置文件泄露 高 短信内容可控 邮件验证码安全 中 客户端运行时安全测评 Content Provider组件本地拒绝服务 中 中间件信息泄露 中 中 Service组件本地拒绝服务 中 TOMCAT示例文件未删除 中 前端可读的验证码机制 验证码可识别 中 本地数据文件存储安全 高 安装文件未删除 高 中 调试信息是否关闭 中 备份文件泄露 高 验证码长度可控 中 应用完整性校验 中 文件遍历 中 无图形验证码功能（登录注册页面、短信及 逆向分析 中 目录遍历 中 中 邮箱认证页面、限时抢购类等） 中 客户端安全防护测评 代码安全测评 二次打包 中 服务器路径泄露 验证码机制过于简单 中 允许任意备份检测 中 任意文件上传 前端可控的验证码生成机制 中 硬编码的加密秘钥检测 高 任意文件上传/下载 任意文件下载/读取 验证码机制可以被绕过 中 第三方SDK安全性检测 中 漏洞 任意文件删除 验证码可重复利用 中 手势密码安全 留存的测试组件或信息 中 启用不安全的HTTP方法 高高高 中 更改密码时不需要输入原密码 中 保留的内网地址信息 中 用户凭证暴力破解 中 手势密码复杂度 中 敏感信息明文传输 高 中 单因素认证 中 手势密码修改和取消 中 敏感数据GET传输 不安全的数据传输 用户账户可重复 中 注入类 手势密码本地信息保存 高 会话令牌不应写入URL 中 中 弱口令 高 SQL注入 高 登录信息不应写入URL 中 不安全的错误提示（单独提示账户、密码错 xml注入 脆弱的加密方式 高 误等） 中 命令注入 高 垂直越权访问 水平越权访问 反序列化漏洞 中 Xpath注入 高 未授权访问 高高高高高 CORS跨域共享设置不严 应用程序未容错 中 高 不安全的配置 中 链接注入 远程代码执行 高 用户密码重置漏洞 jQuery 版本漏洞 中 存储型XSS 高 支付漏洞 Robots文件配置（互联网应用） 中 反射型XSS 中 重放漏洞（认证、交易数据） 会话标识未更新 中 跨站类 CSRF跨站 DOM型XSS 中 逻辑权限 防篡改（对影响价格、会员积分 等交易场景的数字参数信息进行 高 登录信息直接写入cookie 会话固定 中 中 中 效验，保证传输过程不被篡改） 会话管理 账号可同时登陆 中 SSRF服务器端请求伪造 中
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.