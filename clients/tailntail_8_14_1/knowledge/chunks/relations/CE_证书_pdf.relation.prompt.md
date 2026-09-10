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

Document: CE 证书.pdf

Known glossary terms (extract relations ONLY between these):
  - smartpetfeeder — [concept] 智能宠物喂食器，一种自动化宠物喂养设备。
  - HUT2012522-1EC — [concept] 该CE证书的编号
  - P9-K-1 — [product] 智能宠物喂食器的型号之一
  - P9-K-2 — [product] 智能宠物喂食器的型号之一
  - P9-K-3 — [product] 智能宠物喂食器的型号之一
  - PT03K — [product] 智能宠物喂食器的型号之一
  - P9-W-1 — [product] 智能宠物喂食器的型号之一
  - P9-W-2 — [product] 智能宠物喂食器的型号之一
  - P9-W-3 — [product] 智能宠物喂食器的型号之一
  - PT03 — [product] 智能宠物喂食器的型号之一
  - P9-V-1 — [product] 智能宠物喂食器的型号之一
  - PT03V — [product] 智能宠物喂食器的型号之一
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型

---BEGIN DOCUMENT---
# CE 证书 - concise document brief
This is a CE Attestation of Compliance certificate issued by Shenzhen HUT Testing Technology Co., Ltd. to Dongguan Eursin Pet Electionic Technology Co., Ltd. for the smart pet feeder models P9-K-1, P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V, confirming compliance with the EMC directive 2014/30/EU based on the listed test standards, with certificate number HUT2012522-1EC issued on May 22, 2021.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.