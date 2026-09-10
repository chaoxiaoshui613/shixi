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

Document: CE报告.pdf [part 12]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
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
上文：RH为12；第3列为24.2431；第4列为18.22；第6列为20.24；第7列为38.46；第8列为50.00；第10列为-11.54；第11列为AVG。
表格2：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Pol:；23.3℃, 53.7% RH为Neutral。
Environmental Conditions:为Detailed results are shown below。
第30列为peak。
第20列为EN 5501；第21列为4-1(QP)。
第8列为EN 5501；第9列为1181 IAV。
第10列为12。
第4列为3；第23列为10。
第18列为8。
第13列为(MHz) 5.000。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第5列为Correct；第6列为Result；第7列为Limit；第8列为Margin；第9列为Remark。
第3列为(MHz)；第4列为(dBuV)；第5列为(dB)；第6列为(dBuV)；第7列为(dBuV)；第8列为(dB)。
23.3℃, 53.7% RH为1；第3列为0.1816；第4列为22.51；第5列为19.17；第6列为41.68；第7列为64.41；第8列为-22.73；第9列为QP。
23.3℃, 53.7% RH为2；第3列为0.1924；第4列为11.25；第5列为19.17；第6列为30.42；第7列为56.31；第8列为-25.89；第9列为AVG。
23.3℃, 53.7% RH为3；第3列为0.5776；第4列为19.82；第5列为19.30；第6列为39.12；第7列为56.00；第9列为-16.88；第10列为QP。
23.3℃, 53.7% RH为4；第3列为0.6046；第4列为8.66；第5列为19.27；第6列为27.93；第7列为46.00；第9列为-18.07；第10列为AVG。
23.3℃, 53.7% RH为5；第3列为1.5316；第4列为18.33；第5列为19.34；第6列为37.67；第7列为56.00；第9列为-18.33；第10列为QP。
23.3℃, 53.7% RH为6；第3列为1.5811；第4列为5.81；第5列为19.35；第6列为25.16；第7列为46.00；第9列为-20.84；第10列为AVG。
23.3℃, 53.7% RH为7；第3列为6.4681；第4列为8.69；第5列为19.56；第6列为28.25；第7列为60.00；第9列为-31.75；第10列为QP。
23.3℃, 53.7% RH为8；第3列为6.5896；第4列为-4.41；第5列为19.56；第6列为15.15；第7列为50.00；第9列为-34.85；第10列为AVG。
23.3℃, 53.7% RH为9；第3列为20.4181；第4列为30.07；第5列为20.30；第6列为50.37；第7列为60.00；第9列为-9.63；第10列为QP。
23.3℃, 53.7% RH为10；第3列为21.1831；第4列为13.61；第5列为20.29；第6列为33.90；第7列为50.00；第9列为-16.10；第10列为AVG。
23.3℃, 53.7% RH为11；第3列为24.5716；第4列为33.82；第5列为20.24；第6列为54.06；第7列为60.00；第8列为-5.94；第9列为QP。
23.3℃, 53.7% RH为12；第3列为25.1926；第4列为19.52；第5列为20.22；第6列为39.74；第7列为50.00；第8列为-10.26；第9列为AVG。
表格3：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Detailed results are shown below。
第11列为EN5501；第12列为4-1 Clamp(QP)。
第3列为EN55014；第4列为-1 Clamp(AVG)。
第7列为5X。
第3列为NA。
第3列为WN；第5列为ANome；第12列为12。
第3列为57.00 84.00 111.00 138.00 (MHz)。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第5列为Correct；第6列为Result；第7列为Limit；第8列为Margin；第9列为Remark。
第3列为(MHz)；第4列为(dBpW)；第5列为(dB)；第6列为(dBpW)；第7列为(dBpW)；第8列为(dB)。
23.3℃, 53.7% RH为1；第3列为46.9200；第4列为4.18；第5列为10.84；第6列为15.02；第7列为45.63；第8列为-30.61；第9列为QP。
23.3℃, 53.7% RH为2；第3列为49.2000；第4列为-8.24；第5列为10.88；第6列为2.64；第7列为35.71；第8列为-33.07；第9列为AVG。
23.3℃, 53.7% RH为3；第3列为94.6800；第4列为18.35；第5列为11.45；第6列为29.80；第7列为47.40；第8列为-17.60；第9列为QP。
23.3℃, 53.7% RH为4；第3列为95.8800；第4列为2.13；第5列为11.40；第6列为13.53；第7列为37.44；第8列为-23.91；第9列为AVG。
23.3℃, 53.7% RH为5；第3列为135.7200；第4列为12.59；第5列为11.99；第6列为24.58；第7列为48.92；第8列为-24.34；第9列为QP。
23.3℃, 53.7% RH为6；第3列为139.0800；第4列为-3.31；第5列为11.92；第6列为8.61；第7列为39.04；第8列为-30.43；第9列为AVG。
23.3℃, 53.7% RH为7；第3列为168.1200；第4列为4.55；第5列为11.92；第6列为16.47；第7列为50.12；第8列为-33.65；第9列为QP。
23.3℃, 53.7% RH为8；第3列为169.9800；第4列为-7.27；第5列为11.90；第6列为4.63；第7列为40.18；第8列为-35.55；第9列为AVG。
23.3℃, 53.7% RH为9；第3列为194.3400；第4列为4.87；第5列为11.53；第6列为16.40；第7列为51.09；第8列为-34.69；第9列为QP。
23.3℃, 53.7% RH为10；第3列为197.7600；第4列为-10.18；第5列为11.71；第6列为1.53；第7列为41.21；第8列为-39.68；第9列为AVG。
23.3℃, 53.7% RH为11；第3列为221.3400；第4列为2.12；第5列为10.82；第6列为12.94；第7列为52.09；第8列为-39.15；第9列为QP。
23.3℃, 53.7% RH为12；第3列为224.4600；第4列为-9.36；第5列为10.79；第6列为1.43；第7列为42.20；第8列为-40.77；第9列为AVG。
## Pass
Because the power of EUT is less than 75W, according to standard EN 61000-3-2, harmonic current unnecessary to test.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.