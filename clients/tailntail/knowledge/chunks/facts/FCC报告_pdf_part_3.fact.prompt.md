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

Document: FCC报告.pdf [part 3]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - PETOOL — [product] 被测设备的商标名称。
  - 1A — [concept] 1安培电流额定值
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - ConductedEmission — [concept] 传导发射，指设备通过电源线或信号线传导的电磁骚扰。
  - Expandeduncertainty — [concept] 扩展不确定度，用于表示测量结果的不确定度范围。
  - ExpandeduncertaintyUlab — [concept] aliases=Ulab 实验室扩展不确定度，用于表示实验室测量结果的扩展不确定度。
  - Ucispr — [acronym] CISPR规定的扩展不确定度，用于表示符合CISPR要求的扩展不确定度。
  - ESPI — [product] R&S公司生产的EMI测试接收机型号
  - ENV216 — [product] R&S公司生产的人工电源网络型号
  - MTS-IMP-136 — [product] SCHWARZBECK公司生产的10dB衰减器型号
  - R&S — [acronym] aliases=Rohde&Schwarz 罗德与施瓦茨公司，测试设备制造商
  - SCHWARZBECK — [product] 施瓦茨贝克公司，测试设备制造商
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - EMF — [acronym] 电磁场测试，测量设备产生的电磁场强度
  - AUDIX — [product] EMI测试软件制造商
  - E3 — [product] AUDIX公司EMI测试软件的型号
  - Level — [concept] 电平字段，表示测量电平值
  - MF — [product] 定位控制器制造商
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - ISO — [acronym] 国际标准化组织认证，公司通过该认证
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - ESPI:101840 — [contact] aliases=ESPI 公开联系方式：ESPI=101840
  - ENV216:101288 — [contact] aliases=ENV216 公开联系方式：ENV216=101288
  - 136:261115-001-0032 — [contact] aliases=136 公开联系方式：136=261115-001-0032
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
## TABLE OF CONTENTS
Test Report Description U Page 
1. SUMMARY OF STANDARDS AND RESULTS 
1.1. Description of Standards and Results.... 
2. GENERAL INFORMATION..... 
2.1. Description of Device (EUT) 
2.2. Statement of the Measurement Uncertainty.... 
2.3. Measurement Uncertainty. 
3. TEST RESULTS. 
3.1. POWER LINE CONDUCTED EMISSION MEASUREMENT.. 9 
3.2. Radiated emission Measurement. 12 
4. EXTERNAL AND INTERNAL PHOTOS OF THE EUT.. 16
## 1.1. Description of Standards and Results
The EUT have been tested according to the applicable standards as referenced below.
表格：EMISSION Description of Test Item Standard Limits Results Conducted disturbanceat mains terminals FCC 47 CFR PART 15 Subpart B Class B PASS Radiated disturbance FCC 47 CFR PART 15 Subpart B Class B PASS N/A is an abbreviation for Not Applicable.
表格：Test mode: Mode 1 Working Record
表格1：
列包括：EMISSION。
EMISSION为Description of Test Item；第2列为Standard；第3列为Limits；第4列为Results。
EMISSION为Conducted disturbanceat mains terminals；第2列为FCC 47 CFR PART 15 Subpart B；第3列为Class B；第4列为PASS。
EMISSION为Radiated disturbance；第2列为FCC 47 CFR PART 15 Subpart B；第3列为Class B；第4列为PASS。
EMISSION为N/A is an abbreviation for Not Applicable.。
表格2：
列包括：Test mode:。
Test mode:为Mode 1；第2列为Working；第3列为Record。
## 2.1. Description of Device (EUT)
EUT : smart pet feeder
Trade Mark : petool
Test Model ：P9-K-1
Power Supply : DC 5V, 1A
EUT Clock Frequency:≤15MHz
## 2.2. Statement of the Measurement Uncertainty
The data and results referenced in this document are true and accurate. The reader is cautioned that there may be errors within the calibration limits of the equipment and facilities. The measurement uncertainty was calculated for all measurements listed in this test report acc. To CISPR 16 – 4 “Specification for radio disturbance and immunity measuring apparatus and methods – Part 4: Uncertainty in EMC Measurements" and is documented in the HUT quality system acc. To DIN EN ISO/IEC 17025. Furthermore, component and process variability of devices similar to that tested may result in additional deviation. The manufacturer has the sole responsibility of continued compliance of the device. C 7
## 2.3. Measurement Uncertainty
表格：Test Parameters ExpandedUncertainty(Ulab) ExpandedUncertainty(Ucispr) ConductedEmission Level accuracy(9kHz to 150kHz)(150kHz to 30MHz) ± 2.63 dB± 2.35 dB ± 3.8 dB± 3.4 dB Power Disturbance Level accuracy(30MHz to 300MHz) ±2.90dB ± 4.5 dB ElectromagneticRadiated Emission(3-loop) Level accuracy(9kHz to 30MHz) ± 3.60 dB ± 3.3 dB Radiated Emission Level accuracy(9kHz to 30MHz) ± 3.68 dB N/A Radiated Emission Level accuracy(30MHz to 1000MHz) ± 3.48 dB ± 5.3 dB Radiated Emission Level accuracy(above 1000MHz) ± 3.90 dB ± 5.2 dB Mains Harmonic Voltage ± 0.510% N/A VoltageFluctuations& Flicker Voltage ± 0.510% N/A EMF ±21.59% N/A
表格1：
列包括：Test、Parameters、ExpandedUncertainty(Ulab)、ExpandedUncertainty(Ucispr)。
Test为ConductedEmission；Parameters为Level accuracy(9kHz to 150kHz)(150kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 2.63 dB± 2.35 dB；ExpandedUncertainty(Ucispr)为± 3.8 dB± 3.4 dB。
Test为Power Disturbance；Parameters为Level accuracy(30MHz to 300MHz)；ExpandedUncertainty(Ulab)为±2.90dB；ExpandedUncertainty(Ucispr)为± 4.5 dB。
Test为ElectromagneticRadiated Emission(3-loop)；Parameters为Level accuracy(9kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 3.60 dB；ExpandedUncertainty(Ucispr)为± 3.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(9kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 3.68 dB；ExpandedUncertainty(Ucispr)为N/A。
Test为Radiated Emission；Parameters为Level accuracy(30MHz to 1000MHz)；ExpandedUncertainty(Ulab)为± 3.48 dB；ExpandedUncertainty(Ucispr)为± 5.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(above 1000MHz)；ExpandedUncertainty(Ulab)为± 3.90 dB；ExpandedUncertainty(Ucispr)为± 5.2 dB。
Test为Mains Harmonic；Parameters为Voltage；ExpandedUncertainty(Ulab)为± 0.510%；ExpandedUncertainty(Ucispr)为N/A。
Test为VoltageFluctuations& Flicker；Parameters为Voltage；ExpandedUncertainty(Ulab)为± 0.510%；ExpandedUncertainty(Ucispr)为N/A。
Test为EMF；ExpandedUncertainty(Ulab)为±21.59%；ExpandedUncertainty(Ucispr)为N/A。
## 3.1.1. Test Equipment
表格：Item Equipment Manufacturer Model No. Serial No. Cal Date Due Date 1 EMI Test Software AUDIX E3 1 N/A N/A 2 EMI Test Receiver R&S ESPI 101840 2020-06-11 2021-06-10 3 Artificial Mains R&S ENV216 101288 2020-06-12 2021-06-11 4 10dB Attenuator SCHWARZBECK MTS-IMP-136 261115-001-0032 2020-06-11 2021-06-10
表格1：
列包括：Item、Equipment、Manufacturer、Model No.、Serial No.、Cal Date、Due Date。
Item为1；Equipment为EMI Test Software；Manufacturer为AUDIX；Model No.为E3；Serial No.为1；Cal Date为N/A；Due Date为N/A。
Item为2；Equipment为EMI Test Receiver；Manufacturer为R&S；Model No.为ESPI；Serial No.为101840；Cal Date为2020-06-11；Due Date为2021-06-10。
Item为3；Equipment为Artificial Mains；Manufacturer为R&S；Model No.为ENV216；Serial No.为101288；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为4；Equipment为10dB Attenuator；Manufacturer为SCHWARZBECK；Model No.为MTS-IMP-136；Serial No.为261115-001-0032；Cal Date为2020-06-11；Due Date为2021-06-10。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.