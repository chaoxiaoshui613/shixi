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

Document: CE报告.pdf [part 56]

Known glossary terms (extract relations ONLY between these):
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - dBpW — [concept] 分贝（皮瓦），用于表示功率的测量单位
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - Margin — [concept] 测量结果与限值之间的差值，单位为dB
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - EN5501 — [concept] 电磁兼容性测试标准编号
  - EN55014 — [concept] 电磁兼容测试标准编号
  - dB — [acronym] 分贝，增益或衰减单位
  - 5X — [concept] 测试配置标识
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - ANome — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - DibutylphthalateDBP — [concept] aliases=DBP,Dibutylphthalate 邻苯二甲酸二丁酯，一种增塑剂，RoHS限制物质之一
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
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
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 12.59:40.00-27.41 — [contact] aliases=12.59 公开联系方式：12.59=40.00-27.41

---BEGIN DOCUMENT---
## A.1 POWER LINE CONDUCTED EMISSION MEASUREMENT
上文：6 33.82 20.24 54.06 60.00 -5.94 QP 12 25.1926 19.52 20.22 39.74 50.00 -10.26 AVG
表格：Environmental Conditions: 23.3℃, 53.7% RH Test Voltage: DC Test Model: P9-K-1 Test Mode: Mode 1 Test Engineer: kelly chen Detailed results are shown below EN5501 4-1 Clamp(QP) EN55014 -1 Clamp(AVG) 5X NA WN ANome 12 57.00 84.00 111.00 138.00 (MHz) No. Frequency Reading Correct Result Limit Margin Remark (MHz) (dBpW) (dB) (dBpW) (dBpW) (dB) 1 46.9200 4.18 10.84 15.02 45.63 -30.61 QP 2 49.2000 -8.24 10.88 2.64 35.71 -33.07 AVG 3 94.6800 18.35 11.45 29.80 47.40 -17.60 QP 4 95.8800 2.13 11.40 13.53 37.44 -23.91 AVG 5 135.7200 12.59 11.99 24.58 48.92 -24.34 QP 6 139.0800 -3.31 11.92 8.61 39.04 -30.43 AVG 7 168.1200 4.55 11.92 16.47 50.12 -33.65 QP 8 169.9800 -7.27 11.90 4.63 40.18 -35.55 AVG 9 194.3400 4.87 11.53 16.40 51.09 -34.69 QP 10 197.7600 -10.18 11.71 1.53 41.21 -39.68 AVG 11 221.3400 2.12 10.82 12.94 52.09 -39.15 QP 12 224.4600 -9.36 10.79 1.43 42.20 -40.77 AVG
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.