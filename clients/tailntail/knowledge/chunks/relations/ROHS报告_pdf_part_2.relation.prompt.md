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

Document: ROHS报告.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - P9-K-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-K-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03K — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-V-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03V — [product] 附加型号，智能宠物喂食器的其他型号
  - PETOOL — [product] 被测设备的商标名称。
  - Address — [concept] 地址
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Pol — [concept] 极性字段，表示测试极性
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - PolybrominatedbiphenyIsPBBS — [concept] aliases=PBBS,PBBs,PolybrominatedBiphenyls 多溴联苯，RoHS检测的有害物质之一
  - PolybrominateddiphenylethersPBDEs — [concept] aliases=PBDEs,PolybrominatedDiphenylEthers 多溴二苯醚，RoHS检测的有害物质之一
  - bis2-ethylhexylphthalateDEHP — [concept] aliases=DEHP,Di2-ethylhexylphthalate 邻苯二甲酸二(2-乙基己基)酯，一种增塑剂，RoHS限制物质之一
  - ButylbenzylphthalateBBP — [concept] aliases=BBP,Benzylbutylphthalate 邻苯二甲酸丁苄酯，一种增塑剂，RoHS限制物质之一
  - DibutylphthalateDBP — [concept] aliases=DBP,Dibutylphthalate 邻苯二甲酸二丁酯，一种增塑剂，RoHS限制物质之一
  - diisobutylphthalateDIBP — [concept] aliases=DIBP,Diisobutylphthalate 邻苯二甲酸二异丁酯，一种增塑剂，RoHS限制物质之一
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - RoHS — [acronym] aliases=RestrictionofHazardousSubstances 关于限制在电子电气设备中使用某些有害物质的指令，一种国际产品认证类型
  - LeadPb — [concept] aliases=Pb 铅，一种重金属元素，RoHS限制物质之一
  - ISO — [acronym] 国际标准化组织认证，公司通过该认证
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## Report on the submitted samples said to be:
Sample Name smart pet feeder
Trade Mark petool
Style/ Item No. P9-K-1,P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Manufacturer Dongguan Eursin Pet Electionic Technology Co.,Ltd. Address UT Room 301 building 3,No.2 qingshuiao Road, Wanjiang
Sample Receiving Date：May 22, 2021
Testing Period May 22, 2021 \~ May 22, 2021
Results Please refer to next page(s).
Based on the performed tests on submitted sample(s), the results of Lead, Mercury, Cadmium, Hexavalent chromium, Polybrominated biphenyIs(PBBS), Polybrominated diphenyl ethers(PBDEs) and phthalates Conclusion such as bis(2-ethylhexyl) phthalate(DEHP), Butyl benzyl phthalate(BBP), Dibutyl phthalate(DBP), and diisobutyl phthalate(DIBP) comply with the limits as set by ROHS Directive (EU)2015/863 amending Annex Il to Directive 2011/65/EU.
Written By: oryo n
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.