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

Document: FCC报告.pdf [part 29]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Note — [concept] 备注，用于补充说明测试细节
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HFrequencyMHz — [concept] aliases=FREQUENCYMHz 测试报告中的频率列标签，单位为MHz
  - Level — [concept] 电平字段，表示测量电平值
  - DISTANCEMeters — [concept] 距离（米），测量中仪器与设备之间的距离
  - Distance — [concept] 测试距离，通常为3米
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
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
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
## 3.2.3. Radiated Emission Limit (Class B)
上文：3000~6000 3 74 42 ***Note: The lower limit applies at the transition frequency.
表格1：
列包括：FREQUENCYMHz、DISTANCEMeters、FIELD STRENGTHS LIMIT。
FREQUENCYMHz为μV/m；DISTANCEMeters为dB(μV)/m。
FREQUENCYMHz为30~88；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为100；第4列为40。
FREQUENCYMHz为88~216；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为150；第4列为43.5。
FREQUENCYMHz为216~960；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为200；第4列为46。
FREQUENCYMHz为960~1000；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为500；第4列为54。
FREQUENCYMHz为Remark: (1) Emission level (dB)μV = 20 log Emission level μV/m(2) The smaller limit shall apply at the cross point between twofrequency bands.(3) Distance is the distance in meters between the measuringinstrument, antenna and the closest point of any part of thedevice or system.。
FREQUENCYMHz为Limits for Radiated Emission Above 1GHz。
FREQUENCYMHz为Frequency(MHz)；DISTANCEMeters为Distance(Meters)；FIELD STRENGTHS LIMIT为Peak Limit(dBμV/m)；第4列为Average Limit(dBμV/m)。
FREQUENCYMHz为1000~3000；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为70；第4列为42~35。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.