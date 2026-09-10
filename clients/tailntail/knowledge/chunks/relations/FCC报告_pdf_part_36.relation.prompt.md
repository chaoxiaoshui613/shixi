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

Document: FCC报告.pdf [part 36]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - PASS — [concept] 通过，测试结果判定
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - dB — [acronym] 分贝，增益或衰减单位
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Comment — [concept] 备注，指测试记录中的注释字段
  - Level — [concept] 电平字段，表示测量电平值
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Distance — [concept] 测试距离，通常为3米
  - Over — [concept] 超限值，指测量值与限值的差值
  - 3m — [concept] 3米，测试距离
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
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 21.76:40.00-18.24 — [contact] aliases=21.76 公开联系方式：21.76=40.00-18.24
  - 22.86:40.00-17.14 — [contact] aliases=22.86 公开联系方式：22.86=40.00-17.14
  - 12.59:40.00-27.41 — [contact] aliases=12.59 公开联系方式：12.59=40.00-27.41
  - 11.83:43.50-31.67 — [contact] aliases=11.83 公开联系方式：11.83=43.50-31.67
  - 16.04:43.50-27.46 — [contact] aliases=16.04 公开联系方式：16.04=43.50 -27.46
  - 19.16:46.00-26.84 — [contact] aliases=19.16 公开联系方式：19.16=46.00 -26.84

---BEGIN DOCUMENT---
## PASS.
上文：zontal；Test Mode为Distance；Mode 1为3m。
Test Model为Test Engineer；P9-K-1为kelly chen。
表格4：
列包括：No. Mk. Freq.、Reading Level、Correct Factor、Measure- ment、Limit、Over。
No. Mk. Freq.为MHz；Reading Level为dBuV；Correct Factor为dB；Measure- ment为dBuV/m；Limit为dB/m；Over为dB；第7列为Detector；第8列为Comment。
No. Mk. Freq.为1 31.9243；Reading Level为9.07；Correct Factor为12.69；Measure- ment为21.76；Limit为40.00-18.24；第7列为QP。
No. Mk. Freq.为40.8433；Reading Level为10.16；Correct Factor为12.70；Measure- ment为22.86；Limit为40.00-17.14；第7列为QP。
No. Mk. Freq.为3 63.4047；Reading Level为1.00；Correct Factor为11.59；Measure- ment为12.59；Limit为40.00-27.41；第7列为QP。
No. Mk. Freq.为4 121.3728；Reading Level为-2.48；Correct Factor为14.31；Measure- ment为11.83；Limit为43.50-31.67；第7列为QP。
No. Mk. Freq.为5 159.6325；Reading Level为0.38；Correct Factor为15.66；Measure- ment为16.04；Limit为43.50 -27.46；第7列为QP。
No. Mk. Freq.为6 235.0289；Reading Level为-1.06；Correct Factor为20.22；Measure- ment为19.16；Limit为46.00 -26.84；第7列为QP。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.