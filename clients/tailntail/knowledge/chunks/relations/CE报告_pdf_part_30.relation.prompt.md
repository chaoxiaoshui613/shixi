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

Document: CE报告.pdf [part 30]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - EZ-EMC — [product] EZ-EMC电磁干扰测试软件型号
  - ESPI — [product] R&S公司生产的EMI测试接收机型号
  - 50FP-006-H3B — [product] 6dB衰减器型号
  - PM6000 — [product] Voltech公司生产的功率分析仪测试系统型号
  - R&S — [acronym] aliases=Rohde&Schwarz 罗德与施瓦茨公司，测试设备制造商
  - EZ — [acronym] EMI测试软件制造商简称
  - Voltech — [product] 功率分析仪制造商
  - Clamp — [concept] 电磁兼容测量中使用的电流钳或电压钳
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - ESPI:101840 — [contact] aliases=ESPI 公开联系方式：ESPI=101840
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 4033:2020-07-22 — [contact] aliases=4033 公开联系方式：4033=2020-07-22
  - A126A1195:2020-06-22 — [contact] aliases=A126A1195,A2210177,A2210177:2020-06-22,EC0171014,EC0171014:2020-06-22,H3B,H3B:2020-06-22 公开联系方式：A126A1195=2020-06-22
  - PM6000:20000670053 — [contact] aliases=PM6000 公开联系方式：PM6000=20000670053
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 2.3. Measurement Uncertainty
上文：uipment；第3列为Manufacturer；第4列为Model No；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为EMI Test Software；第3列为EZ；第4列为EZ-EMC；第5列为1；第6列为N/A；第7列为N/A。
3.1.Conducted Disturbance为2；第2列为EMI Test Receiver；第3列为R&S；第4列为ESPI；第5列为101840；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3；第2列为Absorbing clamp；第3列为R&S；第4列为MDS 21；第5列为4033；第6列为2020-07-22；第7列为2021-07-21。
3.1.Conducted Disturbance为4；第2列为6dB Attenuator；第3列为1；第4列为1；第5列为50FP-006-H3B；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.3.Harmonic Current。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
3.1.Conducted Disturbance为1；第2列为Power Analyzer TestSystem；第3列为Voltech；第4列为PM6000；第5列为20000670053；第6列为2020-06-22；第7列为2021-06-21。
3.1.Conducted Disturbance为3.4.Voltage fluctuation and Flicker。
3.1.Conducted Disturbance为Item；第2列为Test Equipment；第3列为Manufacturer；第4列为Model No.；第5列为Serial No.；第6列为Last Cal.；第7列为Due Date。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.