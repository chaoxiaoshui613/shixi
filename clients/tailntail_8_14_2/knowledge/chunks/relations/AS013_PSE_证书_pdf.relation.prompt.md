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

Document: AS013 PSE 证书.pdf

Known glossary terms (extract relations ONLY between these):
  - DENANStatementofConformityAssessment — [concept] 日本电气用品安全法下的符合性声明评估
  - ULJapan — [product] UL日本认证机构
  - DCPowerSupplyUnit — [product] 直流电源供应单元
  - Japaneseelectricalappliancesafetystandards — [concept] 日本电气用品安全标准
  - sDoC — [acronym] aliases=SuppliersDeclarationofConformity 供应商符合性声明，一种FCC认证方式
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型
  - PSE — [acronym] aliases=PSEcertificate,PSE证书 日本电气用品安全认证，一种国际认证类型

---BEGIN DOCUMENT---
# AS013 PSE 证书 - concise document brief
This document is a DENAN Statement of Conformity Assessment (PSE certificate) issued by UL Japan for a DC Power Supply Unit manufactured by Shenzhen Andsmps Electronic Technology Co., Ltd., confirming compliance with Japanese electrical appliance safety standards.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.