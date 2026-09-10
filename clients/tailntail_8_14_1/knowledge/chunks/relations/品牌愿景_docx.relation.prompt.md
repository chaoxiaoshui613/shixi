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

Document: 品牌愿景.docx

Known glossary terms (extract relations ONLY between these):
  - 宠物智能用品品牌 — [concept] 宠物智能用品品牌，指专注于宠物智能用品的品牌类别
  - 宠物智能用品 — [concept] 宠物智能用品这一产品类别

---BEGIN DOCUMENT---
（文档开头）
使命：
以科技赋能养宠生活，
让养宠更省心。
愿景：
成为国内领先、用户喜爱的
宠物智能用品品牌。
价值观：
爱宠为本，创新务实
Slogan
让养宠 更省心
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.