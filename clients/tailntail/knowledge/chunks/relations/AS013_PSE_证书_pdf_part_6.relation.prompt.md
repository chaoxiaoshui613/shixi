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

Document: AS013 PSE 证书.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - PSE证书 — [product] aliases=DENANStatementofConformityAssessment,PSEMark,PSEマーク,適合性同等検査合格書 日本电气用品安全法（DENAN）下的符合性评估证书，证明产品符合日本电气用品安全要求。
  - DENAN — [acronym] aliases=DENANLaw,ElectricalApplianceandMaterialSafetyLaw,電気用品安全法 日本《电气用品安全法》的英文缩写，规范电气产品的安全标准。
  - StatementofConformityAssessment — [concept] aliases=適合性同等検查合格書 符合性评估声明，用于证明产品符合特定安全法规的正式文件。
  - 技術基準 — [concept] aliases=TechnicalRequirements 电气用品安全法规定的技术标准
  - 型式の区分 — [concept] aliases=TypeClassification 电气产品的型式分类，用于认证范围界定
  - 製品認証課 — [concept] 负责产品认证的部门
  - 合格書番号 — [concept] aliases=StatementNo 证书编号
  - 発行年月日 — [concept] aliases=IssueDate 证书发行日期
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
上文：aw for the Electrical Products in the sare Type Classification by the Applicant.
この適合性同等検査合格書は、提出された試験用の電気用品に関して評価を行った上で交付したものであり、同一の型式の区分にある電気用品について電気用品安全法第8条第1項に規定する技術基準適合確認の義務を履行したことを示すものではありません。
This DENAN Statement of Conformity Assessmnent is valid only for the attached scope of Type Classification or for combinations of the Type Classification.
この適合性同等検査合格書は、別紙に記載されている型式の区分の範囲内及び区分の組み合わせについてのみ有効です。
株式会社UL Japan
516-0021 三重県伊勢市朝熊町4383番326
製品認証課與野滋S10Shigeru Yono合格書番号/Statement No.
TKY061119-AC 19 11 006
発行年月日/Issue Date
2019/11/06(年/月/日)
添付1/Attachment 1
型式の区分/Type Classification
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.