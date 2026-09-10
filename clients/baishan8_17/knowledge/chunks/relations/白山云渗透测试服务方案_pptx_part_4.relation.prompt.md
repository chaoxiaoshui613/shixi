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

Document: 白山云渗透测试服务方案.pptx [part 4]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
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
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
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
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## **WEB类-渗透测试检查项**
上文：ts2 S2-032任意代码执行 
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.