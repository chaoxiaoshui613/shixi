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

Document: 白山云渗透测试服务技术白皮书.pdf [part 23]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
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
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：4列为安全功能设计不健全；第5列为无图形验证码功能（登录注册页面、短信。
第4列为及邮箱认证页面、限时抢购类等）。
第4列为中。
第2列为文件追历；第3列为中。
第2列为目录遍历；第3列为中；第5列为验证码机制过于简单；第6列为中。
第2列为服务器路径泄露；第3列为中；第5列为前端可控的验证码生成机制。
第2列为Struts2 S2-032任意代码执行；第3列为高。
第1列为中。
第2列为任意文件上传；第5列为验证码机制可以被绕过。
第1列为载漏洞；第2列为任意文件下载/读取；第3列为高；第6列为验证码可重复利用；第7列为中；第8列为Struts2 S2-019 远程代码执行；不安全的配置为高。
第5列为更改密码时不需要输入原密码；第6列为中。
第2列为启用不安全的HTTP方法；第3列为中。
第1列为不安全的数据传；第2列为敏感数据GET传输；第3列为中。
第5列为Oracle WebLogic Server远程代码执行漏洞；第6列为高。
第1列为输；第2列为会话令牌不应写入URL；第3列为中；第5列为弱口令。
第5列为不安全的错误提示（单独提示账户、密码错误等）；第6列为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.