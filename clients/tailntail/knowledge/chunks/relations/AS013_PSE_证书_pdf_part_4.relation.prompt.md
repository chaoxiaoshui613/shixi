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

Document: AS013 PSE 证书.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - DENAN — [acronym] aliases=DENANLaw,ElectricalApplianceandMaterialSafetyLaw,電気用品安全法 日本《电气用品安全法》的英文缩写，规范电气产品的安全标准。
  - StatementofConformityAssessment — [concept] aliases=適合性同等検查合格書 符合性评估声明，用于证明产品符合特定安全法规的正式文件。
  - DENANTechnicalRequirements — [concept] aliases=電気用品の技術基準 日本电气用品安全法下的技术基准，规定产品必须满足的安全和性能要求。
  - EnforcementRegulationsAppendix4 — [concept] aliases=電気用品安全法施行規則別表第四 日本电气用品安全法施行规则附录四，列出具体的技术要求。
  - ConformityAssessmentBody — [concept] aliases=検查機関,検査機関,適合性評価機関 负责执行产品符合性评估的机构，如UL Japan。
  - 特定電気用品 — [concept] aliases=SpecifiedProducts 日本经济产业省指定的特定电气用品类别
  - 技術基準 — [concept] aliases=TechnicalRequirements 电气用品安全法规定的技术标准
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Factory — [concept] 工厂字段标签。
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978

---BEGIN DOCUMENT---
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
上文：al Requirements & Enforcement Regulations Appendix 4 
電気用品の技術基準及び電気用品安全法施行規則別表第四
Representative sample(s) of the Specified Product(s) (as defined by the Japan's Ministry of Economy, Trade andIndustry) and the factory have been found to comply with Technical Requirements stipulated in Paragraph 1 ofArticle 8 of the Electrical Appliance and Material Safety Law and the requirerents stipulated by the MinisterialOrdinance in Paragraph 2 of Article 9 of the Law (limited to inspections relating to Item 2 of Paragraph 1 ofArticle 9 of the Law) by the Conformity Assessment Body as listed below: 特定電気用品(経済産業省の定めたもの）の供試品及び工場が電気用品安全法第8条第1項に規定する技術基準及び同法第9条第2項の経済産業省令で定める基準(法第9条第1項第2号に係る検査に係るものに限る)に適合していることを下記の検査機関が確認しました。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.