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

Document: CE报告.pdf [part 11]

Known glossary terms (reference these as subjects):
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - dBpW — [concept] 分贝（皮瓦），用于表示功率的测量单位
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Neutral — [concept] 中性线测试模式，表示在中性线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - Margin — [concept] 测量结果与限值之间的差值，单位为dB
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - EN5501 — [concept] 电磁兼容性测试标准编号
  - Pol — [concept] 极性字段，表示测试极性
  - PEAK — [concept] 峰值，测量参数之一
  - EN55014 — [concept] 电磁兼容测试标准编号
  - dB — [acronym] 分贝，增益或衰减单位
  - 5X — [concept] 测试配置标识
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - ANome — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - DibutylphthalateDBP — [concept] aliases=DBP,Dibutylphthalate 邻苯二甲酸二丁酯，一种增塑剂，RoHS限制物质之一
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
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 12.59:40.00-27.41 — [contact] aliases=12.59 公开联系方式：12.59=40.00-27.41

---BEGIN DOCUMENT---
## A.1 POWER LINE CONDUCTED EMISSION MEASUREMENT
表格：Environmental Conditions: 23.3℃, 53.7% RH Test Voltage: DC Test Model: P9-K-1 Test Mode: Mode 1 Test Engineer: kelly chen Pol: Line Detailed results are shown below EN 550 14-1(QP) EN 550- 1 (AX) 12 2 10 0.500 0.800 (MHz) 5.000 No. Frequency Reading Correct Result Limit Margin Remark (MHz) (dBuV) (dB) (dBuV) (dBuV) (dB) 1 0.2266 22.16 19.21 41.37 62.57 -21.20 QP 2 0.2341 10.56 19.21 29.77 54.19 -24.42 AVG 3 0.4111 20.13 19.32 39.45 57.63 -18.18 QP 4 0.4351 8.89 19.32 28.21 47.50 -19.29 AVG 5 1.0186 18.48 19.26 37.74 56.00 -18.26 QP 6 1.0411 6.65 19.27 25.92 46.00 -20.08 AVG 7 1.8826 15.15 19.39 34.54 56.00 -21.46 QP 8 1.8961 3.69 19.40 23.09 46.00 -22.91 AVG 9 19.6396 28.41 20.30 48.71 60.00 -11.29 QP 10 20.3280 12.88 20.30 33.18 50.00 -16.82 AVG 11 23.5681 32.90 20.24 53.14 60.00 -6.86 QP 12 24.2431 18.22 20.24 38.46 50.00 -11.54 AVG
表格：Environmental Conditions: 23.3℃, 53.7% RH Test Voltage: DC Test Model: P9-K-1 Test Mode: Mode 1 Test Engineer: kelly chen Pol: Neutral Detailed results are shown below peak EN 5501 4-1(QP) EN 5501 1181 IAV 12 3 10 8 (MHz) 5.000 No. Frequency Reading Correct Result Limit Margin Remark (MHz) (dBuV) (dB) (dBuV) (dBuV) (dB) 1 0.1816 22.51 19.17 41.68 64.41 -22.73 QP 2 0.1924 11.25 19.17 30.42 56.31 -25.89 AVG 3 0.5776 19.82 19.30 39.12 56.00 -16.88 QP 4 0.6046 8.66 19.27 27.93 46.00 -18.07 AVG 5 1.5316 18.33 19.34 37.67 56.00 -18.33 QP 6 1.5811 5.81 19.35 25.16 46.00 -20.84 AVG 7 6.4681 8.69 19.56 28.25 60.00 -31.75 QP 8 6.5896 -4.41 19.56 15.15 50.00 -34.85 AVG 9 20.4181 30.07 20.30 50.37 60.00 -9.63 QP 10 21.1831 13.61 20.29 33.90 50.00 -16.10 AVG 11 24.5716 33.82 20.24 54.06 60.00 -5.94 QP 12 25.1926 19.52 20.22 39.74 50.00 -10.26 AVG
表格：Environmental Conditions: 23.3℃, 53.7% RH Test Voltage: DC Test Model: P9-K-1 Test Mode: Mode 1 Test Engineer: kelly chen Detailed results are shown below EN5501 4-1 Clamp(QP) EN55014 -1 Clamp(AVG) 5X NA WN ANome 12 57.00 84.00 111.00 138.00 (MHz) No. Frequency Reading Correct Result Limit Margin Remark (MHz) (dBpW) (dB) (dBpW) (dBpW) (dB) 1 46.9200 4.18 10.84 15.02 45.63 -30.61 QP 2 49.2000 -8.24 10.88 2.64 35.71 -33.07 AVG 3 94.6800 18.35 11.45 29.80 47.40 -17.60 QP 4 95.8800 2.13 11.40 13.53 37.44 -23.91 AVG 5 135.7200 12.59 11.99 24.58 48.92 -24.34 QP 6 139.0800 -3.31 11.92 8.61 39.04 -30.43 AVG 7 168.1200 4.55 11.92 16.47 50.12 -33.65 QP 8 169.9800 -7.27 11.90 4.63 40.18 -35.55 AVG 9 194.3400 4.87 11.53 16.40 51.09 -34.69 QP 10 197.7600 -10.18 11.71 1.53 41.21 -39.68 AVG 11 221.3400 2.12 10.82 12.94 52.09 -39.15 QP 12 224.4600 -9.36 10.79 1.43 42.20 -40.77 AVG
表格1：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Pol:；23.3℃, 53.7% RH为Line。
Environmental Conditions:为Detailed results are shown below。
第20列为EN 550；第21列为14-1(QP)。
第8列为EN 550-；第9列为1 (AX)。
第10列为12。
第4列为2；第22列为10。
第4列为0.500 0.800；第5列为(MHz) 5.000。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第6列为Correct；第7列为Result；第8列为Limit；第9列为Margin；第10列为Remark。
第3列为(MHz)；第4列为(dBuV)；第6列为(dB)；第7列为(dBuV)；第8列为(dBuV)；第9列为(dB)。
23.3℃, 53.7% RH为1；第3列为0.2266；第4列为22.16；第6列为19.21；第7列为41.37；第8列为62.57；第9列为-21.20；第10列为QP。
23.3℃, 53.7% RH为2；第3列为0.2341；第4列为10.56；第6列为19.21；第7列为29.77；第8列为54.19；第9列为-24.42；第10列为AVG。
23.3℃, 53.7% RH为3；第3列为0.4111；第4列为20.13；第6列为19.32；第7列为39.45；第8列为57.63；第9列为-18.18；第10列为QP。
23.3℃, 53.7% RH为4；第3列为0.4351；第4列为8.89；第6列为19.32；第7列为28.21；第8列为47.50；第9列为-19.29；第10列为AVG。
23.3℃, 53.7% RH为5；第3列为1.0186；第4列为18.48；第6列为19.26；第7列为37.74；第8列为56.00；第10列为-18.26；第11列为QP。
23.3℃, 53.7% RH为6；第3列为1.0411；第4列为6.65；第6列为19.27；第7列为25.92；第8列为46.00；第10列为-20.08；第11列为AVG。
23.3℃, 53.7% RH为7；第3列为1.8826；第4列为15.15；第6列为19.39；第7列为34.54；第8列为56.00；第10列为-21.46；第11列为QP。
23.3℃, 53.7% RH为8；第3列为1.8961；第4列为3.69；第6列为19.40；第7列为23.09；第8列为46.00；第10列为-22.91；第11列为AVG。
23.3℃, 53.7% RH为9；第3列为19.6396；第4列为28.41；第6列为20.30；第7列为48.71；第8列为60.00；第10列为-11.29；第11列为QP。
23.3℃, 53.7% RH为10；第3列为20.3280；第4列为12.88；第6列为20.30；第7列为33.18；第8列为50.00；第10列为-16.82；第11列为AVG。
23.3℃, 53.7% RH为11；第3列为23.5681；第4列为32.90；第6列为20.24；第7列为53.14；第8列为60.00；第10列为-6.86；第11列为QP。
23.3℃, 53.7% RH为12；第3列为24.2431；第4列为18.22；第6列为20.24；第7列为38.46；第8列为50.00；第10列为-11.54；第11列为AVG。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.