You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: ROHS报告.pdf [part 2]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - PolybrominatedbiphenyIsPBBS — [concept] aliases=PBBS,PBBs,PolybrominatedBiphenyls 多溴联苯，RoHS检测的有害物质之一
  - PolybrominateddiphenylethersPBDEs — [concept] aliases=PBDEs,PolybrominatedDiphenylEthers 多溴二苯醚，RoHS检测的有害物质之一
  - bis2-ethylhexylphthalateDEHP — [concept] aliases=DEHP,Di2-ethylhexylphthalate 邻苯二甲酸二(2-乙基己基)酯，一种增塑剂，RoHS限制物质之一
  - ButylbenzylphthalateBBP — [concept] aliases=BBP,Benzylbutylphthalate 邻苯二甲酸丁苄酯，一种增塑剂，RoHS限制物质之一
  - DibutylphthalateDBP — [concept] aliases=DBP,Dibutylphthalate 邻苯二甲酸二丁酯，一种增塑剂，RoHS限制物质之一
  - diisobutylphthalateDIBP — [concept] aliases=DIBP,Diisobutylphthalate 邻苯二甲酸二异丁酯，一种增塑剂，RoHS限制物质之一
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - RoHS — [acronym] aliases=RestrictionofHazardousSubstances 关于限制在电子电气设备中使用某些有害物质的指令，一种国际产品认证类型
  - LeadPb — [concept] aliases=Pb 铅，一种重金属元素，RoHS限制物质之一
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - MercuryHg — [concept] aliases=Hg 汞，一种重金属元素，RoHS限制物质之一
  - N.D — [acronym] aliases=Notdetected 未检出（Not Detected）的缩写
  - MDL — [acronym] aliases=MethodDetectionLimit 方法检测限，检测方法能检出的最低浓度
  - MG/KG — [concept] 毫克每千克，浓度单位，与ppm等价
  - N.A — [acronym] aliases=NotAnalyzed 未分析，表示该项目未进行检测
  - Negative — [concept] 阴性，表示六价铬提取浓度低于检测限
  - Testitems — [concept] 测试项目，指检测的各类有害物质项目
  - Disclaimer — [concept] 免责声明，声明责任归属的条款
  - Unit — [concept] 测试项目的单位标识
  - PPM — [concept] 百万分率，浓度单位
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 2. TEST DATA SUMMARY
表格：Testitems Lead(Pb) Cadmium(Cd) Mercury(Hg) HexavalentChromiumCr(VI) PBBs PBDEs BBP DBP DEHP DIBP Unit ppm ppm ppm ppm ppm ppm ppm ppm ppm ppm 1 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 2 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 3 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 4 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 5 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 6 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 7 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 8 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. 9 N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D. N.D.
Note:
(1) N.D. = Not detected (<MDL) (2) ppm = mg/kg (3) N.A. = Not Analyzed
(4) Negative = the concentration of Hexavalent Chromium extracted from 50cm2 sample is less than the detection limit.
Remark: Lead in electronic components, which are exempted from (RoHS) the requirements. Disclaimer:
The integration report is not equivalent to the test report.
HUTdoes not shoulder responsibility for the authenticity of all the test data listed in integration report, which are submitted by the applicants.
The applicants are responsible for all legal obligation caused by the inaccuracy and invalidity of the original report. If this disclaimer contradicts any other terms and conditions of HUT, this disclaimer will prevail. T
表格1：
列包括：Testitems、Lead(Pb)、Cadmium(Cd)、Mercury(Hg)、HexavalentChromiumCr(VI)、PBBs、PBDEs、BBP、DBP、DEHP、DIBP。
Testitems为Unit；Lead(Pb)为ppm；Cadmium(Cd)为ppm；Mercury(Hg)为ppm；HexavalentChromiumCr(VI)为ppm；PBBs为ppm；PBDEs为ppm；BBP为ppm；DBP为ppm；DEHP为ppm；DIBP为ppm。
Testitems为1；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为2；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为3；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为4；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为5；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为6；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为7；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为8；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为9；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
## 3. PHOTOGRAPHS OF TEST SAMPLE
Page 4 of 4
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.