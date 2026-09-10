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
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 28]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 电涡流传感器状态校验仪校准规范 — [concept] 针对电涡流传感器状态校验仪的校准规范，属于国家标准。
  - 电涡流转速、位移复合式传感器校准规范 — [concept] 针对电涡流转速、位移复合式传感器的校准规范，属于国家标准。
  - 纳米技术-微纳米位移测量电涡流法 — [concept] 一项关于微纳米位移测量电涡流法的国家标准。
  - 纳米级电涡流位移传感器 — [concept] 一种具有纳米级分辨率的电涡流位移传感器，属于团体标准。
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验

---BEGIN DOCUMENT---
## 六、标准制定完整清单
表格1：
列包括：序号、标准名称、标准类别、标准号、发布日期、实施日期。
序号为1；标准名称为电涡流位移传感器；标准类别为企业标准；标准号为Q/JX12311-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为2；标准名称为电容位移传感器；标准类别为企业标准；标准号为Q/JX12312-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为3；标准名称为电涡流传感器状态校验仪校准规范；标准类别为国家标准；标准号为/；发布日期为2021-12-10；实施日期为2022-12-31。
序号为4；标准名称为电涡流转速、位移复合式传感器校准规范；标准类别为国家标准；标准号为MTC6-2023-03；发布日期为2023-06-13；实施日期为2025-06-30。
序号为5；标准名称为纳米技术-微纳米位移测量电涡流法；标准类别为国家标准；标准号为/；发布日期为初评审通过；实施日期为/。
序号为6；标准名称为纳米级电涡流位移传感器；标准类别为团体标准；标准号为T/AHMT 1-2025；发布日期为2025-09-19；实施日期为2025-09-19。
序号为7；标准名称为高精度传感器标定和测试技术规范 电涡流位移传感器；标准类别为团体标准；标准号为T/JQR 22-2026；发布日期为2026-04-27；实施日期为2026-05-04。
## 七、荣誉奖项完整清单
> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.