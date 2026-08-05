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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 11]

Known glossary terms (reference these as subjects):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 电容位移传感 — [concept] 基于电容变化测量位移，具有高分辨率和稳定性。
  - 间隙检测 — [concept] 用于测量两个物体表面之间间隙或距离的传感技术，通常采用电容或电涡流原理。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 压电位移台 — [concept] 利用压电陶瓷的逆压电效应驱动的高精度位移平台，可实现亚纳米级步进运动。
  - 差动位移传感器 — [concept] 采用差分结构测量位移的传感器，可抑制共模干扰和环境漂移，提高测量分辨率与稳定性。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 电容位移传感器 — [concept] 通过电容变化测量位移的高精度非接触传感器，适用于纳米级测量。
  - 移相器 — [concept] 在干涉仪等光学系统中用于精确控制光波相位的装置，其精度直接影响测量结果。
  - 压电驱动单元 — [concept] 基于压电陶瓷的驱动部件，通过电压控制产生微小直线位移，常用于高精度定位平台。
  - 莫尔条纹 — [concept] 两组周期性光栅叠加后产生的大周期光学条纹，广泛用于光栅位移传感器的位移测量。
  - 光栅位移传感器 — [concept] 利用光栅莫尔条纹实现直线或角位移测量的高精度反馈传感器。
  - 闭环测量系统 — [concept] 通过传感器反馈实时校正执行器运动，形成闭环控制以达到高精度、高稳定性的测量系统。
  - 正弦波信号发生电路 — [concept] 产生高纯度正弦波信号的电路，常用于传感器激励、阻抗测量或测试信号源。
  - 定子组件 — [concept] 电机或压电驱动器中的静止部分，与动子相配合实现电-机械能量转换。
  - 参考探头 — [concept] 用作基准通道的传感器探头，用来补偿温度、电源波动等共模干扰，提升测量稳定性。
  - 柔性探头 — [concept] 采用柔性材料或可弯曲结构制成的传感器探头，可伸入狭小或复杂空间进行测量。
  - 通道切换电路 — [concept] 在多通道传感器系统中按顺序选通不同测量通道的电路，用于分时采集多路信号。
  - 雅各布天梯 — [product] 一种高压放电演示装置，电弧从下部电极升至顶部而后熄灭再重新起弧，形如爬梯。
  - 电涡流位移传感器 — [concept] 利用电涡流效应测量导体目标位移的非接触式传感器，常用于高精度位置和振动检测。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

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

Extract fact cards. Return ONLY valid JSON per the schema.