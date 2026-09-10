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

Document: ROHS报告.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - Button — [product] 按钮，送检样品的部件名称
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Diode — [product] 二极管，送检样品的部件名称
  - PCB — [product] aliases=PrintedCircuitBoard 印刷电路板，送检样品的部件名称
  - SGS — [concept] aliases=SocieteGeneraledeSurveillance 瑞士通用公证行，一家国际检测认证机构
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
## 1. LISTS
表格：No. Part Name Report No. 1 Black plastic shell SGS EH266328 2 white plastic SGS SH8078290-1/CHEM 3 Button SGS CANEC090068801 4 metal spring SGS CANEC091263356 5 IC SGS CANEC0801173702 6 Diode SGS SH7093218/CHEM 7 Chips of resistance SGS SH8078290-1/CHEM 8 Chips of capacitance SGS GZ0901009418/CHEM 9 PCB SGS GZ0903037330/CHEM
表格1：
列包括：No.、Part Name、Report No.。
No.为1；Part Name为Black plastic shell；Report No.为SGS EH266328。
No.为2；Part Name为white plastic；Report No.为SGS SH8078290-1/CHEM。
No.为3；Part Name为Button；Report No.为SGS CANEC090068801。
No.为4；Part Name为metal spring；Report No.为SGS CANEC091263356。
No.为5；Part Name为IC；Report No.为SGS CANEC0801173702。
No.为6；Part Name为Diode；Report No.为SGS SH7093218/CHEM。
No.为7；Part Name为Chips of resistance；Report No.为SGS SH8078290-1/CHEM。
No.为8；Part Name为Chips of capacitance；Report No.为SGS GZ0901009418/CHEM。
No.为9；Part Name为PCB；Report No.为SGS GZ0903037330/CHEM。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.