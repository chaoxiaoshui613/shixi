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

Document: 白山云渗透测试服务技术白皮书.pdf [part 17]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 注入漏洞 — [concept] 服务端未校验输入导致数据执行危险操作的漏洞类型
  - 参数错误 — [concept] 程序接收客户端参数时未过滤导致的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Shell — [concept] 操作系统的命令行解释器
  - 站点结构 — [concept] 网站页面的组织结构和链接关系
  - LDAP注入 — [concept] 针对LDAP查询的注入攻击
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 系统命令注入 — [concept] 通过输入构造系统命令的注入攻击
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 互联网 — [concept] 全球性的计算机网络系统
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序

---BEGIN DOCUMENT---
## 4.6.2 注入漏洞
注入漏洞中常见的为 SQL 注入（SQL Injection），SQL注入是指当服务端接受客户端信息时，未对客户端信息进行任何校验就将其送入数据库中进行查询操作，而恶意用户只需对客户端提交信息进行一定的构造，就可以导致数据执行一些危险操作。
类似的，注入漏洞还存在其他方式，如：LDAP 注入、XPath 注入、系统命令注入等。
测试人员在测试注入漏洞前，会先根据收集到的一些信息判断远程目标系统类型、编写程序脚本所使用的语言以及后台数据库类型等信息，然后结合交互查询过程中产生的信息提交测试脚本，以确认系统是否存在注入漏洞。
## 4.6.3 参数错误
参数错误与注入漏洞相似，但一般参数错误漏洞是直接作用在 WEB 程序本身，而不像注入漏洞那样作用于后台支撑的应用。
参数错误主要是指在程序接收客户端参数时（一般为 GET 和 POST 两种参数），对客户端提交参数未做过滤，而同时 WEB 脚本之间又不具备严格的访问控制，进而导致通过错误的参数直接浏览、修改甚至获得WEB Shell。
对于错误参数的测试，测试人员需对网站的整体结构有一定的了解，通过测试人员对站点结构的精确掌握，构造错误的参数便可能造成恶意修改站点数据。
## 4.6.4 信息泄露
信息泄露往往来自多个层面，而其中由于服务配置错误引起的信息泄露最为常见。
测试人员在测试信息泄露时，需收集应用服务器的信息，结合该信息测试人员可确认该 应用上可能出现的错误配置，并通过各种手段针对每种可能的错误配置进行逐一排查。同时 测试人员可以结合互联网搜索引擎，搜索并发现目标系统使用人员可能泄露的相关配置信息。
除此之外，测试人员还会结合个人经验对站点的一些目录或文件进行猜解，例如：针对后台管理地址的猜解。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.