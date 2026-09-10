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

Document: FCC报告.pdf [part 4]

Known glossary terms (reference these as subjects):
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - LineImpedanceStabilityNetwork — [concept] aliases=ImpedanceStabilizationNetwork,L.I.S.N,lineimpedancestabilizationnetwork 线路阻抗稳定网络，用于在传导发射测量中提供稳定的阻抗和隔离电源噪声
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Neutral — [concept] 中性线测试模式，表示在中性线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - Pol — [concept] 极性字段，表示测试极性
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - WN — [concept] 测试配置标识
  - Humidity — [concept] 湿度，测试环境参数之一
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - bandwidth — [concept] 带宽，测试接收机的设置参数
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Comment — [concept] 备注，指测试记录中的注释字段
  - Phase — [concept] 相位测试模式，表示在相线上进行测量
  - Level — [concept] 电平字段，表示测量电平值
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Over — [concept] 超限值，指测量值与限值的差值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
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
  - 41.06:10.1649.02 — [contact] aliases=41.06 公开联系方式：41.06=10.16 49.02
  - 45.06:49.80-4.74 — [contact] aliases=45.06 公开联系方式：45.06=49.80 -4.74
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 3.1.3.Test Standard
表格：H Frequency(MHz) Limit (dBμV) Quasi-peak Level Average Level 0.15 ～ 0.50 66.0~56.0* 56.0~46.0* 0.50 ～ 5.00 56.0 46.0 5.00 ～ 30.00 60.0 50.0 NOTE1-The lower limit shall apply at the transition frequencies. HUTNOTE2-The limit decreases linearly with the logarithm of thefrequency in the range 0.15MHz to 0.50MHz.
表格1：
列包括：H Frequency(MHz)、Limit (dBμV)。
H Frequency(MHz)为Quasi-peak Level；Limit (dBμV)为Average Level。
H Frequency(MHz)为0.15；Limit (dBμV)为～；第3列为0.50；第4列为66.0~56.0*；第5列为56.0~46.0*。
H Frequency(MHz)为0.50；Limit (dBμV)为～；第3列为5.00；第4列为56.0；第5列为46.0。
H Frequency(MHz)为5.00；Limit (dBμV)为～；第3列为30.00；第4列为60.0；第5列为50.0。
H Frequency(MHz)为NOTE1-The lower limit shall apply at the transition frequencies. HUTNOTE2-The limit decreases linearly with the logarithm of thefrequency in the range 0.15MHz to 0.50MHz.。
## 3.1.4.EUT Configuration on Test
The following equipments are installed on Power Line Conducted Emission Measurement to meet the commission requirement and operating regulations in a manner, which tends to maximize its emission characteristics in a normal application.
## 3.1.5.Operating Condition of EUT
3.1.5.1. Setup the EUT as shown on Section 3.1.2
3.1.5.2.Turn on the power of all equipments.
3.1.5.3.Let the EUT work in measuring Mode 1 and measure it.
## 3.1.6.Test Procedure
The EUT system is connected to the power mains through a line impedance stabilization network (L.I.S.N.). This provides 50ohm coupling impedance for the EUT system. Please refer the block diagram of the test setup and photographs. Both sides of AC line are checked to find out the maximum conducted emission. In order to find the maximum emission levels, the relative positions of equipment and all of the interface cables shall be changed according to FCC/ANSI C63.4-2014 on Conducted Emission Measurement.
The bandwidth of the test receiver is set at 9kHz.
The frequency range from 150kHz to 30MHz is investigated
## PASS.
The test result please refer to the next page.
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions Pol 23.2℃, 67.2% RH Test Engineer kelly chen 30 100.0 90 80 70 Line 30.000 23.2 60 50 FCC PART 15B(QP) 40 20 10 Level 43.94 0.0 0.150 (MHz) Phase: Site LAB Limit: FCC PART 15B(QP) Humidity: 67.2 % Note: Reading Correct No. Mk. Freq Measure Factor ment Limit Over dB dBuV dBu∨ dB Detector Comment MHz 0.1724 1 10.02 53.96 2 0.1768 37.72 10.02 47.74 35.71 10.15 45.86 3 0.2894 10.15 51.21 AVG QP 4 0.2940 41.06 10.16 49.02 59.92 -10.90 5 0.3119 6 0.3165 34.90 10.16 41.58 10.17 45.06 49.80 -4.74 AVG 7 0.3480 8 0.3524 34.80 10.17 51.75 59.01 -7.26 QP 9 0.4829 10 0.4874 10.19 44.19 56.29 10.19 38.82 46.21 QP 34.00 28.63 11 0.7258 33.71 10.29 10.30 12 0.7439 26.58 Test Model Environmental Conditions Pol Test Mode Mode 1 23.2℃, 67.2% RH Neutral Test Engineer kelly chen 60 隔系 50 40 30 20 10 0.0 0.150 Site LAB Limit: FCC PART 15B(QP) Note: Reading Correct Measure- No. Mk. Freq. Level Factor ment MHz dB dBuV 0.1500 48.08 9.99 1 58.07 2 0.1500 40.89 9.99 50.88 3 0.2670 35.36 10.11 45.47 100.0 90 80 70
表格1：
列包括：Test Model、P9-K-1、Test Mode、Mode 1。
Test Model为Environmental Conditions Pol；Test Mode为23.2℃, 67.2% RH；Mode 1为Test Engineer；第5列为kelly chen。
Test Model为30；P9-K-1为100.0 90 80 70；第5列为Line；第12列为30.000 23.2。
Test Model为60 50；第11列为FCC PART 15B(QP)。
Test Model为40。
Test Model为20 10。
Test Model为Level 43.94；P9-K-1为0.0 0.150；Test Mode为(MHz) Phase:。
Test Model为Site LAB。
Test Model为Limit: FCC PART 15B(QP)；P9-K-1为Humidity: 67.2 %。
Test Model为Note: Reading Correct。
Test Model为No. Mk. Freq；P9-K-1为Measure Factor ment Limit Over dB dBuV dBu∨ dB Detector；Test Mode为Comment。
Test Model为MHz 0.1724 1；P9-K-1为10.02 53.96。
Test Model为2 0.1768；P9-K-1为37.72 10.02 47.74 35.71 10.15 45.86。
Test Model为3 0.2894；P9-K-1为10.15 51.21；Test Mode为AVG QP。
Test Model为4 0.2940；P9-K-1为41.06；Test Mode为10.16 49.02；Mode 1为59.92 -10.90。
Test Model为5 0.3119 6 0.3165；P9-K-1为34.90 10.16 41.58 10.17；Test Mode为45.06；Mode 1为49.80 -4.74 AVG。
Test Model为7 0.3480 8 0.3524；P9-K-1为34.80 10.17；Test Mode为51.75 59.01；Mode 1为-7.26 QP。
Test Model为9 0.4829 10 0.4874；P9-K-1为10.19 44.19 56.29 10.19 38.82 46.21；Test Mode为QP。
Test Model为34.00 28.63 11 0.7258 33.71 10.29 10.30。
Test Model为12；P9-K-1为0.7439 26.58。
Test Model为Test Model Environmental Conditions Pol；第5列为Test Mode；第6列为Mode 1。
Test Model为23.2℃, 67.2% RH Neutral；Test Mode为Test Engineer；Mode 1为kelly chen。
Test Model为60 隔系 50 40 30 20 10 0.0 0.150 Site LAB Limit: FCC PART 15B(QP) Note: Reading Correct Measure- No. Mk. Freq. Level Factor ment MHz dB dBuV 0.1500 48.08 9.99 1 58.07 2 0.1500 40.89 9.99 50.88 3 0.2670 35.36 10.11 45.47；P9-K-1为100.0。
Test Model为90。
Test Model为80。
Test Model为70。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.