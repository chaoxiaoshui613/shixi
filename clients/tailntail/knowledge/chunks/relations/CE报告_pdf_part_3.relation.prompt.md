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

Document: CE报告.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - P9-K-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-K-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03K — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-V-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03V — [product] 附加型号，智能宠物喂食器的其他型号
  - PETOOL — [product] 被测设备的商标名称。
  - 1A — [concept] 1安培电流额定值
  - Positive — [concept] 测试结果为阳性（通过）
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Trademark — [concept] 商标字段标签。
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识
  - ARYA — [contact] 批准人员姓名

---BEGIN DOCUMENT---
# EMC TEST REPORT
上文：dard.
EN IEC 61000-3-2:2019,EN 61000-3-3:2013+A1:2019 Test Report Foem No.
.
.
.
TRF Originator.
HUT.
TEMC.
00 SHENZHEN HUT TESTING TECHNOLOGY CO.
, LTD.
Test item Description.
.
smart pet feeder Trademark.
petool Model and/or type reference.
.
.
P9-K-1,P9-K-2, P9-K-3, PT03K.
P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V Rating(s).
.
DC 5V, 1A Result.
.
Positive Test by (name+ Signature) kelly HUT HUT Approved by (name+ Signature) .
.
.
.
.
:arya HUT HUT Date of issue.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
:May 22, 2021
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.