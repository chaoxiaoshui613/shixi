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

Document: ROHS报告.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - dB — [acronym] 分贝，增益或衰减单位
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
  - LeadPb — [concept] aliases=Pb 铅，一种重金属元素，RoHS限制物质之一
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - MercuryHg — [concept] aliases=Hg 汞，一种重金属元素，RoHS限制物质之一
  - N.D — [acronym] aliases=Notdetected 未检出（Not Detected）的缩写
  - Testitems — [concept] 测试项目，指检测的各类有害物质项目
  - Disclaimer — [concept] 免责声明，声明责任归属的条款
  - Unit — [concept] 测试项目的单位标识
  - PPM — [concept] 百万分率，浓度单位
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 2. TEST DATA SUMMARY
上文：ntradicts any other terms and conditions of HUT, this disclaimer will prevail. T
表格1：
列包括：Testitems、Lead(Pb)、Cadmium(Cd)、Mercury(Hg)、HexavalentChromiumCr(VI)、PBBs、PBDEs、BBP、DBP、DEHP、DIBP。
Testitems为Unit；Lead(Pb)为ppm；Cadmium(Cd)为ppm；Mercury(Hg)为ppm；HexavalentChromiumCr(VI)为ppm；PBBs为ppm；PBDEs为ppm；BBP为ppm；DBP为ppm；DEHP为ppm；DIBP为ppm。
Testitems为1；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为2；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为3；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为4；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.