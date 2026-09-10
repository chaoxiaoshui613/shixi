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

Document: CE报告.pdf [part 4]

Known glossary terms (reference these as subjects):
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectrostaticdischargeESD — [concept] aliases=ESD,ESDTest,ElectrostaticDischarge,ElectrostaticDischargeTest 静电放电抗扰度测试项目
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - PerformanceCriteria — [concept] aliases=Performancecriterion 性能判据，用于评估设备在电磁兼容测试中的性能等级
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - NA — [acronym] 不适用标记
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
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

---BEGIN DOCUMENT---
## 1.1. Description of Standards and Results
表格：EMISSION (EN 55014-1: 2017) Description of Test Item Standard Limits Results Conducted disturbanceat mains terminals EN 55014-1: 2017 PASS Disturbance Power EN 55014-1: 2017 PASS Radiated disturbance EN 55014-1: 2017 N/A Harmonic current emissions EN IEC 61000-3-2: 2019 Class A N/A Voltage fluctuations & flicker EN 61000-3-3:2013+A1: 2019 PASS IMMUNITY (EN 55014-2: 2015) Description of Test Item Basic Standard PerformanceCriteria Results Electrostatic discharge (ESD) EN 61000-4-2: 2009 B PASS Radio-frequency,Continuous radiated disturbance EN 61000-4-3: 2006+A2: 2010 A N/A Electrical fast transient (EFT) EN 61000-4-4: 2012 B PASS Surge (Input a.c. power ports) EN 61000-4-5: 2014+A1：2017 B PASS Radio-frequency,Continuous conducted disturbance EN 61000-4-6: 2014 A PASS Power frequency magnetic field EN 61000-4-8: 2010 A N/A Voltage dips, 60% reduction EN 61000-4-11:2004+A1：2017 C PASS Voltage dips, 30% reduction C PASS Voltage interruptions C PASS N/A is an abbreviation for Not Applicable.
表格：Test mode: Mode 1 Working Record
表格1：
列包括：EMISSION (EN 55014-1: 2017)。
EMISSION (EN 55014-1: 2017)为Description of Test Item；第2列为Standard；第3列为Limits；第4列为Results。
EMISSION (EN 55014-1: 2017)为Conducted disturbanceat mains terminals；第2列为EN 55014-1: 2017；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Disturbance Power；第2列为EN 55014-1: 2017；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Radiated disturbance；第2列为EN 55014-1: 2017；第4列为N/A。
EMISSION (EN 55014-1: 2017)为Harmonic current emissions；第2列为EN IEC 61000-3-2: 2019；第3列为Class A；第4列为N/A。
EMISSION (EN 55014-1: 2017)为Voltage fluctuations & flicker；第2列为EN 61000-3-3:2013+A1: 2019；第4列为PASS。
EMISSION (EN 55014-1: 2017)为IMMUNITY (EN 55014-2: 2015)。
EMISSION (EN 55014-1: 2017)为Description of Test Item；第2列为Basic Standard；第3列为PerformanceCriteria；第4列为Results。
EMISSION (EN 55014-1: 2017)为Electrostatic discharge (ESD)；第2列为EN 61000-4-2: 2009；第3列为B；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Radio-frequency,Continuous radiated disturbance；第2列为EN 61000-4-3: 2006+A2: 2010；第3列为A；第4列为N/A。
EMISSION (EN 55014-1: 2017)为Electrical fast transient (EFT)；第2列为EN 61000-4-4: 2012；第3列为B；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Surge (Input a.c. power ports)；第2列为EN 61000-4-5: 2014+A1：2017；第3列为B；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Radio-frequency,Continuous conducted disturbance；第2列为EN 61000-4-6: 2014；第3列为A；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Power frequency magnetic field；第2列为EN 61000-4-8: 2010；第3列为A；第4列为N/A。
EMISSION (EN 55014-1: 2017)为Voltage dips, 60% reduction；第2列为EN 61000-4-11:2004+A1：2017；第3列为C；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Voltage dips, 30% reduction；第2列为C；第3列为PASS。
EMISSION (EN 55014-1: 2017)为Voltage interruptions；第3列为C；第4列为PASS。
EMISSION (EN 55014-1: 2017)为N/A is an abbreviation for Not Applicable.。
表格2：
列包括：Test mode:。
Test mode:为Mode 1；第2列为Working；第3列为Record。
## General Performance Criteria
Examples of functions defined by the manufacturer to be evaluated during testing include, but are not limited to, the following:
— essential operational modes and states;
— tests of all peripheral access (hard disks, floppy disks, printers, keyboard, mouse, etc.);
— quality of software execution;
— quality of data display and transmission;
— quality of speech transmission.
## 1.2.1.Performance criterion A
The equipment shall continue to operate as intended without operator intervention. No degradation of performance or loss of function is allowed below a performance level specified by the manufacture when the equipment is used as intended. The performance level may be replaced by a permissible loss of performance. If the minimum performance level or the permissible performance loss is not specified by the manufacturer, then either of these may be deliver from the product description and documentation, and by what the user may reasonably expect from the equipment if used as intended.
## 1.2.2. Performance criterion B
After the test, the equipment shall continue to operate as intended without operator intervention. No degradation of performance or loss of function is allowed, after the application of the phenomena below a performance level specified by the manufacture, when the equipment is used as intended. The performance level may be replaced by a permissible loss of performance. T H
During the test, degradation of performance is allowed. However, no change of operation state or stored data is allowed to persist after the test.
If the minimum performance level (or the permissible performance loss) is not specified by the manufacturer, then either of these may be deliver from the product description and documentation, and by what the user may reasonably expect from the equipment if used as intended. H 1
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.