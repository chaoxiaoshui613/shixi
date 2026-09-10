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

Document: 白山云渗透测试服务方案.pptx [part 11]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 链接注入 — [concept] 一种通过向链接中注入恶意参数或代码的攻击方式
  - 存储型XSS — [concept] 一种将恶意脚本持久化存储在服务器端，当用户访问时执行的跨站脚本攻击
  - 反射型XSS — [concept] 一种将恶意脚本通过URL参数反射回用户浏览器的跨站脚本攻击
  - 跨站类 — [concept] 跨站脚本攻击类漏洞的统称
  - DOM型XSS — [concept] 一种通过修改页面DOM结构触发恶意脚本执行的跨站脚本攻击
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - APP类-渗透测试检查项 — [concept] 针对移动应用APP的渗透测试检查项目

---BEGIN DOCUMENT---
## **APP类-渗透测试检查项**
上文：链接注入；不安全的HTTP协议为高。
安全通信测评为远程代码执行；不安全的HTTP协议为高。
安全通信测评为跨站类；不安全的HTTP协议为存储型XSS；高为高。
安全通信测评为反射型XSS；不安全的HTTP协议为中。
安全通信测评为DOM型XSS；不安全的HTTP协议为中。
安全通信测评为CSRF跨站；不安全的HTTP协议为中。
安全通信测评为SSRF服务器端请求伪造；不安全的HTTP协议为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.