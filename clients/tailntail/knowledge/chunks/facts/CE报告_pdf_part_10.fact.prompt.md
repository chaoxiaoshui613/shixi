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

Document: CE报告.pdf [part 10]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Positive — [concept] 测试结果为阳性（通过）
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - MHz — [concept] 兆赫兹，频率单位
  - Duration — [concept] 持续时间，指电压暂降或中断的时长
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Pol — [concept] 极性字段，表示测试极性
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Polarity — [concept] 极性，测试记录中的字段标签
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Phase — [concept] 相位测试模式，表示在相线上进行测量
  - Level — [concept] 电平字段，表示测量电平值
  - 3m — [concept] 3米，测试距离
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - Negative — [concept] 阴性，表示六价铬提取浓度低于检测限
  - Unit — [concept] 测试项目的单位标识
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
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
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 4.8.3.1.Severity level
表格：Severity Level Open-Circuit Test Voltage(KV) 1 0.5 2 1.0 3 2.0 4 4.0 X Special
表格1：
列包括：Severity Level、Open-Circuit Test Voltage(KV)。
Severity Level为1；Open-Circuit Test Voltage(KV)为0.5。
Severity Level为2；Open-Circuit Test Voltage(KV)为1.0。
Severity Level为3；Open-Circuit Test Voltage(KV)为2.0。
Severity Level为4；Open-Circuit Test Voltage(KV)为4.0。
Severity Level为X；Open-Circuit Test Voltage(KV)为Special。
## 4.7.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.7.1.
## 4.7.5. Operating Condition of EUT
4.7.5.1. Setup the EUT as shown in Section 4.7.1. 
4.7.5.2.Turn on the power of all equipments. HUT 
4.7.5.3.Let the EUT work in test Mode 1 and measure it.
## 4.7.6. Test Procedure
4.7.6.1. Set up the EUT and test generator as shown on Section 4.7.1. 
4.7.6.2.For line to line coupling mode, provide a 1.0 KV 1.2/50us voltage surge (at open-circuit condition) and 8/20us current surge to EUT selected points. 4.7.6.3. At least 5 positive and 5 negative (polarity) tests with a maximum 1/min repetition rate are conducted during test HUT H 4.7.6.4.Different phase angles are done individually. 
4.7.6.5.Record the EUT operating situation during compliance test and decide the EUT immunity criterion for above each test.
## 4.7.7. Test Results
PASS.
Refer to attached Annex A.7
# 4.8. Injected Currents Susceptibility Test
4.8.1. Block Diagram of Test Setup
## 4.8.2. Test Standard
EN 55014-2: 2015(EN 61000-4-6: 2014, Severity Level: 3V (rms), (0.15MHz \~ 230MHz))
## 4.8.3. Severity Levels and Performance Criterion
表格：Level Field Strength (V) 1 1 2 3 3 10 X Special
表格1：
列包括：Level、Field Strength (V)。
Level为1；Field Strength (V)为1。
Level为2；Field Strength (V)为3。
Level为3；Field Strength (V)为10。
Level为X；Field Strength (V)为Special。
## 4.8.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.8.1.
## 4.8.5. Operating Condition of EUT
4.8.5.1. Setup the EUT as shown in Section 4.8.1.
4.8.5.2.Turn on the power of all equipments.
4.8.5.3.Let the EUT work in test Mode 1 and measure it.
## 4.8.6. Test Procedure
4.8.6.1. Set up the EUT, CDN and test generators as shown on Section 4.8.1.
4.8.6.2.Let the EUT work in test mode and measure it.
4.8.6.3. The EUT are placed on an insulating support 0.1m high above a ground reference plane. CDN (coupling and decoupling device) is placed on the ground plane about 0.3m from EUT. Cables between CDN and EUT are as short as possible, and their height above the ground reference plane shall be between 30 and 50 mm (where possible).
4.8.6.4. The disturbance signal described below is injected to EUT through CDN. 4.8.6.5. The EUT operates within its operational mode(s) under intended climatic conditions after power on.
4.8.6.6. The frequency range is swept from 150kHz to 230MHz using 3V signal level, and with the disturbance signal 80% amplitude modulated with a 1kHz sine wave.
4.8.6.7. The rate of sweep shall not exceed 1.5\*10-3 decades/s. Where the frequency is swept incrementally, the step size shall not exceed 1% of the start and thereafter 1% of the preceding frequency value.
4.8.6.8. Recording the EUT operating situation during compliance testing and decide the EUT immunity criterion.
## 4.8.7. Test Results
PASS.
Refer to attached Annex A.8
4.9. Voltage Dips And Interruptions Test
4.9.1. Block Diagram of Test Setup
## 4.9.2. Test Standard
EN 55014-2: 2015 (EN 61000-4-11: 2004+A1： 2017)
## 4.9.3.1.Severity level
表格：Test Level(%Uτ) Voltage dip andshort interruptions(%Uτ) Duration(in period) 0 100 0.5 0.6 40 60 10 12 70 30 25 60
表格1：
列包括：Test Level(%Uτ)、Voltage dip andshort interruptions(%Uτ)、Duration(in period)。
Test Level(%Uτ)为0；Voltage dip andshort interruptions(%Uτ)为100；Duration(in period)为0.5；第4列为0.6。
Test Level(%Uτ)为40；Voltage dip andshort interruptions(%Uτ)为60；Duration(in period)为10；第4列为12。
Test Level(%Uτ)为70；Voltage dip andshort interruptions(%Uτ)为30；Duration(in period)为25；第4列为60。
## 4.9.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.9.1.
## 4.9.5. Operating Condition of EUT
4.9.5.1. Setup the EUT as shown in Section 4.9.1.
4.9.5.2.Turn on the power of all equipments.
4.9.5.3.Let the EUT work in test Mode 1 and measure it.
## 4.9.6. Test Procedure
4.9.6.1. Set up the EUT and test generator as shown on Section 4.9.1. 4.9.6.2. The interruptions is introduced at selected phase angles with specified duration. H
4.9.6.3. Record any degradation of performance.
4.9.7. Test Results
PASS.
Refer to attached Annex A.9
## ANNEX A
(Emission and Immunity test results)
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.