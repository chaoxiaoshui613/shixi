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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 25]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 集成高精度电容位移传感器的压电驱动机械式移相器 — [product] 一种集成高精度电容位移传感器的压电驱动机械式移相器的发明专利名称
  - 基于纵向莫尔条纹相关计算的光栅位移传感器 — [product] 一种基于纵向莫尔条纹相关计算的光栅位移传感器的发明专利名称
  - 基于莫尔条纹相关计算的光栅位移传感器调试方法 — [product] 一种基于莫尔条纹相关计算的光栅位移传感器调试方法的发明专利名称
  - 基于压电位移台的高稳定性闭环测量系统 — [product] 一种基于压电位移台的高稳定性闭环测量系统的发明专利名称
  - 雅各布天梯 — [product] 一种名为雅各布天梯的实用新型专利名称
  - 高精度的正弦波信号发生电路 — [product] 一种高精度的正弦波信号发生电路的实用新型专利名称
  - 易于实现高精度安装的差动位移传感器 — [product] 一种易于实现高精度安装的差动位移传感器的实用新型专利名称
  - 定子组件 — [product] 一种定子组件的实用新型专利名称
  - 用于电容传感器电路稳定性测试的参考探头 — [product] 一种用于电容传感器电路稳定性测试的参考探头的实用新型专利名称
  - 电容传感器通道切换电路 — [product] 一种电容传感器通道切换电路的实用新型专利名称
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 移相器 — [concept] 一种电子器件，用于调整信号相位

---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
上文：10895564.0。
序号为31；专利类型为发明；发明名称为一种集成高精度电容位移传感器的压电驱动机械式移相器；申请号/授权号为202410162812.X。
序号为32；专利类型为发明；发明名称为用于压电驱动移相器的压电驱动单元及其装配预紧工艺；申请号/授权号为202410162833.1。
序号为33；专利类型为发明；发明名称为一种基于纵向莫尔条纹相关计算的光栅位移传感器；申请号/授权号为202410237337.8。
序号为34；专利类型为发明；发明名称为一种基于莫尔条纹相关计算的光栅位移传感器调试方法；申请号/授权号为202410237357.5。
序号为35；专利类型为发明；发明名称为一种基于压电位移台的高稳定性闭环测量系统；申请号/授权号为202211335706.4。
序号为36；专利类型为实用新型；发明名称为雅各布天梯；申请号/授权号为ZL201921283167.8。
序号为37；专利类型为实用新型；发明名称为一种高精度的正弦波信号发生电路；申请号/授权号为ZL201921402212.7。
序号为38；专利类型为实用新型；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202123121997.0。
序号为39；专利类型为实用新型；发明名称为一种定子组件；申请号/授权号为ZL202122357273.X。
序号为40；专利类型为实用新型；发明名称为一种传感器环境温度测量电路及传感器；申请号/授权号为ZL202122977137.0。
序号为41；专利类型为实用新型；发明名称为一种传感器参考探头、处理电路及电涡流位移传感器；申请号/授权号为ZL202122977196.8。
序号为42；专利类型为实用新型；发明名称为一种可变幅值正弦信号源及传感器；申请号/授权号为ZL202122977199.1。
序号为43；专利类型为实用新型；发明名称为一种超薄的、用于极端间隙检测环境的探头以及电涡流传感器；申请号/授权号为ZL202123006977.9。
序号为44；专利类型为实用新型；发明名称为一种电容位移传感器及其柔性探头、柔性连接线；申请号/授权号为ZL202123007043.7。
序号为45；专利类型为实用新型；发明名称为一种用于电容传感器电路稳定性测试的参考探头；申请号/授权号为ZL202220404039.X。
序号为46；专利类型为实用新型；发明名称为一种电容传感器通道切换电路；申请号/授权号为ZL202220417074.5。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.