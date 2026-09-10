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

Document: ROHS 证书.pdf

Known glossary terms (extract relations ONLY between these):
  - smartpetfeeder — [concept] 智能宠物喂食器，一种自动化宠物喂养设备。
  - PT03 — [product] 智能宠物喂食器的型号之一
  - PT03V — [product] 智能宠物喂食器的型号之一
  - CertificateofCompliance — [concept] 合规证书，证明产品符合特定法规或标准。
  - PETOOL — [product] 产品品牌名称。
  - IECstandards — [jargon] 国际电工委员会制定的标准，用于测试和评估产品。
  - RoHS — [concept] aliases=RoHS指令 限制有害物质指令，欧盟关于电子电气产品中特定有害物质限制的法规
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型

---BEGIN DOCUMENT---
# ROHS 证书 - concise document brief
This is a Certificate of Compliance (No. HUT2012625-1R) issued on May 22, 2021, for smart pet feeder models P9-1, 9-2, 9-3, P03, P9--1, PT03V under trademark petool, manufactured by Dongguan Eursin Pet Electionic Technology Co., Ltd., confirming compliance with the RoHS Directive 2011/65/EU and its amendment 2015/863/EU, tested according to specified IEC standards.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.