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

Document: ROHS报告.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Over — [concept] 超限值，指测量值与限值的差值
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## Report on the submitted samples said to be:
上文：ctive (EU)2015/863 amending Annex Il to Directive 2011/65/EU.
Written By: oryo n
The Test Report is issued by the Company subject to its General Conditions of Service printed overleaf. Attention is drawn to the limitations of liability, indemnification and jurisdictional issues defined therein. The results shown in this test report refer only to the sample(s) tested unless otherwise stated. This Test Report cannot be reproduced, except in full, without prior written permission of the Company.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.