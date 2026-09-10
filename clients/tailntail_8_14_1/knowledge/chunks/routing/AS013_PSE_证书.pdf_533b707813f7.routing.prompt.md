You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: AS013 PSE 证书.pdf
Document title: AS013 PSE 证书
Headings:
- DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書

---BEGIN CONTENT SAMPLE---
[Page: 1]
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
合格書番号/Statement No.発行年月日/ssue Date有効年月日/Expiration Date改版年月日/Revise date
試験報告書番号/Test Report No.客先/Representative
申請者/Applicant
製造工場/Factory
電気用品名/Product Name型式の区分/Type classification適用試験規格/Standards Used
適合性検查の方法/ConformityAssessment Methods
PSEマークIPSE Mark
UL Japan
検查機関/Conformity Assessment
Body 発行者/lssued by
TKY061119-AC 19 11 006 2019/11/06(年/月/日) 2024/10/05(年/月/日) 非該当/N/A
4789195273.1 issued on 2019/10/30 
Shenzhen Xin YiJia Electronics Co Ltd 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. Shenzhen Andsmps Electronic Technology Co., Ltd. 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. Shenzhen Andsmps Electronic Technology Co., Ltd. 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. 
DC Power Supply Unit / 直流電源装置
添付1参照/ Refer to Attachment 1
Interpretation of DENAN Technical Requirements Ministerial Ordinance Appendix 12 / 「電気用品 
の技術上の基準を定める省令の解釈」別表第十二: J62368-1(H30), Interpretation of DENAN 
Technical Requirements Ministerial Ordinance Appendix 12 /「電気用品の技術上の基準を定める 
省令の解釈」別表第十二:J55032(H29) 
DENAN Technical Requirements & Enforcement Regulations Appendix 4 
電気用品の技術基準及び電気用品安全法施行規則別表第四
Representative sample(s) of the Specified Product(s) (as defined by the Japan's Ministry of Economy, Trade andIndustry) and the factory have been found to comply with Technical Requirements stipulated in Paragraph 1 ofArticle 8 of the Electrical Appliance and Material Safety Law and the requirerents stipulated by the MinisterialOrdinance in Paragraph 2 of Article 9 of the Law (limited to inspections relating to Item 2 of Paragraph 1 ofArticle 9 of the Law) by the Conformity Assessment Body as listed below: 特定電気用品(経済産業省の定めたもの）の供試品及び工場が電気用品安全法第8条第1項に規定する技術基準及び同法第9条第2項の経済産業省令で定める基準(法第9条第1項第2号に係る検査に係るものに限る)に適合していることを下記の検査機関が確認しました。
This DENAN Staternent of Conformity Assessment does not indicate acceptability of the product(s) for Listing, Classification or Recognition by UL LLC or any other certifications or marks authorized by UL LLC or its affiliates, Products marked with a PSE Mark and the CAB ID must comply with the DENAN Law / Standards.

[... middle omitted ...]

Factor 要素为交流用端子(AC Terminal)；Classification 区分为ないもの(Without A.C. terminal)。
Factor 要素为直流定格电压(Rated DC Voltage)；Classification 区分为15V以下のもの(15V or less)。
Factor 要素为变压器(Transformer)；Classification 区分为あるもの(With transformer)。
Factor 要素为変圧器の巻線の絶縁の種類(Insulation class of Transformerwinding)；Classification 区分为B種のもの(Class B)。
Factor 要素为直流電圧の調整装置(D.C. voltage adjusting mechanism)；Classification 区分为ないもの(Without adjusting mechanism)。
Factor 要素为回路の保護機構(Circuit protection device)；Classification 区分为あるもの(With circuit protection device)。
Factor 要素为器体スイッチ(Body switch)；Classification 区分为ないもの(Without body switch)。
Factor 要素为器体スイッチの操作の方式(Switching operation of bodyswitch)；Classification 区分为非該当(N/A)。
Factor 要素为器体スイッチの接点の材料(Body switch contact materials)；Classification 区分为非該当(N/A)。
Factor 要素为外郭の材料(Outer case materials)；Classification 区分为合成樹脂のもの(Plastic)。
Factor 要素为用途(Application)；Classification 区分为電池充電用のもの(For battery chargers)その他のもの(Others)。
Factor 要素为電源電線と器体との接続の方式 (Method of attaching powersupply cord)；Classification 区分为接続器利用のもの(Coupling device)。
Factor 要素为二重絶縁 (Double insulation)；Classification 区分为施してあるもの(With double insulation)。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.