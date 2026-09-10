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

Document: CE报告.pdf [part 12]

Known glossary terms (extract relations ONLY between these):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - Positive — [concept] 测试结果为阳性（通过）
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Revision — [concept] aliases=Revisions 修订版本
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识
  - Irence — [contact] 修订人Irence

---BEGIN DOCUMENT---
# EMC TEST REPORT
上文：,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT HUT。
表格3：
列包括：Test Result according to the standards on page 8:、Positive。
## Revision History
表格：Revision Issue Date Revisions Revised By 000 May 22, 2021 Initial Issue Irence
表格1：
列包括：Revision、Issue Date、Revisions、Revised By。
Revision为000；Issue Date为May 22, 2021；Revisions为Initial Issue；Revised By为Irence。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.