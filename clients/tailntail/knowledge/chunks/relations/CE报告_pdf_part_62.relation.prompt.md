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

Document: CE报告.pdf [part 62]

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
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 12.59:40.00-27.41 — [contact] aliases=12.59 公开联系方式：12.59=40.00-27.41

---BEGIN DOCUMENT---
## A.1 POWER LINE CONDUCTED EMISSION MEASUREMENT
上文：3.7% RH为3；第3列为94.6800；第4列为18.35；第5列为11.45；第6列为29.80；第7列为47.40；第8列为-17.60；第9列为QP。
23.3℃, 53.7% RH为4；第3列为95.8800；第4列为2.13；第5列为11.40；第6列为13.53；第7列为37.44；第8列为-23.91；第9列为AVG。
23.3℃, 53.7% RH为5；第3列为135.7200；第4列为12.59；第5列为11.99；第6列为24.58；第7列为48.92；第8列为-24.34；第9列为QP。
23.3℃, 53.7% RH为6；第3列为139.0800；第4列为-3.31；第5列为11.92；第6列为8.61；第7列为39.04；第8列为-30.43；第9列为AVG。
23.3℃, 53.7% RH为7；第3列为168.1200；第4列为4.55；第5列为11.92；第6列为16.47；第7列为50.12；第8列为-33.65；第9列为QP。
23.3℃, 53.7% RH为8；第3列为169.9800；第4列为-7.27；第5列为11.90；第6列为4.63；第7列为40.18；第8列为-35.55；第9列为AVG。
23.3℃, 53.7% RH为9；第3列为194.3400；第4列为4.87；第5列为11.53；第6列为16.40；第7列为51.09；第8列为-34.69；第9列为QP。
23.3℃, 53.7% RH为10；第3列为197.7600；第4列为-10.18；第5列为11.71；第6列为1.53；第7列为41.21；第8列为-39.68；第9列为AVG。
23.3℃, 53.7% RH为11；第3列为221.3400；第4列为2.12；第5列为10.82；第6列为12.94；第7列为52.09；第8列为-39.15；第9列为QP。
23.3℃, 53.7% RH为12；第3列为224.4600；第4列为-9.36；第5列为10.79；第6列为1.43；第7列为42.20；第8列为-40.77；第9列为AVG。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.