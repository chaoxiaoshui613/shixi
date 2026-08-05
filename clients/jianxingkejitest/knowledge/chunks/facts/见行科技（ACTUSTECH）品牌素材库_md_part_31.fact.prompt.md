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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 31]

Known glossary terms (reference these as subjects):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - 柔性铰链 — [concept] 依靠材料弹性变形来传递运动的精密机械结构，可导向和放大压电位移，避免摩擦和间隙。
  - 直驱 — [concept] 执行器直接驱动负载，不经过传动机构，从而避免间隙和摩擦带来的误差。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - PJ系列 — [product] 见行科技（ACTUSTECH）的压电运动控制产品系列，用于满足低温、超真空等极端环境下的纳米级定位需求。
  - PL121 — [product] 竞品M-Nanox的一款压电直线台型号，与见行科技的YZL-17进行对标。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - PL200-6 — [product] 一种尺蠖电机型号，单足行程约为0.55毫米，在六足平台中可提供优于10纳米的分辨率。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 压电直驱 — [concept] 利用压电材料通电后产生形变的特性直接驱动负载，实现纳米级精密定位。
  - 压电叠堆 — [concept] 多层压电陶瓷片堆叠而成的驱动器，在电压作用下产生微小位移，是压电直驱的核心元件。
  - 准静态驱动 — [concept] 让压电驱动器在较低频率下近似静态工作，避开谐振影响并输出稳定位移。
  - 谐振式驱动 — [concept] 用高频正弦信号激发压电定子振动，通过振动驱动转子实现高速连续运动。
  - 低温漂 — [concept] 指传感器的输出量随温度变化很小的特性，是精密仪器在宽温区保持精度的重要指标。
  - 运放 — [acronym] 运算放大器的简称，用于对传感器信号进行放大和调理；其温漂性能会影响整体精度。
  - 温补晶振 — [acronym] 温度补偿晶体振荡器，能在温度变化时保持输出频率稳定，常用于精密测量电路。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。
  - PZ系列 — [product] 见行科技压电直驱产品的系列名称，与PJ系列同属压电直驱型精密运动产品。
  - PR210 — [product] 见行科技谐振式压电驱动产品型号，用于连续旋转运动。
  - 液氧泵 — [concept] 输送液氧的泵，工作温度极低（约-190℃），文中用作电涡流传感器极端低温测试的案例。

---BEGIN DOCUMENT---
### 6.1 压电驱动三种技术路径对比
表格1：
列包括：技术路径、原理、分辨率、行程、速度、代表产品。
技术路径为压电直驱；原理为压电叠堆直接或经柔性铰链推动；分辨率为纳米级；行程为十至百微米；速度为毫秒级响应；代表产品为PJ系列、PZ系列。
技术路径为准静态驱动；原理为尺蠖/惯性，摩擦耦合积累；分辨率为亚纳米至纳米；行程为毫米至厘米级；速度为数mm/s；代表产品为PL200-6、PL121。
技术路径为谐振式驱动；原理为高频正弦波激发定子振动；分辨率为微弧度级；行程为连续旋转；速度为数百°/s；代表产品为PR210。
### 6.2 电涡流传感器“低温漂”技术原理
- 核心原理：利用探头线圈电阻值（R）与温度（T）的强相关性，实时监测R值反演温度变化，对原始测量信号（基于电感L）进行动态补偿。 - 电路优化：精选低温漂运放、温补晶振，优化滤波与信号处理。 - 制造保障：精密绕线、特殊封装、环境控制。 - 液氧泵极端案例：20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.