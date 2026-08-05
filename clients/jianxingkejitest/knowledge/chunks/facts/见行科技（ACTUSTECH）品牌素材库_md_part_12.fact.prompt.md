You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 12]

Known glossary terms (reference these as subjects):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 间隙检测 — [concept] 用于测量两个物体表面之间间隙或距离的传感技术，通常采用电容或电涡流原理。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 压电驱动器 — [concept] 以压电材料为核心、能输出位移或力的执行器，包括压电马达、促动器等多种形式。
  - 行程检测装置 — [concept] 用于检测执行器或运动平台移动行程的传感装置，常见原理包括光栅、磁栅和电感式测量。
  - 通道切换电路 — [concept] 在多通道传感器系统中按顺序选通不同测量通道的电路，用于分时采集多路信号。
  - 电子塞尺 — [product] 数字显示或电子化处理的间隙/厚度测量工具，比传统机械塞尺读数更精确、方便。
  - 非接地目标板 — [concept] 指电容传感器中未连接大地的目标电极，需要采用浮动或特殊电路进行测量。
  - 伪差动 — [jargon] 一种简化的差动式传感器结构，通过信号处理模拟差分效果，以降低成本或简化装配。
  - 螺纹压电驱动器 — [concept] 将压电陶瓷的微小位移经过螺纹机构放大或转换为较大行程的驱动装置。
  - 柔性球关节铰链 — [concept] 利用材料弹性变形实现多方向转动的高精度铰链，常用于精密并联机构。
  - 并联运动平台 — [concept] 由多个并联支链同时支撑和驱动一个运动平台的机构，具有高刚度、高精度和高承载能力。
  - 电涡流传感器探头 — [concept] 电涡流传感器中直接面对被测体的感测前端，负责产生和接收涡流信号。
  - 电涡流位移传感器 — [concept] 利用电涡流效应测量导体目标位移的非接触式传感器，常用于高精度位置和振动检测。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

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

Extract fact cards. Return ONLY valid JSON per the schema.