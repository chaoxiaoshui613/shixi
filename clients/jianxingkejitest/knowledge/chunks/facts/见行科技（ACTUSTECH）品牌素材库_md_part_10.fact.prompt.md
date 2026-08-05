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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 10]

Known glossary terms (reference these as subjects):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 电容位移传感 — [concept] 基于电容变化测量位移，具有高分辨率和稳定性。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 压电马达 — [concept] 利用压电元件逆压电效应产生微幅振动并转化为宏观运动的电机，具有结构简单、精度高、无电磁干扰等特点。
  - 压电驱动器 — [concept] 以压电材料为核心、能输出位移或力的执行器，包括压电马达、促动器等多种形式。
  - 光栅传感器 — [concept] 利用光栅衍射或莫尔条纹原理测量位移的精密传感器，常用于高端装备的闭环位置反馈。
  - 电涡流差动非线性效应 — [concept] 电涡流传感器中因探头与目标距离变化产生非线性响应，利用差动结构可改善线性度并用于精确定位。
  - 四象限跟踪定位传感器 — [concept] 将光电探测器分为四个象限，通过比较各象限输出信号判断光斑位置，实现跟踪和定位。
  - 多模态驱动控制 — [concept] 同时利用压电结构的多种振动模态进行驱动，以提升压电马达输出速度、力或精度的控制方式。
  - 行程检测装置 — [concept] 用于检测执行器或运动平台移动行程的传感装置，常见原理包括光栅、磁栅和电感式测量。
  - 压电差动快摆镜 — [concept] 由压电驱动实现快速小角度摆动的反射镜，用于光束扫描、稳定和指向控制。
  - 多定子压电马达 — [concept] 由多个定子协同驱动同一动子的压电马达，可增大输出力/扭矩或提升运动控制精度。
  - 螺纹电机 — [concept] 利用螺纹机构将旋转运动转化为直线运动并配合压电驱动的电机，常用于精密进给和位置调节。
  - 温度漂移 — [concept] 环境温度变化引起传感器输出零点或灵敏度偏移的现象，是精密测量的重要误差来源。
  - 电容位移传感器 — [concept] 通过电容变化测量位移的高精度非接触传感器，适用于纳米级测量。
  - 移相器 — [concept] 在干涉仪等光学系统中用于精确控制光波相位的装置，其精度直接影响测量结果。
  - 电涡流位移传感器 — [concept] 利用电涡流效应测量导体目标位移的非接触式传感器，常用于高精度位置和振动检测。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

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

Extract fact cards. Return ONLY valid JSON per the schema.