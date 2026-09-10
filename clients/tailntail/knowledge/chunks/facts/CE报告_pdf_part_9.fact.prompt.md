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

Document: CE报告.pdf [part 9]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - HorizontalCouplingPlane — [concept] aliases=HCP 水平耦合平面的缩写，用于间接放电测试。
  - controllines — [concept] 控制线，用于传输控制信号的线路
  - Duration — [concept] 持续时间，指电压暂降或中断的时长
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - Pol — [concept] 极性字段，表示测试极性
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Polarity — [concept] 极性，测试记录中的字段标签
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Distance — [concept] 测试距离，通常为3米
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - TEL:0755-27999599 — [contact] aliases=TEL 公开联系方式：TEL=0755-27999599

---BEGIN DOCUMENT---
## 4.5.3.1.Severity level
表格：Level Test VoltageContact Discharge (KV) Test VoltageAir Discharge (KV) 1. ±2 ±2 2. ±4 ±4 3. ±6 ±8 4. ±8 ±15 X Special Special
表格1：
列包括：Level、Test VoltageContact Discharge (KV)、Test VoltageAir Discharge (KV)。
Level为1.；Test VoltageContact Discharge (KV)为±2；Test VoltageAir Discharge (KV)为±2。
Level为2.；Test VoltageContact Discharge (KV)为±4；Test VoltageAir Discharge (KV)为±4。
Level为3.；Test VoltageContact Discharge (KV)为±6；Test VoltageAir Discharge (KV)为±8。
Level为4.；Test VoltageContact Discharge (KV)为±8；Test VoltageAir Discharge (KV)为±15。
Level为X；Test VoltageContact Discharge (KV)为Special；Test VoltageAir Discharge (KV)为Special。
## 4.5.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.5.1.
## 4.5.5. Operating Condition of EUT
Same as conducted emission measurement, which is listed in Section 4.1.4, except the test set up replaced by Section 4.5.1.
## 4.6.6.1.Air Discharge
This test is done on a non-conductive surface. The round discharge tip of the discharge electrode shall be approached as fast as possible to touch the EUT. After each discharge, the discharge electrode shall be removed from the EUT. The generator is then re-triggered for a new single discharge and repeated 10 times for each pre-selected test point. This procedure shall be repeated until all the air discharge completed.
## 4.5.6.2. Contact Discharge
All the procedure shall be same as Section 4.5.6.1. except that the tip of the discharge electrode shall touch the EUT before the discharge switch is operated.
## 4.5.6.3. Indirect Discharge For Horizontal Coupling Plane
At least 10 single discharges (in the most sensitive polarity) shall be applied at the front edge of each HCP opposite the center point of each unit (if applicable) of the EUT and 0.1m from the front of the EUT. The long axis of the discharge electrode shall be in the plane of the HCP and perpendicular to its front edge during the discharge.
## 4.5.6.4. Indirect Discharge For Vertical Coupling Plane
At least 10 single discharges (in the most sensitive polarity) shall be applied to the center of one vertical edge of the coupling plane. The coupling plane, of dimensions 0.5m X 0.5m, is placed parallel to, and positioned at a distance of 0.1m from the EUT. Discharges shall be applied to the coupling plane, with this plane in sufficient different positions that the four faces of the EUT are completely illuminated.
## 4.5.7. Test Results
PASS.
Refer to attached Annex A.5
## 4.6. Electrical Fast Transient/Burst Immunity Test
4.6.1. Block Diagram of Test Setup
## 4.6.2. Test Standard
EN 55014-2: 2015 (EN 61000-4-4: 2012, Severity Level: Level 2: 1KV)
## 4.7.3.1.Severity level
表格：Open Circuit Output Test Voltage ± 10% LevelH On Power SupplyLines On I/O (Input/Output)Signal data and controllines 1. 0.50KV 0.25KV 2. 1.00KV 0.50KV 3. 2.00KV 1.00KV 4. 4.00KV 2.00KV X Special Special
4.6.3.2.Performance criterion: B
表格1：
列包括：Open Circuit Output Test Voltage ± 10%。
Open Circuit Output Test Voltage ± 10%为LevelH；第2列为On Power SupplyLines；第3列为On I/O (Input/Output)Signal data and controllines。
Open Circuit Output Test Voltage ± 10%为1.；第2列为0.50KV；第3列为0.25KV。
Open Circuit Output Test Voltage ± 10%为2.；第2列为1.00KV；第3列为0.50KV。
Open Circuit Output Test Voltage ± 10%为3.；第2列为2.00KV；第3列为1.00KV。
Open Circuit Output Test Voltage ± 10%为4.；第2列为4.00KV；第3列为2.00KV。
Open Circuit Output Test Voltage ± 10%为X；第2列为Special；第3列为Special。
## 4.6.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.6.1.
## 4.6.5. Operating Condition of EUT
4.6.5.1. Setup the EUT as shown in Section 4.6.1. 
4.6.5.2.Turn on the power of all equipments. 
4.6.5.3.Let the EUT work in test Mode 1 and measure it.
## 4.6.6. Test Procedure
The EUT is put on the table which is 0.8 meter high above the ground. This reference ground plane shall project beyond the EUT by at least 0.1m on all sides and the minimum distance between EUT and all other conductive structure, except the ground plane beneath the EUT, shall be more than 0.5m.
4.6.6.1. For input and output AC power ports:
The EUT is connected to the power mains by using a coupling device which couples the EFT interference signal to AC power lines. Both polarities of the test voltage should be applied during compliance test and the duration of the test is 2 mins.
4.6.6.2. For signal lines and control lines ports:
No l/O ports. It's unnecessary to test.
4.6.6.3. For DC output line ports:
No DC output ports. It's unnecessary to test
## 4.6.7. Test Results
PASS.
Refer to attached Annex A.6
## 4.7.2. Test Standard
EN 55014-2: 2015
(EN 61000-4-5: 2014+A1: 2017, Severity Level: Level 2, Line to Line: 1.0KV; Level 3: Line to Ground: 2.0KV)
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.