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

Document: CE报告.pdf [part 6]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - ElectrostaticdischargeESD — [concept] aliases=ESD,ESDTest,ElectrostaticDischarge,ElectrostaticDischargeTest 静电放电抗扰度测试项目
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - ConductedEmission — [concept] 传导发射，指设备通过电源线或信号线传导的电磁骚扰。
  - Expandeduncertainty — [concept] 扩展不确定度，用于表示测量结果的不确定度范围。
  - ExpandeduncertaintyUlab — [concept] aliases=Ulab 实验室扩展不确定度，用于表示实验室测量结果的扩展不确定度。
  - Ucispr — [acronym] CISPR规定的扩展不确定度，用于表示符合CISPR要求的扩展不确定度。
  - EZ-EMC — [product] EZ-EMC电磁干扰测试软件型号
  - ESPI — [product] R&S公司生产的EMI测试接收机型号
  - ENV216 — [product] R&S公司生产的人工电源网络型号
  - MTS-IMP-136 — [product] SCHWARZBECK公司生产的10dB衰减器型号
  - 50FP-006-H3B — [product] 6dB衰减器型号
  - PM6000 — [product] Voltech公司生产的功率分析仪测试系统型号
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - CDN-M2+M3 — [product] FRANKONIA公司生产的耦合去耦网络型号
  - DAM25W — [product] FRANKONIA公司生产的6dB衰减器型号
  - VDG-1105G — [product] 型号为VDG-1105G的电压暂降和上升发生器设备
  - R&S — [acronym] aliases=Rohde&Schwarz 罗德与施瓦茨公司，测试设备制造商
  - SCHWARZBECK — [product] 施瓦茨贝克公司，测试设备制造商
  - TESEQ — [product] 特赛克公司
  - EZ — [acronym] EMI测试软件制造商简称
  - Voltech — [product] 功率分析仪制造商
  - SCHLODER — [product] 静电放电模拟器制造商
  - FRANKONIA — [product] 弗兰科尼亚，测试设备制造商名称
  - 3CTEST — [product] 三C测试，测试设备制造商名称
  - MHz — [concept] 兆赫兹，频率单位
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - CIT-10 — [product] 模拟器型号，由FRANKONIA制造
  - CDN-M2 — [product] 耦合去耦网络型号，由EMTEST制造
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - Unit — [concept] 测试项目的单位标识
  - ESPI:101840 — [contact] aliases=ESPI 公开联系方式：ESPI=101840
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - ENV216:101288 — [contact] aliases=ENV216 公开联系方式：ENV216=101288
  - 136:261115-001-0032 — [contact] aliases=136 公开联系方式：136=261115-001-0032
  - 45130:2020-10-20 — [contact] aliases=45130 公开联系方式：45130=2020-10-20
  - 4033:2020-07-22 — [contact] aliases=4033 公开联系方式：4033=2020-07-22
  - A126A1195:2020-06-22 — [contact] aliases=A126A1195,A2210177,A2210177:2020-06-22,EC0171014,EC0171014:2020-06-22,H3B,H3B:2020-06-22 公开联系方式：A126A1195=2020-06-22
  - PM6000:20000670053 — [contact] aliases=PM6000 公开联系方式：PM6000=20000670053
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - DAM25W:1172040 — [contact] aliases=DAM25W 公开联系方式：DAM25W=1172040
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
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 2.3. Measurement Uncertainty
表格：Test Parameters Expandeduncertainty (Ulab) Expandeduncertainty(Ucispr) ConductedEmission Level accuracy(9kHz to 150kHz)(150kHz to 30MHz) ± 2.63 dB± 2.35 dB ± 3.8 dB± 3.4 dB Power Disturbance Level accuracy(30MHz to 300MHz) ± 2.90dB ± 4.5 dB ElectromagneticRadiated Emission(3-loop) Level accuracy(9kHz to 30MHz) ±3.60 dB ± 3.3 dB Radiated Emission Level accuracy(9kHz to 30MHz) ± 3.68 dB N/A Radiated Emission Level accuracy(30MHz to1000MHz) ± 3.48 dB ± 5.3 dB Radiated Emission Level accuracy(above 1000MHz) ± 3.90 dB ± 5.2 dB Mains Harmonic Voltage ±0.510% N/A VoltageFluctuations& Flicker Voltage ±0.510% N/A
表格：3.1.Conducted Disturbance Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 EMI Test Software EZ EZ-EMC 1 N/A N/A 2 EMI Test Receiver R&S ESPI 101840 2020-06-22 2021-06-21 3 Artificial Mains R&S ENV216 101288 2020-06-22 2021-06-21 4 10dB Attenuator SCHWARZBECK MTS-IMP-136 261115-001-0032 2020-06-22 2021-06-21 5 Impedance StabilizationNetwork TESEQ ISN T800 45130 2020-10-20 2021-10-19 3.2.Disturbance Power Item Test Equipment Manufacturer Model No Serial No. Last Cal. Due Date 1 EMI Test Software EZ EZ-EMC 1 N/A N/A 2 EMI Test Receiver R&S ESPI 101840 2020-06-22 2021-06-21 3 Absorbing clamp R&S MDS 21 4033 2020-07-22 2021-07-21 4 6dB Attenuator 1 1 50FP-006-H3B 2020-06-22 2021-06-21 3.3.Harmonic Current Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Power Analyzer TestSystem Voltech PM6000 20000670053 2020-06-22 2021-06-21 3.4.Voltage fluctuation and Flicker Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Power Analyzer TestSystem Voltech PM6000 20000670053 2020-06-22 2021-06-21 3.5.Electrostatic Discharge Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 ESD Simulator SCHLODER SESD 230 604035 2020-07-21 2021-07-20 3.6.Electrical Fast Transient/Burst Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Immunity SimulativeGenerator EM TEST UCS500 M4 0101-34 2020-06-22 2021-06-21 3.7.Surge Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Immunity SimulativeGenerator EM test UCS500 M4 0101-34 2020-06-22 2021-06-21 3.8.Conducted Susceptibility Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Simulator FRANKONIA CIT-10/75 A126A1195 2020-06-22 2021-06-21 2 CDN FRANKONIA CDN-M2+M3 A2210177 2020-06-22 2021-06-21 3 6dB Attenuator FRANKONIA DAM25W 1172040 2020-06-22 2021-06-21 3.9.Voltage Dips Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Voltage dips and upgenerator 3CTEST VDG-1105G EC0171014 2020-06-22 2021-06-21 3.10.Voltage Short Interruptions Item Test Equipment Manufacturer Model No. Serial No. Last Cal. Due Date 1 Voltage dips and upgenerator 3CTEST VDG-1105G EC0171014 2020-06-22 2021-06-21
表格1：
列包括：Test、Parameters、Expandeduncertainty (Ulab)、Expandeduncertainty(Ucispr)。
Test为ConductedEmission；Parameters为Level accuracy(9kHz to 150kHz)(150kHz to 30MHz)；Expandeduncertainty (Ulab)为± 2.63 dB± 2.35 dB；Expandeduncertainty(Ucispr)为± 3.8 dB± 3.4 dB。
Test为Power Disturbance；Parameters为Level accuracy(30MHz to 300MHz)；Expandeduncertainty (Ulab)为± 2.90dB；Expandeduncertainty(Ucispr)为± 4.5 dB。
Test为ElectromagneticRadiated Emission(3-loop)；Parameters为Level accuracy(9kHz to 30MHz)；Expandeduncertainty (Ulab)为±3.60 dB；Expandeduncertainty(Ucispr)为± 3.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(9kHz to 30MHz)；Expandeduncertainty (Ulab)为± 3.68 dB；Expandeduncertainty(Ucispr)为N/A。
Test为Radiated Emission；Parameters为Level accuracy(30MHz to1000MHz)；Expandeduncertainty (Ulab)为± 3.48 dB；Expandeduncertainty(Ucispr)为± 5.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(above 1000MHz)；Expandeduncertainty (Ulab)为± 3.90 dB；Expandeduncertainty(Ucispr)为± 5.2 dB。
Test为Mains Harmonic；Parameters为Voltage；Expandeduncertainty (Ulab)为±0.510%；Expandeduncertainty(Ucispr)为N/A。
Test为VoltageFluctuations& Flicker；Parameters为Voltage；Expandeduncertainty (Ulab)为±0.510%；Expandeduncertainty(Ucispr)为N/A。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.