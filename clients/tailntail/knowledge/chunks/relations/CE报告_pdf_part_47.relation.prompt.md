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

Document: CE报告.pdf [part 47]

Known glossary terms (extract relations ONLY between these):
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Level — [concept] 电平字段，表示测量电平值
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 4.8.3.1.Severity level
表格：Severity Level Open-Circuit Test Voltage(KV) 1 0.5 2 1.0 3 2.0 4 4.0 X Special
表格1：
列包括：Severity Level、Open-Circuit Test Voltage(KV)。
Severity Level为1；Open-Circuit Test Voltage(KV)为0.5。
Severity Level为2；Open-Circuit Test Voltage(KV)为1.0。
Severity Level为3；Open-Circuit Test Voltage(KV)为2.0。
Severity Level为4；Open-Circuit Test Voltage(KV)为4.0。
Severity Level为X；Open-Circuit Test Voltage(KV)为Special。
## 4.7.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.7.1.
## 4.7.5. Operating Condition of EUT
4.7.5.1. Setup the EUT as shown in Section 4.7.1. 
4.7.5.2.Turn on the power of all equipments. HUT 
4.7.5.3.Let the EUT work in test Mode 1 and measure it.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.