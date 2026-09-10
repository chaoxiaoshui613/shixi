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

Document: FCC报告.pdf [part 31]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - MHz — [concept] 兆赫兹，频率单位
  - Pol — [concept] 极性字段，表示测试极性
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - L — [concept] 火线
  - N — [concept] 零线
  - bandwidth — [concept] 带宽，测试接收机的设置参数
  - Level — [concept] 电平字段，表示测量电平值
  - turntable — [concept] 转台，用于放置EUT并旋转以确定最大发射电平的位置
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 3.2.6. Test Procedure
EUT and its simulators are placed on a turntable, which is 0.8 meter high above ground. The turntable can rotate 360 degrees to determine the position of the maximum emission level. EUT is set 3.0 meters away from the receiving antenna, which is mounted on a antenna tower. The antenna can be moved up and down between 1.0 meter and 4 meters to find out the maximum emission level. Broadband antenna (calibrated by-log antenna) is used as receiving antenna. Both horizontal and vertical polarization of the antenna is set on measurement. In order to find the maximum emission levels, all of the interface cables must be manipulated according to ANSI C63.4-2014 on radiated emission measurement.
The bandwidth of the EMI test receiver is set at 120kHz, 300kHz.
The frequency range from 30MHz to 1000MHz is checked.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.