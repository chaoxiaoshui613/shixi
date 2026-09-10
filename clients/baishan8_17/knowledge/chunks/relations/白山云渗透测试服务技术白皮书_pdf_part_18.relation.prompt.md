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

Document: 白山云渗透测试服务技术白皮书.pdf [part 18]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 高防 — [jargon] 高防IP或高防服务
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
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
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 敏感信息未模糊化 — [concept] 指敏感信息在输出时未进行脱敏处理的安全问题
  - 后台管理界面外网暴露 — [concept] 后台管理界面可直接从外网访问，增加被攻击风险
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - js文件敏感信息泄露 — [concept] 指JavaScript文件中包含敏感信息的安全问题
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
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
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞
  - Web应用 — [contact] 通过浏览器访问的应用程序类型

---BEGIN DOCUMENT---
## 4.6.5 其他
除以上四种常见WEB 漏洞外，还有很多可能造成WEB 应用被入侵的问题。例如，最为常见的是口令易被猜解和用户之间存在越权访问，这些问题在漏洞挖掘过程中，测试人员都会根据现场情况并结合个人经验进行必要的测试工作。
表格：不安全的配置 反序列化漏洞 中 注入类 逻辑权限 Xpath注入 高 用户密码重置漏洞 CORS跨域共享设置不严 中 链接注入 高 高 重放漏洞（认证、交易数据） 高 应用程序未容错 中 存储型XSS 高 防篡改（对影响价格、会员积分等交易场 jQuery 版本漏洞 中 反射型XSS 中 程不被篡改） 高 跨站类 DOM型XSS 中 Robots文件配置（互联网应用） 中 未 中 互联网接口无校验访问 SSRF服务器端请求伪造 中 验证的URL跳转 中 会话管理 会话标识未更新 中 高 敏感信息未模糊化 后台管理界面外网暴露 中 登录信息直接写入cookie 中 js文件敏感信息泄露 中 验证码返回到前端（短信、图形验证码值） 高 会话固定 中 内部IP地址泄露 中 短信验证码可爆破 高 账号可同时登陆 中 WEB.XML配置文件泄露 高 登录认证可被绕过 敏感信息泄露 中间件信息泄露 中 未启用会话超时功能 中 TOMCAT示例文件未删除 中 中 前端可读的验证码机制 中 cookie属性安全 中 备份文件泄露 高 验证码长度可控 中 其他 Apache Struts 2 S2-045远程代码执行漏洞 高 .svn信息泄露 中 安全功能设计不健全 无图形验证码功能（登录注册页面、短信 及邮箱认证页面、限时抢购类等） 中 文件追历 中 目录遍历 中 验证码机制过于简单 中 服务器路径泄露 中 前端可控的验证码生成机制 Struts2 S2-032任意代码执行 高 中 任意文件上传 验证码机制可以被绕过 载漏洞 任意文件下载/读取 高 验证码可重复利用 中 Struts2 S2-019 远程代码执行 高 更改密码时不需要输入原密码 中 启用不安全的HTTP方法 中 不安全的数据传 敏感数据GET传输 中 Oracle WebLogic Server远程代码执行漏洞 高 输 会话令牌不应写入URL 中 弱口令 不安全的错误提示（单独提示账户、密码错误等） 中
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.