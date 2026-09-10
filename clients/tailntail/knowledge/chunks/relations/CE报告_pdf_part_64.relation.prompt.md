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

Document: CE报告.pdf [part 64]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - PerformanceCriteria — [concept] aliases=Performancecriterion 性能判据，用于评估设备在电磁兼容测试中的性能等级
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - Temperature — [concept] 温度，测试环境参数之一
  - Humidity — [concept] 湿度，测试环境参数之一
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Pressure — [concept] 气压，测试环境参数标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - Passed — [concept] 通过，表示测试结果符合要求。
  - Fail — [concept] 失败，表示测试结果不符合要求。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
上文：nology Co.
,Ltd.
EUT smart pet feeder Temperature 22.
5℃ M/N P9-K-1 Humidity 53.
3% Criterion B Pressure 1021mbar Test Mode Mode 1 Test Engineer kelly chen Test Voltage DC Air Discharge Test Points Test Levels Results ±2kV ±4kV ±8kV Passed Fail PerformanceCriterion Front č ė ć ė A B Back ć č ć X □ A B Left ć ė ė ė A B Right X ć ć ć □ A B Top ė ć ć ė □ A B Bottom č ė ė ć □ A B Contact Discharge Test Points Test Levels Results ± 2 kV ±4 kV Passed Fail PerformanceCriterion Front ć ė ė A B Back ć ė č A B Left ć č č □ A B Right ć ć A B Top ć ė A B Bottom ė ć A B Discharge To Horizontal Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė ć □ A B Back X č A B Left ė X □ A B Right ė ć A B Discharge To Vertical Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė X ė A B Back ć X X A B Left ė X X □ A B Right ć č A B
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.