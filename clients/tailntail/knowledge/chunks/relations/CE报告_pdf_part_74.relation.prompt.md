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

Document: CE报告.pdf [part 74]

Known glossary terms (extract relations ONLY between these):
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - NA — [acronym] 不适用标记
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - L-N — [concept] 火线与零线之间的测试
  - L-PE — [concept] 火线与保护接地线之间的测试
  - N-PE — [concept] 零线与保护接地线之间的测试
  - L-N-PE — [concept] 火线、零线与保护接地线之间的测试
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
上文：ts为N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为PE。
Electrical Fast Transient/Burst Test Results为L-N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为L-PE。
Electrical Fast Transient/Burst Test Results为N-PE。
Electrical Fast Transient/Burst Test Results为L-N-PE。
Electrical Fast Transient/Burst Test Results为Signal Line。
Electrical Fast Transient/Burst Test Results为I/O Cable；第2列为H。
Electrical Fast Transient/Burst Test Results为Note: HUT HUT HUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTIUTHUTHUTHUT。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.