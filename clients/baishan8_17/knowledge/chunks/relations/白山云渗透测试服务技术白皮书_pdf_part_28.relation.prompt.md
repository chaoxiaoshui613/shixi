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

Document: 白山云渗透测试服务技术白皮书.pdf [part 28]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 溢出及口令破解工具 — [concept] 用于溢出攻击和口令破解的工具类别
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Metasploit — [product] 一款开源渗透测试框架，用于漏洞利用与安全评估
  - PowerSploit — [product] 一款基于PowerShell的渗透测试工具集
  - Hydra — [product] 一款在线口令破解工具，支持多种协议
  - JohntheRipper — [product] 一款离线密码破解工具
  - mimikatz — [product] 一款Windows凭据提取与利用工具

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.