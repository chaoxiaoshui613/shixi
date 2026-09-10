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

Document: CE报告.pdf [part 14]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - PerformanceCriteria — [concept] aliases=Performancecriterion 性能判据，用于评估设备在电磁兼容测试中的性能等级
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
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
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Level — [concept] 电平字段，表示测量电平值
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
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
上文：0；第4列为4.000；第5列为500。
Test Voltage:为Reading 1；DC为0.096；第3列为0.024；第4列为0.276；第5列为0。
表格2：
列包括：Electrostatic Discharge Test Results。
Electrostatic Discharge Test Results为Standard；第2列为IEC 61000-4-2 EN 61000-4-2。
Electrostatic Discharge Test Results为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Electrostatic Discharge Test Results为EUT；第2列为smart pet feeder；第3列为Temperature；第4列为22.5℃。
Electrostatic Discharge Test Results为M/N；第2列为P9-K-1；第3列为Humidity；第4列为53.3%。
Electrostatic Discharge Test Results为Criterion；第2列为B；第3列为Pressure；第4列为1021mbar。
Electrostatic Discharge Test Results为Test Mode；第2列为Mode 1；第3列为Test Engineer；第4列为kelly chen。
Electrostatic Discharge Test Results为Test Voltage；第2列为DC。
Electrostatic Discharge Test Results为Air Discharge。
Electrostatic Discharge Test Results为Test Points；第2列为Test Levels；第3列为Results。
Electrostatic Discharge Test Results为±2kV；第2列为±4kV；第3列为±8kV；第4列为Passed；第5列为Fail；第6列为PerformanceCriterion。
Electrostatic Discharge Test Results为Front；第3列为č；第6列为ė；第9列为ć；第12列为ė；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Back；第3列为ć；第6列为č；第9列为ć；第12列为X；第15列为□；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Left；第3列为ć；第6列为ė；第9列为ė；第12列为ė；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Right；第3列为X；第6列为ć；第8列为ć；第10列为ć；第13列为□；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Top；第3列为ė；第6列为ć；第8列为ć；第9列为ė；第12列为□；第14列为A；第15列为B。
Electrostatic Discharge Test Results为Bottom；第2列为č；第4列为ė；第5列为ė；第6列为ć；第8列为□；第9列为A；第10列为B。
Electrostatic Discharge Test Results为Contact Discharge。
Electrostatic Discharge Test Results为Test Points；第2列为Test；第3列为Levels；第4列为Results。
Electrostatic Discharge Test Results为± 2 kV；第2列为±4 kV；第3列为Passed；第4列为Fail；第5列为PerformanceCriterion。
Electrostatic Discharge Test Results为Front；第4列为ć；第7列为ė；第10列为ė；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Back；第4列为ć；第7列为ė；第10列为č；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Left；第4列为ć；第7列为č；第10列为č；第13列为□；第15列为A；第16列为B。
Electrostatic Discharge Test Results为Right；第4列为ć；第10列为ć；第14列为A；第15列为B。
Electrostatic Discharge Test Results为Top；第4列为ć；第9列为ė；第12列为A；第13列为B。
Electrostatic Discharge Test Results为Bottom；第4列为ė；第7列为ć；第10列为A；第11列为B。
第2列为Discharge To Horizontal Coupling Plane。
Electrostatic Discharge Test Results为Side of EUT；第2列为Test；第3列为Levels；第4列为Results。
Electrostatic Discharge Test Results为±2 kV；第2列为±4 kV；第3列为Passed；第4列为Fail；第5列为PerformanceCriterion。
Electrostatic Discharge Test Results为Front；第3列为ė；第9列为ć；第12列为□；第14列为A；第15列为B。
Electrostatic Discharge Test Results为Back；第3列为X；第9列为č；第14列为A；第15列为B。
Electrostatic Discharge Test Results为Left；第3列为ė；第8列为X；第11列为□；第13列为A；第14列为B。
Electrostatic Discharge Test Results为Right；第3列为ė；第6列为ć；第10列为A B。
Electrostatic Discharge Test Results为Discharge To Vertical Coupling Plane。
Electrostatic Discharge Test Results为Side of EUT；第2列为Test Levels；第3列为Results。
Electrostatic Discharge Test Results为±2 kV；第2列为±4 kV；第3列为Passed；第4列为Fail；第5列为PerformanceCriterion。
Electrostatic Discharge Test Results为Front；第3列为ė；第6列为X；第9列为ė；第13列为A B。
Electrostatic Discharge Test Results为Back；第3列为ć；第6列为X；第9列为X；第14列为A B。
Electrostatic Discharge Test Results为Left；第3列为ė；第6列为X；第9列为X；第14列为□；第15列为A B。
Electrostatic Discharge Test Results为Right；第3列为ć；第9列为č；第14列为A B。
表格3：
列包括：Electrical Fast Transient/Burst Test Results。
Electrical Fast Transient/Burst Test Results为Standard；第2列为IEC 61000-4-4 EN 61000-4-4。
Electrical Fast Transient/Burst Test Results为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Electrical Fast Transient/Burst Test Results为EUT；第2列为smart pet feeder；第3列为Temperature；第4列为22.9℃。
Electrical Fast Transient/Burst Test Results为M/N；第2列为P9-K-1；第3列为Humidity；第4列为53.8%。
Electrical Fast Transient/Burst Test Results为Test Mode；第2列为Mode 1；第3列为Criterion；第4列为B。
Electrical Fast Transient/Burst Test Results为Test；第2列为Engineerkelly chen；第3列为Test Voltage；第4列为DC。
Electrical Fast Transient/Burst Test Results为Line；第2列为Test Voltage；第3列为Result (+)；第4列为Result (-)。
Electrical Fast Transient/Burst Test Results为L；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为PE。
Electrical Fast Transient/Burst Test Results为L-N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为L-PE。
Electrical Fast Transient/Burst Test Results为N-PE。
Electrical Fast Transient/Burst Test Results为L-N-PE。
Electrical Fast Transient/Burst Test Results为Signal Line。
Electrical Fast Transient/Burst Test Results为I/O Cable；第2列为H。
Electrical Fast Transient/Burst Test Results为Note: HUT HUT HUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTIUTHUTHUTHUT。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.