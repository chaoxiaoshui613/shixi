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

Document: 白山云渗透测试服务技术白皮书.pdf [part 27]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 信息收集工具 — [concept] 用于收集目标系统信息的工具类别
  - .NET — [product] 微软公司的软件开发框架
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - Sqlmap — [product] 一款自动化SQL注入检测与利用工具

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.