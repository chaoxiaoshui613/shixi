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

Document: ROHS报告.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Disclaimer — [concept] 免责声明，声明责任归属的条款
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 2. TEST DATA SUMMARY
上文：ements. Disclaimer:
The integration report is not equivalent to the test report.
HUTdoes not shoulder responsibility for the authenticity of all the test data listed in integration report, which are submitted by the applicants.
The applicants are responsible for all legal obligation caused by the inaccuracy and invalidity of the original report. If this disclaimer contradicts any other terms and conditions of HUT, this disclaimer will prevail. T
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.