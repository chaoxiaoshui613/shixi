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

Document: FCC报告.pdf [part 21]

Known glossary terms (extract relations ONLY between these):
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Neutral — [concept] 中性线测试模式，表示在中性线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - Pol — [concept] 极性字段，表示测试极性
  - dB — [acronym] 分贝，增益或衰减单位
  - Humidity — [concept] 湿度，测试环境参数之一
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Comment — [concept] 备注，指测试记录中的注释字段
  - Phase — [concept] 相位测试模式，表示在相线上进行测量
  - Level — [concept] 电平字段，表示测量电平值
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Over — [concept] 超限值，指测量值与限值的差值
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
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
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## PASS.
上文：The test result please refer to the next page.
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions Pol 23.
2℃, 67.
2% RH Test Engineer kelly chen 30 100.
0 90 80 70 Line 30.
000 23.
2 60 50 FCC PART 15B(QP) 40 20 10 Level 43.
94 0.
0 0.
150 (MHz) Phase: Site LAB Limit: FCC PART 15B(QP) Humidity: 67.
2 % Note: Reading Correct No.
Mk.
Freq Measure Factor ment Limit Over dB dBuV dBu∨ dB Detector Comment MHz 0.
1724 1 10.
02 53.
96 2 0.
1768 37.
72 10.
02 47.
74 35.
71 10.
15 45.
86 3 0.
2894 10.
15 51.
21 AVG QP 4 0.
2940 41.
06 10.
16 49.
02 59.
92 -10.
90 5 0.
3119 6 0.
3165 34.
90 10.
16 41.
58 10.
17 45.
06 49.
80 -4.
74 AVG 7 0.
3480 8 0.
3524 34.
80 10.
17 51.
75 59.
01 -7.
26 QP 9 0.
4829 10 0.
4874 10.
19 44.
19 56.
29 10.
19 38.
82 46.
21 QP 34.
00 28.
63 11 0.
7258 33.
71 10.
29 10.
30 12 0.
7439 26.
58 Test Model Environmental Conditions Pol Test Mode Mode 1 23.
2℃, 67.
2% RH Neutral Test Engineer kelly chen 60 隔系 50 40 30 20 10 0.
0 0.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.