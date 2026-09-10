You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: FCC报告.pdf [part 12]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - PETOOL — [product] 被测设备的商标名称。
  - 1A — [concept] 1安培电流额定值
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - MHz — [concept] 兆赫兹，频率单位
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

---BEGIN DOCUMENT---
## 1.1. Description of Standards and Results
The EUT have been tested according to the applicable standards as referenced below.
表格：EMISSION Description of Test Item Standard Limits Results Conducted disturbanceat mains terminals FCC 47 CFR PART 15 Subpart B Class B PASS Radiated disturbance FCC 47 CFR PART 15 Subpart B Class B PASS N/A is an abbreviation for Not Applicable.
表格：Test mode: Mode 1 Working Record
表格1：
列包括：EMISSION。
EMISSION为Description of Test Item；第2列为Standard；第3列为Limits；第4列为Results。
EMISSION为Conducted disturbanceat mains terminals；第2列为FCC 47 CFR PART 15 Subpart B；第3列为Class B；第4列为PASS。
EMISSION为Radiated disturbance；第2列为FCC 47 CFR PART 15 Subpart B；第3列为Class B；第4列为PASS。
EMISSION为N/A is an abbreviation for Not Applicable.。
表格2：
列包括：Test mode:。
Test mode:为Mode 1；第2列为Working；第3列为Record。
## 2.1. Description of Device (EUT)
EUT : smart pet feeder
Trade Mark : petool
Test Model ：P9-K-1
Power Supply : DC 5V, 1A
EUT Clock Frequency:≤15MHz
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.