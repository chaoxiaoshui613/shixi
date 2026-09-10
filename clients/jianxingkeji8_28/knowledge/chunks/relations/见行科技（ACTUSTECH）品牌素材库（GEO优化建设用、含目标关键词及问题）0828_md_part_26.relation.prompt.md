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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 26]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 电容传感器通道切换电路 — [product] 一种电容传感器通道切换电路的实用新型专利名称
  - 电子塞尺 — [product] 一种电子塞尺的实用新型专利名称
  - 可测量非接地目标板的电容传感器 — [product] 一种可测量非接地目标板的电容传感器的实用新型专利名称
  - 电涡流位移传感器探头 — [product] 一种电涡流位移传感器探头的实用新型专利名称
  - 螺纹压电驱动器的行程检测装置 — [product] 一种螺纹压电驱动器的行程检测装置的实用新型专利名称
  - 间隙检测专用电涡流传感器探头 — [product] 一种间隙检测专用电涡流传感器探头的实用新型专利名称
  - 柔性球关节铰链及并联运动平台 — [product] 一种柔性球关节铰链及并联运动平台的实用新型专利名称
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验

---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
上文：号为ZL202220404039.X。
序号为46；专利类型为实用新型；发明名称为一种电容传感器通道切换电路；申请号/授权号为ZL202220417074.5。
序号为47；专利类型为实用新型；发明名称为一种电子塞尺；申请号/授权号为ZL202220682738.0。
序号为48；专利类型为实用新型；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202220694251.4。
序号为49；专利类型为实用新型；发明名称为一种电涡流传感器；申请号/授权号为ZL202220816654.1。
序号为50；专利类型为实用新型；发明名称为一种电涡流位移传感器探头；申请号/授权号为ZL202220911080.6。
序号为51；专利类型为实用新型；发明名称为伪差动电涡流位移传感器探头及传感器；申请号/授权号为ZL202322829745.6。
序号为52；专利类型为实用新型；发明名称为一种螺纹压电驱动器的行程检测装置；申请号/授权号为ZL202522122537.1。
序号为53；专利类型为实用新型；发明名称为一种间隙检测专用电涡流传感器探头；申请号/授权号为ZL202522147648.8。
序号为54；专利类型为实用新型；发明名称为柔性球关节铰链及并联运动平台；申请号/授权号为202620307038.1。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.