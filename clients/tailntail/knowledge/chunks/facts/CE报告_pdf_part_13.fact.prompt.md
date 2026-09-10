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

Document: CE报告.pdf [part 13]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - PerformanceCriteria — [concept] aliases=Performancecriterion 性能判据，用于评估设备在电磁兼容测试中的性能等级
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - EMTEST — [product] 电磁兼容测试的缩写形式，指电磁兼容性测试
  - FRANKONIA — [product] 弗兰科尼亚，测试设备制造商名称
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Frequencyrange — [concept] 频率范围，指测试所覆盖的频率区间
  - MHz — [concept] 兆赫兹，频率单位
  - Duration — [concept] 持续时间，指电压暂降或中断的时长
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - Pol — [concept] 极性字段，表示测试极性
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Pst — [concept] 短期闪烁严重度指标
  - DMAX — [concept] 最大相对电压变化指标
  - Tmax — [concept] 最大电压变化持续时间指标
  - InjectedPosition — [concept] 注入位置，测试记录中的字段标签
  - CIT-10 — [product] 模拟器型号，由FRANKONIA制造
  - CDN-M2 — [product] 耦合去耦网络型号，由EMTEST制造
  - CDN-M3 — [product] 耦合去耦网络型号，由EMTEST制造
  - Polarity — [concept] 极性，测试记录中的字段标签
  - PhaseAngle — [concept] 相位角，测试记录中的字段标签
  - Temperature — [concept] 温度，测试环境参数之一
  - Humidity — [concept] 湿度，测试环境参数之一
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Note — [concept] 备注，用于补充说明测试细节
  - Pressure — [concept] 气压，测试环境参数标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - Passed — [concept] 通过，表示测试结果符合要求。
  - Fail — [concept] 失败，表示测试结果不符合要求。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - L-N — [concept] 火线与零线之间的测试
  - L-PE — [concept] 火线与保护接地线之间的测试
  - N-PE — [concept] 零线与保护接地线之间的测试
  - L-N-PE — [concept] 火线、零线与保护接地线之间的测试
  - C&C — [acronym] 判定准则的缩写，可能指符合性标准
  - 50Hz — [concept] 50赫兹，电源频率
  - 60Hz — [concept] 60赫兹，电源频率
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Phase — [concept] 相位测试模式，表示在相线上进行测量
  - Level — [concept] 电平字段，表示测量电平值
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Over — [concept] 超限值，指测量值与限值的差值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - Unit — [concept] 测试项目的单位标识
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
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
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
表格：Test Voltage: DC Test Model: P9-K-1 Test Engineer: kelly chen Detailed results are shown below Overall Result:PASS Notes: COHMeasurement method - VoltageHUTHUTHUTHUTHUTHUTHUT Pst dc (%) dmax (%) Tmax(> 3.3%)(ms) Limit 1.000 3.300 4.000 500 Reading 1 0.096 0.024 0.276 0
表格：Electrostatic Discharge Test Results Standard IEC 61000-4-2 EN 61000-4-2 Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. EUT smart pet feeder Temperature 22.5℃ M/N P9-K-1 Humidity 53.3% Criterion B Pressure 1021mbar Test Mode Mode 1 Test Engineer kelly chen Test Voltage DC Air Discharge Test Points Test Levels Results ±2kV ±4kV ±8kV Passed Fail PerformanceCriterion Front č ė ć ė A B Back ć č ć X □ A B Left ć ė ė ė A B Right X ć ć ć □ A B Top ė ć ć ė □ A B Bottom č ė ė ć □ A B Contact Discharge Test Points Test Levels Results ± 2 kV ±4 kV Passed Fail PerformanceCriterion Front ć ė ė A B Back ć ė č A B Left ć č č □ A B Right ć ć A B Top ć ė A B Bottom ė ć A B Discharge To Horizontal Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė ć □ A B Back X č A B Left ė X □ A B Right ė ć A B Discharge To Vertical Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė X ė A B Back ć X X A B Left ė X X □ A B Right ć č A B
表格：Electrical Fast Transient/Burst Test Results Standard IEC 61000-4-4 EN 61000-4-4 Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. EUT smart pet feeder Temperature 22.9℃ M/N P9-K-1 Humidity 53.8% Test Mode Mode 1 Criterion B Test Engineerkelly chen Test Voltage DC Line Test Voltage Result (+) Result (-) L 1KV PASS PASS N 1KV PASS PASS PE L-N 1KV PASS PASS L-PE N-PE L-N-PE Signal Line I/O Cable H Note: HUT HUT HUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTIUTHUTHUTHUT
表格：Surge Immunity Test Result HU Standard IEC 61000-4-5 EN 61000-4-5 Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. M EUT Msmart pet feeder Temperature I24.5℃ M/N 三P9-K-1 Humidity 53.6% Test Mode Mode 1 HUT Criterion B Test Engineer kelly chen Test Voltage DC Location Polarity PhaseAngle Numberof Pulse Pulse Voltage(KV) Result HUHUTHUT + 90° 5 1.0 PASS 」 A 270° 5 1.0 PASS HUTL-PEHUT Y 三HUT V T 会 Signal Line INote HUT HUT HUT HU
表格：Injected Currents Susceptibility Test Results Standard IEC 61000-4-6 EN 61000-4-6 Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. EUT smart pet feeder Temperature 23.9℃ m M/N P9-K-1 Humidity 52.3% Test Mode Mode 1 Criterion A Test Engineer kelly chen Test Voltage DC FrequencyRange (MHz) InjectedPosition Strength(Unmodulated) Criterion Result 0.15~230 AC Mains 3V A PASS Remark: HUT HUHUT H HUT HU1. Modulation Signal:1kHz 80% AM2. Measurement Equipment :Simulator: CIT-10 (FRANKONIA)CDN : CDN-M2 (SWITZERLAND EMTEST)CDN-M3 (SWITZERLAND EMTEST) Note:HUT HUT HUT HUT HUT HUTHUT HUTHUTHUTHUT HUT HUTHUT HUT HUT HUTHUTHUTHUT HUT HHUT HUT HUT HUTHUTHUT HUT HUT 1HUTHUT HUT HUT HHUT HUTHUT HUT HUT HUT HUT HHUT HUT HUT FHUT HUT HHUT
表格：Voltage Dips And Interruptions Test Results Standard Applicant IEC 61000-4-11 EN 61000-4-11 Dongguan Eursin Pet Electionic Technology Co.,Ltd. EUT M/N smart pet feeder P9-K-1 Temperature Humidity 22.5℃ HU 53.7% Test Mode Mode 1 Criterion C&C Test Engineer kelly chen Test Voltage DC Test Level % UT Voltage Dips & Short Interruptions Duration Result 50Hz (in periods) 60Hz Criterion 40 % Uτ 60 10P 12P C PASS 70 25P 60P C PASS 0 30 100 0.5P 0.6P LU C PASS HU 三 Note: HUT HUT HUT HUT HU HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HU HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT 1 HUT HUT HUT HUT HUT HUT HUT HUT
表格1：
列包括：Test Voltage:、DC。
Test Voltage:为Test Model:；DC为P9-K-1。
Test Voltage:为Test Engineer:；DC为kelly chen。
Test Voltage:为Detailed results are shown below。
Test Voltage:为Overall Result:PASS；DC为Notes: COHMeasurement method - VoltageHUTHUTHUTHUTHUTHUTHUT。
DC为Pst；第3列为dc (%)；第4列为dmax (%)；第5列为Tmax(> 3.3%)(ms)。
Test Voltage:为Limit；DC为1.000；第3列为3.300；第4列为4.000；第5列为500。
Test Voltage:为Reading 1；DC为0.096；第3列为0.024；第4列为0.276；第5列为0。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.