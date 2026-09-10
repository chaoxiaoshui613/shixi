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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 宠物喂养用水粮碗专利.pdf

Known glossary terms (extract relations ONLY between these):
  - 东莞市优普宠爱电子科技有限公司 — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 专利号 — [concept] 专利的编号标识，用于唯一识别一项专利
  - 授权公告日 — [concept] 专利被授权并公告的日期
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物喂养用水粮碗 — [product] 一种用于宠物喂养的、同时容纳水和粮食的碗具外观设计
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计给予保护的专利

---BEGIN DOCUMENT---
# 宠物喂养用水粮碗专利 - concise document brief
该文件为东莞市优普宠爱电子科技有限公司持有的宠物喂养用水粮碗外观设计专利证书，专利号ZL 2020 3 0565695.4，授权公告日2021年02月26日。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.