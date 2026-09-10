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

Document: 白山云渗透测试服务方案.pptx [part 2]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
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
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 注入类 — [concept] 注入攻击类漏洞的统称
  - 链接注入 — [concept] 一种通过向链接中注入恶意参数或代码的攻击方式
  - 存储型XSS — [concept] 一种将恶意脚本持久化存储在服务器端，当用户访问时执行的跨站脚本攻击
  - 反射型XSS — [concept] 一种将恶意脚本通过URL参数反射回用户浏览器的跨站脚本攻击
  - 跨站类 — [concept] 跨站脚本攻击类漏洞的统称
  - DOM型XSS — [concept] 一种通过修改页面DOM结构触发恶意脚本执行的跨站脚本攻击
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 敏感信息未模糊化 — [concept] 指敏感信息在输出时未进行脱敏处理的安全问题
  - 后台管理界面外网暴露 — [concept] 后台管理界面可直接从外网访问，增加被攻击风险
  - js文件敏感信息泄露 — [concept] 指JavaScript文件中包含敏感信息的安全问题
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 密码不应返回前端 — [concept] 密码等敏感数据不应返回给前端，否则存在泄露风险
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 中间件信息泄露 — [concept] 指中间件版本等敏感信息被暴露的安全问题
  - TOMCAT示例文件未删除 — [concept] Tomcat服务器自带的示例文件未删除，可能泄露信息
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - .svn信息泄露 — [concept] 指.svn目录中的版本控制信息被泄露的安全问题
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 任意文件删除 — [concept] 指允许攻击者删除任意文件的安全漏洞
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 不安全的数据传输 — [concept] 指数据传输过程中未采取安全措施的安全问题
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - xml注入 — [concept] 一种通过向XML解析器注入恶意内容以操纵XML文档的攻击方式
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - 安装文件未删除 — [concept] 指安装文件未删除的安全问题
  - 文件遍历 — [concept] 一种通过遍历文件系统路径访问未授权文件的攻击方式
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.