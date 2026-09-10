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

Document: CE报告.pdf [part 36]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Tools — [concept] 工具类设备，作为电磁兼容测试中的设备类别
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Margin — [concept] 测量结果与限值之间的差值，单位为dB
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Note — [concept] 备注，用于补充说明测试细节
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HFrequencyMHz — [concept] aliases=FREQUENCYMHz 测试报告中的频率列标签，单位为MHz
  - Level — [concept] 电平字段，表示测量电平值
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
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
## 4.2.3. Disturbance Power Limits
All emanations from devices or system including any network of conductors and apparatus connected there to, shall not exceed the level of field strengths specified below:
表格：FrequencyMHz Limits dB(pW) Quasi-peak Value Average Value 30~300 45 Increasing Linearlywith Frequency to 55 35 Increasing Linearlywith Frequency to 45
表格：Household andsimilar appliances Tools 1 2 3 4 5 6 7 8 9 Frequency range Rated motor powernot exceeding 700W Rated motor powerabove 700 W andnot exceeding 1000W Rated motor powerabove 1000 W (MHz) dB (pW)Quasi-peak dB (pW)Average dB (pW)Quasi-peak dB(pW)Average dB (pW)Quasi-peak dB(pW)Average dB (pW)Quasi-peak dB(pW)Average Increasing linearly with the frequency from: 200 to300 0 to 10dB 0 to 10 dB 0 to 10 dB 0 to 10 dB NOTE 1 This table only applies if specified in 4.1.2.3.2.NOTE 2 The measured result at a particular frequency shall be less than the relevant limit minus thecorresponding margin (at that frequency).
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.