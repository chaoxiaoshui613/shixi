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

Document: FCC报告.pdf [part 15]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - ConductedEmission — [concept] 传导发射，指设备通过电源线或信号线传导的电磁骚扰。
  - Expandeduncertainty — [concept] 扩展不确定度，用于表示测量结果的不确定度范围。
  - ExpandeduncertaintyUlab — [concept] aliases=Ulab 实验室扩展不确定度，用于表示实验室测量结果的扩展不确定度。
  - Ucispr — [acronym] CISPR规定的扩展不确定度，用于表示符合CISPR要求的扩展不确定度。
  - MHz — [concept] 兆赫兹，频率单位
  - dB — [acronym] 分贝，增益或衰减单位
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - EMF — [acronym] 电磁场测试，测量设备产生的电磁场强度
  - Level — [concept] 电平字段，表示测量电平值
  - MF — [product] 定位控制器制造商
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 2.3. Measurement Uncertainty
上文：e ± 0.510% N/A VoltageFluctuations& Flicker Voltage ± 0.510% N/A EMF ±21.59% N/A
表格1：
列包括：Test、Parameters、ExpandedUncertainty(Ulab)、ExpandedUncertainty(Ucispr)。
Test为ConductedEmission；Parameters为Level accuracy(9kHz to 150kHz)(150kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 2.63 dB± 2.35 dB；ExpandedUncertainty(Ucispr)为± 3.8 dB± 3.4 dB。
Test为Power Disturbance；Parameters为Level accuracy(30MHz to 300MHz)；ExpandedUncertainty(Ulab)为±2.90dB；ExpandedUncertainty(Ucispr)为± 4.5 dB。
Test为ElectromagneticRadiated Emission(3-loop)；Parameters为Level accuracy(9kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 3.60 dB；ExpandedUncertainty(Ucispr)为± 3.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(9kHz to 30MHz)；ExpandedUncertainty(Ulab)为± 3.68 dB；ExpandedUncertainty(Ucispr)为N/A。
Test为Radiated Emission；Parameters为Level accuracy(30MHz to 1000MHz)；ExpandedUncertainty(Ulab)为± 3.48 dB；ExpandedUncertainty(Ucispr)为± 5.3 dB。
Test为Radiated Emission；Parameters为Level accuracy(above 1000MHz)；ExpandedUncertainty(Ulab)为± 3.90 dB；ExpandedUncertainty(Ucispr)为± 5.2 dB。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.