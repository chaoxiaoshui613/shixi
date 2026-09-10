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

Document: FCC报告.pdf [part 17]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - ESPI — [product] R&S公司生产的EMI测试接收机型号
  - ENV216 — [product] R&S公司生产的人工电源网络型号
  - MTS-IMP-136 — [product] SCHWARZBECK公司生产的10dB衰减器型号
  - R&S — [acronym] aliases=Rohde&Schwarz 罗德与施瓦茨公司，测试设备制造商
  - SCHWARZBECK — [product] 施瓦茨贝克公司，测试设备制造商
  - dB — [acronym] 分贝，增益或衰减单位
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - AUDIX — [product] EMI测试软件制造商
  - E3 — [product] AUDIX公司EMI测试软件的型号
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - ESPI:101840 — [contact] aliases=ESPI 公开联系方式：ESPI=101840
  - ENV216:101288 — [contact] aliases=ENV216 公开联系方式：ENV216=101288
  - 136:261115-001-0032 — [contact] aliases=136 公开联系方式：136=261115-001-0032
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 3.1.1. Test Equipment
表格：Item Equipment Manufacturer Model No. Serial No. Cal Date Due Date 1 EMI Test Software AUDIX E3 1 N/A N/A 2 EMI Test Receiver R&S ESPI 101840 2020-06-11 2021-06-10 3 Artificial Mains R&S ENV216 101288 2020-06-12 2021-06-11 4 10dB Attenuator SCHWARZBECK MTS-IMP-136 261115-001-0032 2020-06-11 2021-06-10
表格1：
列包括：Item、Equipment、Manufacturer、Model No.、Serial No.、Cal Date、Due Date。
Item为1；Equipment为EMI Test Software；Manufacturer为AUDIX；Model No.为E3；Serial No.为1；Cal Date为N/A；Due Date为N/A。
Item为2；Equipment为EMI Test Receiver；Manufacturer为R&S；Model No.为ESPI；Serial No.为101840；Cal Date为2020-06-11；Due Date为2021-06-10。
Item为3；Equipment为Artificial Mains；Manufacturer为R&S；Model No.为ENV216；Serial No.为101288；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为4；Equipment为10dB Attenuator；Manufacturer为SCHWARZBECK；Model No.为MTS-IMP-136；Serial No.为261115-001-0032；Cal Date为2020-06-11；Due Date为2021-06-10。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.