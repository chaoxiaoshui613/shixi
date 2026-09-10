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

Document: CE报告.pdf [part 32]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - CDN-M2+M3 — [product] FRANKONIA公司生产的耦合去耦网络型号
  - DAM25W — [product] FRANKONIA公司生产的6dB衰减器型号
  - VDG-1105G — [product] 型号为VDG-1105G的电压暂降和上升发生器设备
  - FRANKONIA — [product] 弗兰科尼亚，测试设备制造商名称
  - 3CTEST — [product] 三C测试，测试设备制造商名称
  - dB — [acronym] 分贝，增益或衰减单位
  - CIT-10 — [product] 模拟器型号，由FRANKONIA制造
  - CDN-M2 — [product] 耦合去耦网络型号，由EMTEST制造
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - Unit — [concept] 测试项目的单位标识
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - A126A1195:2020-06-22 — [contact] aliases=A126A1195,A2210177,A2210177:2020-06-22,EC0171014,EC0171014:2020-06-22,H3B,H3B:2020-06-22 公开联系方式：A126A1195=2020-06-22
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - DAM25W:1172040 — [contact] aliases=DAM25W 公开联系方式：DAM25W=1172040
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

---BEGIN DOCUMENT---
## 2.3. Measurement Uncertainty
上文：ipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Immunity SimulativeGenerator；第3列为EM test；第4列为UCS500 M4；第5列为0101-34；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.8.Conducted Susceptibility。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Simulator；第3列为FRANKONIA；第4列为CIT-10/75；第5列为A126A1195；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为2；第2列为CDN；第3列为FRANKONIA；第4列为CDN-M2+M3；第5列为A2210177；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3；第2列为6dB Attenuator；第3列为FRANKONIA；第4列为DAM25W；第5列为1172040；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.9.Voltage Dips。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Voltage dips and upgenerator；第3列为3CTEST；第4列为VDG-1105G；第5列为EC0171014；第6列为2020-06-22；第7列为2021-06-21。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.