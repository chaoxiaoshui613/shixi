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

Document: 实验室测试数据摘要.xlsx

Known glossary terms (extract relations ONLY between these):
  - 水泵老化测试 — [concept] 对水泵进行老化测试的过程或项目
  - FDA认证 — [concept] 美国食品药品监督管理局的认证
  - 水泵 — [concept] 用于输送液体的机械设备

---BEGIN DOCUMENT---
# 实验室测试数据摘要 - concise document brief
该文档为水泵老化测试数据摘要，记录了测试仪器与水泵距离30cm时噪音≤26 dB、水泵连续运行10000h无衰减，并提及已取得FDA认证。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.