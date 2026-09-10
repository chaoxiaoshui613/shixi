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

Document: CE报告.pdf [part 5]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - 1A — [concept] 1安培电流额定值
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - STC-02 — [product] 附加型号之一，用于标识设备的变体
  - STC-03 — [product] 附加型号之一，用于标识设备的变体
  - WFC-01 — [product] 附加型号之一，用于标识设备的变体
  - WFC-02 — [product] 附加型号之一，用于标识设备的变体
  - WFC-03 — [product] 附加型号之一，用于标识设备的变体
  - NFC-01 — [product] 附加型号之一，用于标识设备的变体
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - MHz — [concept] 兆赫兹，频率单位
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Over — [concept] 超限值，指测量值与限值的差值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - ISO — [acronym] 国际标准化组织认证，公司通过该认证
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 1.2.3. Performance criterion C
Loss of function is allowed, provided the function is self-recoverable, or can be restored by the operation of the controls by the user in accordance with the manufacture's instructions. 1
Functions, and/or information stored in non-volatile memory, or protected by a battery backup, shall not be loss.
## 2.1. Description of Device (EUT)
EUT : smart pet feeder
Trade Mark : N/A
Test Model : P9-K-1
Additional Model : STC-02, STC-03, WFC-01, WFC-02, WFC-03, NFC-01
Power Supply : DC 5V, 1A
EUT Clock Frequency : ≤15MHz
## 2.2. Statement of the Measurement Uncertainty
The data and results referenced in this document are true and accurate. The reader is cautioned that there may be errors within the calibration limits of the equipment and facilities. The measurement uncertainty was calculated for all measurements listed in this test report acc. To CISPR 16 – 4 “Specification for radio disturbance and immunity measuring apparatus and methods – Part 4: Uncertainty in EMC Measurements” and is documented in the HUT quality system acc. To DIN EN ISO/IEC 17025. Furthermore, component and process variability of devices similar to that tested may result in additional deviation. The manufacturer has the sole responsibility of continued compliance of the device.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.