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

Document: CE报告.pdf [part 21]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - 1A — [concept] 1安培电流额定值
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - STC-02 — [product] 附加型号之一，用于标识设备的变体
  - STC-03 — [product] 附加型号之一，用于标识设备的变体
  - WFC-01 — [product] 附加型号之一，用于标识设备的变体
  - WFC-02 — [product] 附加型号之一，用于标识设备的变体
  - WFC-03 — [product] 附加型号之一，用于标识设备的变体
  - NFC-01 — [product] 附加型号之一，用于标识设备的变体
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - MHz — [concept] 兆赫兹，频率单位
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Over — [concept] 超限值，指测量值与限值的差值
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.