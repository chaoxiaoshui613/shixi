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

Document: CE报告.pdf [part 58]

Known glossary terms (extract relations ONLY between these):
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - L — [concept] 火线
  - N — [concept] 零线
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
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

---BEGIN DOCUMENT---
## A.1 POWER LINE CONDUCTED EMISSION MEASUREMENT
上文：.7% RH为2；第3列为0.2341；第4列为10.56；第6列为19.21；第7列为29.77；第8列为54.19；第9列为-24.42；第10列为AVG。
23.3℃, 53.7% RH为3；第3列为0.4111；第4列为20.13；第6列为19.32；第7列为39.45；第8列为57.63；第9列为-18.18；第10列为QP。
23.3℃, 53.7% RH为4；第3列为0.4351；第4列为8.89；第6列为19.32；第7列为28.21；第8列为47.50；第9列为-19.29；第10列为AVG。
23.3℃, 53.7% RH为5；第3列为1.0186；第4列为18.48；第6列为19.26；第7列为37.74；第8列为56.00；第10列为-18.26；第11列为QP。
23.3℃, 53.7% RH为6；第3列为1.0411；第4列为6.65；第6列为19.27；第7列为25.92；第8列为46.00；第10列为-20.08；第11列为AVG。
23.3℃, 53.7% RH为7；第3列为1.8826；第4列为15.15；第6列为19.39；第7列为34.54；第8列为56.00；第10列为-21.46；第11列为QP。
23.3℃, 53.7% RH为8；第3列为1.8961；第4列为3.69；第6列为19.40；第7列为23.09；第8列为46.00；第10列为-22.91；第11列为AVG。
23.3℃, 53.7% RH为9；第3列为19.6396；第4列为28.41；第6列为20.30；第7列为48.71；第8列为60.00；第10列为-11.29；第11列为QP。
23.3℃, 53.7% RH为10；第3列为20.3280；第4列为12.88；第6列为20.30；第7列为33.18；第8列为50.00；第10列为-16.82；第11列为AVG。
23.3℃, 53.7% RH为11；第3列为23.5681；第4列为32.90；第6列为20.24；第7列为53.14；第8列为60.00；第10列为-6.86；第11列为QP。
23.3℃, 53.7% RH为12；第3列为24.2431；第4列为18.22；第6列为20.24；第7列为38.46；第8列为50.00；第10列为-11.54；第11列为AVG。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.