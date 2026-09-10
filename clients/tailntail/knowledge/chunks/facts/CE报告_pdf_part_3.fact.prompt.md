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

Document: CE报告.pdf [part 3]

Known glossary terms (reference these as subjects):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - HUT2012522-1EC — [concept] 测试报告编号HUT2012522-1EC
  - Positive — [concept] 测试结果为阳性（通过）
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - Factory — [concept] 工厂字段标签。
  - Fax — [concept] 传真
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Revision — [concept] aliases=Revisions 修订版本
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - Tools — [concept] 工具类设备，作为电磁兼容测试中的设备类别
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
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
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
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
  - TEL:0755-27999599 — [contact] aliases=TEL 公开联系方式：TEL=0755-27999599
  - FAX:0755-27999122 — [contact] aliases=FAX 公开联系方式：FAX=0755-27999122
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识
  - ARYA — [contact] 批准人员姓名
  - Telephone — [contact] 电话
  - Irence — [contact] 修订人Irence

---BEGIN DOCUMENT---
# EMC TEST REPORT
上文：atus-Part 2:Immunity-为Approved by (name+ Signature) .....:arya；第2列为HUT。
第2列为HUT。
EMC Test Report EN 55014-1:2017 Requirements for household appliances,electric tools and similar apparatus-Part 1:Emission EN 55014-2:2015 Requirements for household appliances,electric tools and similar apparatus-Part 2:Immunity-为Date of issue.......... .....:May 22, 2021。
# EMC TEST REPORT
上文：d similar apparatus-Part 2:Immunity-为Date of issue.......... .....:May 22, 2021。
表格2：
列包括：Test Report No. : HUT2012522-1EC、May 22, 2021 Date of issue。
Test Report No. : HUT2012522-1EC为Test Model. : P9-K-1。
Test Report No. : HUT2012522-1EC为EUT. : smart pet feeder；May 22, 2021 Date of issue为: Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Test Report No. : HUT2012522-1EC为Applicant... Address.. Telephone. Fax.. :1 Manufacturer...；May 22, 2021 Date of issue为: Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province。
Test Report No. : HUT2012522-1EC为Address.. Telephone. Fax. : 1；May 22, 2021 Date of issue为: Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province。
Test Report No. : HUT2012522-1EC为Factory... Address.. Telephone..... Fax..；May 22, 2021 Date of issue为: Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT HUT。
表格3：
列包括：Test Result according to the standards on page 8:、Positive。
## Revision History
表格：Revision Issue Date Revisions Revised By 000 May 22, 2021 Initial Issue Irence
表格1：
列包括：Revision、Issue Date、Revisions、Revised By。
Revision为000；Issue Date为May 22, 2021；Revisions为Initial Issue；Revised By为Irence。
## TABLE OF CONTENT
Page
1. SUMMARY OF STANDARDS AND RESULTS.. 
1.1. Description of Standards and Results. 
1.2. Description of Performance Criteria.. 
GENERAL INFORMATION.. 8 
2.1. Description of Device (EUT). 
2.2. Statement of the Measurement Uncertainty. 8 
2.3. Measurement Uncertainty.. 9 
3. MEASURING DEVICES AND TEST EQUIPMENT. 
. TEST RESULTS.... 12 
4.1. Power Line Conducted Emission Measurement.. 12 
4.2. Disturbance Power Measurement. 14 
4.3. Harmonic Current Emission Measurement. .16 
4.4. Voltage Fluctuation And Flicker Measurement 17 
4.5. Electrostatic Discharge Immunity Test. .18 
4.6. Electrical Fast Transient/Burst Immunity Test. 20 
4.7. Surge Immunity Test.. 22 
4.8. Injected Currents Susceptibility Test. 24 
4.9. Voltage Dips And Interruptions Test. .26 
ANNEX A.. .28 
ANNEX B.. .38
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.