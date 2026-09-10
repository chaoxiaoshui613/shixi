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

Document: Web安全加速操作手册.pdf [part 17]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - IP请求频率 — [concept] IP地址的请求频率，用于访问控制
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 单IP单URL请求频率 — [concept] 单个IP对单个URL的请求频率指标
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 源响应状态码 — [concept] 源服务器响应的请求状态码

---BEGIN DOCUMENT---
## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
上文：务器端口，如 80，443 等于 不等于 IP请求频率 单IP 单 URL 请求频率 客户端发出请求的频率 客户端发出单个 URL 的 •
大于 X秒Y次 •
大于 X秒Y次 源响应状态码 源服务器响应的请求状 态码，如403，404，405 等 状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.