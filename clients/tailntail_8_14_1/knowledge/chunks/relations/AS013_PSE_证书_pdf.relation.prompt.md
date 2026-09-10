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

Document: AS013 PSE 证书.pdf

Known glossary terms (extract relations ONLY between these):
  - DENANStatementofConformityAssessment — [concept] aliases=DENAN符合性声明评估 日本电气用品安全法规定的符合性声明评估
  - ULJapan — [product] 日本UL认证机构，负责产品安全认证
  - DCPowerSupplyUnit — [concept] aliases=直流电源单元 直流电源供应单元，一种电源设备
  - Japaneseelectricalappliancesafetystandards — [concept] aliases=日本电气用品安全标准 日本电气用品安全标准，规范电器产品安全要求
  - sDoC — [acronym] aliases=SuppliersDeclarationofConformity 供应商符合性声明
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型
  - PSE — [acronym] aliases=PSEcertificate,PSE证书 日本电气用品安全认证，一种国际认证类型

---BEGIN DOCUMENT---
# AS013 PSE 证书 - concise document brief
This document is a DENAN Statement of Conformity Assessment (PSE certificate) issued by UL Japan for a DC Power Supply Unit manufactured by Shenzhen Andsmps Electronic Technology Co., Ltd., confirming compliance with Japanese electrical appliance safety standards.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.