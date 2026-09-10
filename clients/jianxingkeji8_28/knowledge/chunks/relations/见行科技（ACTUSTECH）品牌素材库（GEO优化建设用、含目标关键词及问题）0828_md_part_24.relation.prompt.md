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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 24]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 压电差动快摆镜及其预紧装置和预紧装配方法 — [product] 一种压电差动快摆镜及其预紧装置和预紧装配方法的发明专利名称
  - 光栅传感器性能参数实验研究的装置 — [product] 一种用于光栅传感器性能参数实验研究的装置发明专利名称
  - 电涡流传感器的温度漂移自动校正方法 — [product] 一种电涡流传感器温度漂移自动校正方法的发明专利名称
  - 电涡流位移传感器温度漂移系数的测量装置 — [product] 一种电涡流位移传感器温度漂移系数测量装置的发明专利名称
  - 基于电涡流传感器的导电膜厚度测量系统及方法 — [product] 一种基于电涡流传感器的导电膜厚度测量系统及方法的发明专利名称
  - 压电马达 — [product] 一种压电马达的发明专利名称
  - 集成高精度电容位移传感器的压电驱动机械式移相器 — [product] 一种集成高精度电容位移传感器的压电驱动机械式移相器的发明专利名称
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 移相器 — [concept] 一种电子器件，用于调整信号相位

---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
上文：；申请号/授权号为ZL202210309561.4。
序号为16；专利类型为发明；发明名称为一种压电驱动装置；申请号/授权号为ZL202510422224.X。
序号为17；专利类型为发明；发明名称为一种螺纹电机的行程检测装置；申请号/授权号为ZL202510875586.4。
序号为18；专利类型为发明；发明名称为一种多模态驱动控制的多定子压电马达；申请号/授权号为ZL202511500847.0。
序号为19；专利类型为发明；发明名称为一种基于夹紧驱动一体化的止回退压电旋转马达；申请号/授权号为ZL202511508610.7。
序号为20；专利类型为发明；发明名称为一种双自由度谐振惯性冲击压电马达；申请号/授权号为ZL202511517231.4。
序号为21；专利类型为发明；发明名称为一种基于电涡流差动非线性效应的四象限跟踪定位传感器；申请号/授权号为ZL202511662021.4。
序号为22；专利类型为发明；发明名称为一种半导体制造用低频谐振型压电电机；申请号/授权号为202511888253.1。
序号为23；专利类型为发明；发明名称为一种行程检测模块及螺纹压电驱动组件；申请号/授权号为202511908159.8。
序号为24；专利类型为发明；发明名称为一种压电驱动器的行程检测装置；申请号/授权号为202511923602.9。
序号为25；专利类型为发明；发明名称为压电差动快摆镜及其预紧装置和预紧装配方法；申请号/授权号为202511954780.8。
序号为26；专利类型为发明；发明名称为一种光栅传感器性能参数实验研究的装置；申请号/授权号为202610180528.4。
序号为27；专利类型为发明；发明名称为一种电涡流传感器的温度漂移自动校正方法；申请号/授权号为201310396067.7。
序号为28；专利类型为发明；发明名称为一种电涡流位移传感器温度漂移系数的测量装置；申请号/授权号为201310740208.2。
序号为29；专利类型为发明；发明名称为基于电涡流传感器的导电膜厚度测量系统及方法；申请号/授权号为201410412326.5。
序号为30；专利类型为发明；发明名称为一种压电马达；申请号/授权号为201510895564.0。
序号为31；专利类型为发明；发明名称为一种集成高精度电容位移传感器的压电驱动机械式移相器；申请号/授权号为202410162812.X。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.