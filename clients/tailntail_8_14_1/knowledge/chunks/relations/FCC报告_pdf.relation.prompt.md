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

Document: FCC报告.pdf

Known glossary terms (extract relations ONLY between these):
  - P9-K-1 — [product] 智能宠物喂食器的型号之一
  - 智能宠物喂食器 — [product] 一种智能化的宠物喂食设备，本报告测试的样品
  - FCCPart15 — [jargon] FCC法规第15部分
  - SubpartB — [jargon] FCC Part 15的B子部分
  - ClassB — [jargon] FCC认证中的B类设备分类
  - sDoC — [acronym] aliases=SuppliersDeclarationofConformity 供应商符合性声明
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际认证类型

---BEGIN DOCUMENT---
# FCC报告 - concise document brief
该文件为东莞Eursin Pet Electionic Technology Co.,Ltd.的智能宠物喂食器（型号P9-K-1及附加型号）的FCC测试报告，依据FCC Part 15, Subpart B, Class B(sDoC)标准进行测试，结果为通过（Positive）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.