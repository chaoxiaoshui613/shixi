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

Document: 胡灿讲解视频1(1).txt [part 2]

Known glossary terms (extract relations ONLY between these):
  - 绿水青山 — [concept] 指代良好生态环境的常用表述
  - 数字大脑 — [concept] 比喻数字化的指挥中枢
  - 环卫指挥棒 — [concept] 比喻环卫工作的指挥工具
  - 最干净城市 — [concept] 城市管理目标，指环境卫生达到高标准。

---BEGIN DOCUMENT---
# 胡灿讲解视频1(1)
上文：实时生成，生成数据，再和垃圾场的数据进行比对，这样既能够帮助我们整体了解收运情况，为餐厨废弃物处置提供数字支持，数字富含生机活力，数字科技改造，环卫工作，南昌。
当环卫打造数字大脑，充当环卫指挥棒，把科技创新势能转化为打造绿水青山，打造最干净城市的不竭动力。
希望通过我们的工作，留给子孙后代一个绿色、干净、有序、整洁的城市环境，将绿水青山留给子孙后代。
感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.