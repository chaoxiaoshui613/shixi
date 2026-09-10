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

Document: CE报告.pdf [part 50]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - MHz — [concept] 兆赫兹，频率单位
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - 3m — [concept] 3米，测试距离
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 4.8.6. Test Procedure
4.8.6.1. Set up the EUT, CDN and test generators as shown on Section 4.8.1.
4.8.6.2.Let the EUT work in test mode and measure it.
4.8.6.3. The EUT are placed on an insulating support 0.1m high above a ground reference plane. CDN (coupling and decoupling device) is placed on the ground plane about 0.3m from EUT. Cables between CDN and EUT are as short as possible, and their height above the ground reference plane shall be between 30 and 50 mm (where possible).
4.8.6.4. The disturbance signal described below is injected to EUT through CDN. 4.8.6.5. The EUT operates within its operational mode(s) under intended climatic conditions after power on.
4.8.6.6. The frequency range is swept from 150kHz to 230MHz using 3V signal level, and with the disturbance signal 80% amplitude modulated with a 1kHz sine wave.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.