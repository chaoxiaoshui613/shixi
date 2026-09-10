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

Document: CE报告.pdf [part 8]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - LineImpedanceStabilityNetwork — [concept] aliases=ImpedanceStabilizationNetwork,L.I.S.N,lineimpedancestabilizationnetwork 线路阻抗稳定网络，用于在传导发射测量中提供稳定的阻抗和隔离电源噪声
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Tools — [concept] 工具类设备，作为电磁兼容测试中的设备类别
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Margin — [concept] 测量结果与限值之间的差值，单位为dB
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HFrequencyMHz — [concept] aliases=FREQUENCYMHz 测试报告中的频率列标签，单位为MHz
  - bandwidth — [concept] 带宽，测试接收机的设置参数
  - Level — [concept] 电平字段，表示测量电平值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 4.1.4. Operating Condition of EUT
4.1.4.1. Setup the EUT as shown on Section 4.1.1.
4.1.4.2.Turn on the power of all equipments.
4.1.4.3.Let the EUT work in measuring Mode 1 and measure it.
## 4.1.5. Test Procedure
The EUT is put on the plane 0.8m high above the ground by insulating support and connected to the AC mains through a Line Impedance Stability Network (L.I.S.N). This provided a 50ohm coupling impedance for the tested equipments. Both sides of AC line are investigated to find out the maximum conducted emission according to the EN 55014-1 regulations during conducted emission measurement.
The bandwidth of the field strength meter is set at 9kHz.
The frequency range from 150kHz to 30MHz is investigated. The scanning waveform please refer to the next page. H 1
## 4.1.6. Test Results
PASS.
Refer to attached Annex A.1
# 4.2. Disturbance Power Measurement
4.2.1. Block Diagram of Test Setup
Test Receiver
## 4.2.2. Test Standard
EN 55014-1: 2017
## 4.2.3. Disturbance Power Limits
All emanations from devices or system including any network of conductors and apparatus connected there to, shall not exceed the level of field strengths specified below:
表格：FrequencyMHz Limits dB(pW) Quasi-peak Value Average Value 30~300 45 Increasing Linearlywith Frequency to 55 35 Increasing Linearlywith Frequency to 45
表格：Household andsimilar appliances Tools 1 2 3 4 5 6 7 8 9 Frequency range Rated motor powernot exceeding 700W Rated motor powerabove 700 W andnot exceeding 1000W Rated motor powerabove 1000 W (MHz) dB (pW)Quasi-peak dB (pW)Average dB (pW)Quasi-peak dB(pW)Average dB (pW)Quasi-peak dB(pW)Average dB (pW)Quasi-peak dB(pW)Average Increasing linearly with the frequency from: 200 to300 0 to 10dB 0 to 10 dB 0 to 10 dB 0 to 10 dB NOTE 1 This table only applies if specified in 4.1.2.3.2.NOTE 2 The measured result at a particular frequency shall be less than the relevant limit minus thecorresponding margin (at that frequency).
表格1：
列包括：FrequencyMHz、Limits dB(pW)。
FrequencyMHz为Quasi-peak Value；Limits dB(pW)为Average Value。
FrequencyMHz为30~300；Limits dB(pW)为45 Increasing Linearlywith Frequency to 55；第3列为35 Increasing Linearlywith Frequency to 45。
表格2：
列包括：Household andsimilar appliances、Tools。
Household andsimilar appliances为1；Tools为2；第3列为3；第4列为4；第5列为5；第6列为6；第7列为7；第8列为8；第9列为9。
Household andsimilar appliances为Frequency range；第4列为Rated motor powernot exceeding 700W；第5列为Rated motor powerabove 700 W andnot exceeding 1000W；第6列为Rated motor powerabove 1000 W。
Household andsimilar appliances为(MHz)；Tools为dB (pW)Quasi-peak；第3列为dB (pW)Average；第4列为dB (pW)Quasi-peak；第5列为dB(pW)Average；第6列为dB (pW)Quasi-peak；第7列为dB(pW)Average；第8列为dB (pW)Quasi-peak；第9列为dB(pW)Average。
Household andsimilar appliances为Increasing linearly with the frequency from:。
Household andsimilar appliances为200 to300；Tools为0 to 10dB；第4列为0 to 10 dB；第6列为0 to 10 dB；第8列为0 to 10 dB。
Household andsimilar appliances为NOTE 1 This table only applies if specified in 4.1.2.3.2.NOTE 2 The measured result at a particular frequency shall be less than the relevant limit minus thecorresponding margin (at that frequency).。
## 4.2.4. EUT Configuration on Test
The EN 55014-1 Regulations test method must be used to find the maximum emission during radiated emission measurement. The configuration of the EUT is the same as used in conducted emission measurement.
## 4.2.5. Operating Condition of EUT
Same as conducted emission measurement, which is listed in Section 4.1.1 except the test set up replaced as Section 4.2.1.
## 4.2.6. Test Procedure
The EUT is placed on the plane 0.8m high above the ground by insulating support and away from other metallic surface at least 0.4m. It is connected to the power mains through an extension cord of 6m min. The absorber clamp clamps the cord and moves from the far end to the EUT to measure the disturbing energy emitted from the cord.
The bandwidth of the field strength meter is set at 120kHz. 
All the test results are listed in Section 4.2.7.
## 4.2.7. Test Results
PASS.
Refer to attached Annex A.2
# 4.3. Harmonic Current Emission Measurement
4.3.1. Block Diagram of Test Setup
4.3.2. Test Standard
EN IEC 61000-3-2: 2019, Class A
4.3.3. Operation Condition of EUT
Same as Section 4.1.4 except the test setup replaced as Section 4.3.1.
4.3.4. Test Results
Pass.
Refer to attached Annex A.3
# 4.4. Voltage Fluctuation And Flicker Measurement
4.4.1. Block Diagram of Test Setup
4.4.2. Test Standard
EN 61000-3-3: 2013+A1: 2019
## 4.4.3. Operation Condition of EUT
4.4.3.1. Setup the EUT as shown Section 4.4.1.
4.4.3.2.Turn on the power of all equipments.
4.4.3.3.Let EUT work in test mode (On/Off) and measure it.
## 4.4.4. Test Results
PASS.
Refer to attached Annex A.4
## 4.5.2. Test Standard
EN 55014-2: 2015(EN 61000-4-2: 2009, Severity Level: 3 / Air Discharge: ±8KV; Level: 2 / Contact Discharge: ±4KV)
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.