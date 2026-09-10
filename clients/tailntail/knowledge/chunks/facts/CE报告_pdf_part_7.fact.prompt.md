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

Document: CE报告.pdf [part 7]

Known glossary terms (reference these as subjects):
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectrostaticdischargeESD — [concept] aliases=ESD,ESDTest,ElectrostaticDischarge,ElectrostaticDischargeTest 静电放电抗扰度测试项目
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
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
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - PEAK — [concept] 峰值，测量参数之一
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
上文：ters为Voltage；Expandeduncertainty (Ulab)为±0.510%；Expandeduncertainty(Ucispr)为N/A。
表格2：
列包括：3.1.Conducted Disturbance。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为EMI Test Software；第3列为EZ；第4列为EZ-EMC；第5列为1；第6列为N/A；第7列为N/A。
3.1.Conducted Disturbance为2；第2列为EMI Test Receiver；第3列为R&S；第4列为ESPI；第5列为101840；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3；第2列为Artificial Mains；第3列为R&S；第4列为ENV216；第5列为101288；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为4；第2列为10dB Attenuator；第3列为SCHWARZBECK；第4列为MTS-IMP-136；第5列为261115-001-0032；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为5；第2列为Impedance StabilizationNetwork；第3列为TESEQ；第4列为ISN T800；第5列为45130；第6列为2020-10-20；第7列为2021-10-19。
3.1.Conducted Disturbance为3.2.Disturbance Power。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为EMI Test Software；第3列为EZ；第4列为EZ-EMC；第5列为1；第6列为N/A；第7列为N/A。
3.1.Conducted Disturbance为2；第2列为EMI Test Receiver；第3列为R&S；第4列为ESPI；第5列为101840；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3；第2列为Absorbing clamp；第3列为R&S；第4列为MDS 21；第5列为4033；第6列为2020-07-22；第7列为2021-07-21。
3.1.Conducted Disturbance为4；第2列为6dB Attenuator；第3列为1；第4列为1；第5列为50FP-006-H3B；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.3.Harmonic Current。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Power Analyzer TestSystem；第3列为Voltech；第4列为PM6000；第5列为20000670053；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.4.Voltage fluctuation and Flicker。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Power Analyzer TestSystem；第3列为Voltech；第4列为PM6000；第5列为20000670053；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.5.Electrostatic Discharge。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为ESD Simulator；第3列为SCHLODER；第4列为SESD 230；第5列为604035；第6列为2020-07-21；第7列为2021-07-20。
3.1.Conducted Disturbance为3.6.Electrical Fast Transient/Burst。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Immunity SimulativeGenerator；第3列为EM TEST；第4列为UCS500 M4；第5列为0101-34；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.7.Surge。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Immunity SimulativeGenerator；第3列为EM test；第4列为UCS500 M4；第5列为0101-34；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.8.Conducted Susceptibility。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Simulator；第3列为FRANKONIA；第4列为CIT-10/75；第5列为A126A1195；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为2；第2列为CDN；第3列为FRANKONIA；第4列为CDN-M2+M3；第5列为A2210177；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3；第2列为6dB Attenuator；第3列为FRANKONIA；第4列为DAM25W；第5列为1172040；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.9.Voltage Dips。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Voltage dips and upgenerator；第3列为3CTEST；第4列为VDG-1105G；第5列为EC0171014；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.10.Voltage Short Interruptions。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Voltage dips and upgenerator；第3列为3CTEST；第4列为VDG-1105G；第5列为EC0171014；第6列为2020-06-22；第7列为2021-06-21。
# 4. TEST RESULTS
4.1. Power Line Conducted Emission Measurement
## 4.1.2. Power Line Conducted Emission Limits
表格：Frequency(MHz) Limit (dBμV) Quasi-peak Level Average Level 0.15~0.50 66.0~56.0* 59.0~46.0* 0.50~5.00 56.0 46.0 5.00~30.00 60.0 50.0
表格1：
列包括：Frequency(MHz)、Limit (dBμV)。
Frequency(MHz)为Quasi-peak Level；Limit (dBμV)为Average Level。
Frequency(MHz)为0.15~0.50；Limit (dBμV)为66.0~56.0*；第3列为59.0~46.0*。
Frequency(MHz)为0.50~5.00；Limit (dBμV)为56.0；第3列为46.0。
Frequency(MHz)为5.00~30.00；Limit (dBμV)为60.0；第3列为50.0。
## 4.1.3. EUT Configuration on Test
The following equipments are installed on Conducted Emission Measurement to meet EN 55014–1 requirements and operating in a manner which tends to maximize its emission characteristics in a normal application. H
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.