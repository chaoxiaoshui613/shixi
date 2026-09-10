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

Document: ROHS报告.pdf

Known glossary terms (extract relations ONLY between these):
  - 智能宠物喂食器 — [product] 一种智能化的宠物喂食设备，本报告测试的样品
  - RoHS — [concept] aliases=RoHS指令 限制有害物质指令，欧盟关于电子电气产品中特定有害物质限制的法规
  - 铅 — [concept] 一种重金属元素，RoHS指令限制的有害物质之一
  - 汞 — [concept] 一种重金属元素，RoHS指令限制的有害物质之一
  - 镉 — [concept] 一种重金属元素，RoHS指令限制的有害物质之一
  - 六价铬 — [concept] 铬的一种价态，RoHS指令限制的有害物质之一
  - PBBs — [acronym] aliases=多溴联苯 多溴联苯，RoHS指令限制的溴化阻燃剂类有害物质
  - PBDEs — [acronym] aliases=多溴二苯醚 多溴二苯醚，RoHS指令限制的溴化阻燃剂类有害物质
  - 邻苯二甲酸酯 — [concept] 一类增塑剂化合物，RoHS指令限制的有害物质
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计

---BEGIN DOCUMENT---
# ROHS报告 - concise document brief
该报告为智能宠物喂食器样品的RoHS测试报告，测试结果显示铅、汞、镉、六价铬、PBBs、PBDEs及邻苯二甲酸酯等物质符合RoHS指令(EU)2015/863的要求。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.