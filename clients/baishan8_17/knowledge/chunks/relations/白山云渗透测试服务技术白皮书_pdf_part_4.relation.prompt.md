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

Document: 白山云渗透测试服务技术白皮书.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 站点信息收集 — [concept] 收集WEB服务信息、数据库信息和站点结构的过程
  - 端口扫描技术 — [concept] 通过扫描TCP/UDP端口确定开放服务数量和类型的技术
  - 溢出攻击技术 — [concept] 利用程序缓冲区溢出漏洞进行攻击的技术
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 注入漏洞 — [concept] 服务端未校验输入导致数据执行危险操作的漏洞类型
  - 参数错误 — [concept] 程序接收客户端参数时未过滤导致的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 信息收集工具 — [concept] 用于收集目标系统信息的工具类别
  - 溢出及口令破解工具 — [concept] 用于溢出攻击和口令破解的工具类别
  - WEB漏洞挖掘工具 — [contact] 用于发现Web应用安全漏洞的工具类别

---BEGIN DOCUMENT---
## 目录
上文：1
4.2.2 站点信息收集 .............................................................. 11
4.3 端口扫描技术 .................................................................. 11
4.4 溢出攻击技术 .................................................................. 12
4.6.1 跨站脚本 .................................................................. 13
4.6.2 注入漏洞 ............................... ............. 13
4.6.3 参数错误 ...... . 13
4.6.4 信息泄露 ..... . 13
4.6.5 其他 ....... . 14
五.相关工具 .... .. 15
5.1 信息收集工具 .... .. 15
5.2 溢出及口令破解工具 .. .. 15
5.3 WEB 漏洞挖掘工具 .. .. 16
六.服务输出 ... . 16
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.