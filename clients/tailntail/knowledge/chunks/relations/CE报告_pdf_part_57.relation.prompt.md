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

Document: CE报告.pdf [part 57]

Known glossary terms (extract relations ONLY between these):
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - Margin — [concept] 测量结果与限值之间的差值，单位为dB
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - Pol — [concept] 极性字段，表示测试极性
  - dB — [acronym] 分贝，增益或衰减单位
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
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
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## A.1 POWER LINE CONDUCTED EMISSION MEASUREMENT
上文：0 2.12 10.82 12.94 52.09 -39.15 QP 12 224.4600 -9.36 10.79 1.43 42.20 -40.77 AVG
表格1：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Pol:；23.3℃, 53.7% RH为Line。
Environmental Conditions:为Detailed results are shown below。
第20列为EN 550；第21列为14-1(QP)。
第8列为EN 550-；第9列为1 (AX)。
第10列为12。
第4列为2；第22列为10。
第4列为0.500 0.800；第5列为(MHz) 5.000。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第6列为Correct；第7列为Result；第8列为Limit；第9列为Margin；第10列为Remark。
第3列为(MHz)；第4列为(dBuV)；第6列为(dB)；第7列为(dBuV)；第8列为(dBuV)；第9列为(dB)。
23.3℃, 53.7% RH为1；第3列为0.2266；第4列为22.16；第6列为19.21；第7列为41.37；第8列为62.57；第9列为-21.20；第10列为QP。
23.3℃, 53.7% RH为2；第3列为0.2341；第4列为10.56；第6列为19.21；第7列为29.77；第8列为54.19；第9列为-24.42；第10列为AVG。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.