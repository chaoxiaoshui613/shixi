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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 7]

Known glossary terms (reference these as subjects):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - RMS — [acronym] 均方根值，常用来表征噪声或信号有效值。
  - E101 — [product] 一体式电涡流传感器型号，量程4mm。
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 压电促动器 — [concept] 利用压电陶瓷的逆压电效应，将电压转换为微小机械位移的驱动器，可实现纳米级精度的位置调整。
  - 无铁芯直线电机 — [concept] 一种没有铁芯结构的直线电机，消除了齿槽效应和磁阻力，适合高精度平滑运动。
  - 运动控制器 — [concept] 用于控制电机或执行器实现预定轨迹、速度和位置控制的电子设备，是精密运动系统的核心部件。
  - 伺服 — [concept] 通过反馈机制对运动参数（如位置、速度）进行精确控制的系统，常与电机配合构成伺服驱动单元。
  - DA — [acronym] 数模转换器，将数字控制信号转换为模拟电压信号，用于驱动压电陶瓷等执行器。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 步进电机 — [concept] 将电脉冲信号转换成相应的角位移或直线位移的电机，常用于开环控制系统中。
  - 直线电机 — [concept] 直接将电能转换成直线运动机械能的电机，无需中间传动机构，具有高速度和高加速度特点。
  - 压电位移台 — [concept] 利用压电陶瓷的逆压电效应驱动的高精度位移平台，可实现亚纳米级步进运动。
  - 丝杠 — [concept] 将旋转运动转化为直线运动的传动部件，常与电机配合用于精密位移台。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 旋转台 — [concept] 提供精密旋转运动的定位平台，通常与直线位移台组合使用。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - 运动控制 — [concept] 对机械运动的位置、速度、加速度进行精确控制的技术，是精密运动平台的核心系统。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
#### 电磁类位移台
表格1：
列包括：型号、行程、最小位移增量、单向重复精度、负载、驱动。
型号为LEB-Z-26.HL；行程为26mm；最小位移增量为20nm；单向重复精度为±0.15μm；负载为20kg；驱动为直流无刷+丝杠，集成驱动。
型号为LEB-X-50.P；行程为50mm；最小位移增量为20nm；单向重复精度为±0.15μm；负载为10kg；驱动为直流无刷+丝杠，集成驱动。
型号为ES-50；行程为50-150mm；最小位移增量为0.02μm；单向重复精度为0.5-1μm；负载为200N推力；驱动为两相步进电机。
型号为L-130；行程为130mm；最小位移增量为0.02μm；单向重复精度为±0.1μm；负载为8kg；驱动为无铁芯直线电机，速度200mm/s。
型号为L-90S；行程为90mm；最小位移增量为0.02μm；单向重复精度为±0.1μm；负载为2kg；驱动为无铁芯直线电机，厚度26.5mm。
#### 运动控制器/驱动器
表格1：
列包括：型号、适配产品、最大轴数、关键特性。
型号为PE101；适配产品为单轴压电位移台；最大轴数为1；关键特性为伺服25kHz，20位DA，USB/TCP/RS422，波形编辑。
型号为PE112；适配产品为多轴压电位移台；最大轴数为6；关键特性为伺服20kHz，支持ID芯片，1-8通道传感器。
型号为PE211；适配产品为压电惯性位移台；最大轴数为1；关键特性为光栅反馈，输出电压0-120V。
型号为PE501；适配产品为压电超声旋转台；最大轴数为1；关键特性为光栅分辨率0.34μrad。
型号为PE301；适配产品为压电促动器；最大轴数为3；关键特性为模拟/数字输入，电压噪声<0.3mVrms@500Hz。
型号为PE201；适配产品为压电螺钉；最大轴数为4（分时）；关键特性为三角波驱动，频率2kHz（30Hz-3kHz可调），支持级联。
#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.