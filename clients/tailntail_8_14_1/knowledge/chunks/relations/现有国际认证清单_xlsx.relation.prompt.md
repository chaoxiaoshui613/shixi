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

Document: 现有国际认证清单.xlsx

Known glossary terms (extract relations ONLY between these):
  - RoHS — [concept] aliases=RoHS指令 限制有害物质指令，欧盟关于电子电气产品中特定有害物质限制的法规
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际认证类型
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型
  - UKCA — [acronym] 英国合格评定标志，一种国际认证类型
  - PSE — [acronym] aliases=PSEcertificate,PSE证书 日本电气用品安全认证，一种国际认证类型
  - Reach — [concept] 欧盟化学品注册、评估、许可和限制法规认证，一种国际认证类型
  - WEEE — [acronym] 欧盟废弃电子电气设备指令认证，一种国际认证类型

---BEGIN DOCUMENT---
（文档开头）
表格：证书类型 
是否支持 
FCC 
已支持 
CE 
已支持 
UKCA 
已支持 
RoHS 
已支持 
PSE 
已支持 
Reach 
可支持 
WEEE 
可支持
表格1：
列包括：证书类型、是否支持。
证书类型为FCC；是否支持为已支持。
证书类型为CE；是否支持为已支持。
证书类型为UKCA；是否支持为已支持。
证书类型为RoHS；是否支持为已支持。
证书类型为PSE；是否支持为已支持。
证书类型为Reach；是否支持为可支持。
证书类型为WEEE；是否支持为可支持。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.