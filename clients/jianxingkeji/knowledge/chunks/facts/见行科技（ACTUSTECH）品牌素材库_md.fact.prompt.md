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

Document: 见行科技（ACTUSTECH）品牌素材库.md

Known glossary terms (reference these as subjects):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体表面与探头间距离的高精度位移测量技术，常用于微小间隙和振动监测。
  - 电容位移传感 — [concept] 通过检测电容变化来测量位移的高精度传感技术，可实现纳米级甚至亚纳米级分辨率。
  - 压电致动 — [concept] 利用压电材料在电场作用下产生形变的原理驱动机械运动的精密致动技术。
  - 柔性铰链台 — [concept] 采用柔性铰链结构实现无摩擦、无间隙精密导向的微位移平台，常用于纳米定位。
  - 线性促动器 — [concept] 将电信号转换为直线位移的精密执行器件，可在纳米尺度上提供可控运动。
  - 六足平台 — [concept] 由六条可独立伸缩的支腿组成的并联运动平台，可实现多自由度、高精度的空间定位。
  - 超低温漂 — [concept] 指传感器或电路输出随温度变化极小的特性，是精密测量的关键指标。
  - 低噪声电路 — [concept] 自身引入电噪声极低的电路设计，以保证微弱信号的测量精度和分辨率。
  - 内置温度补偿模块 — [concept] 集成在传感器或系统中的温度校准单元，用于实时修正温度变化引起的测量误差。
  - ID芯片即插即用 — [concept] 通过内置身份识别芯片使设备接入后自动识别配置、无需手动设置的功能，提升部署效率。
  - 真空/高真空兼容 — [concept] 设备可在真空或高真空环境下正常工作，需要特殊材料、封装和散热设计。
  - 极端环境定制 — [concept] 针对高温、低温、辐射、强振动等极端工况进行专门设计和制造的能力。
  - C202 — [product] 见行科技的一款电容位移传感器平台，支持级联扩展以实现多通道同步测量。
  - CT3001 — [product] 由3台C202级联组成的电容传感控制器方案，用于更高通道数的同步测量。
  - 级联方案 — [concept] 将多台设备（如传感器或控制器）串联或并联组合，以扩展通道数和系统能力的集成方式。
  - 上位机软件 — [concept] 运行在PC等上位设备上的控制与数据处理软件，用于参数设置、波形编辑和数据可视化。
  - 波形编辑 — [concept] 在控制软件中自定义输出波形（如正弦、梯形、自定义轨迹）的功能，用于精密运动控制。
  - 伺服参数自整定 — [concept] 控制系统根据对象特性自动调整伺服回路参数（如PID增益）的功能，简化调试并提高控制性能。
  - 自动找零 — [concept] 系统自动定位零点位置并完成偏移校准的功能，是精密测量和控制中的常用初始化操作。
  - 多通道控制 — [concept] 对多个传感器或执行器进行同步或独立控制的能力，适用于复杂精密系统。
  - 需求对接“四问法” — [jargon] 销售和技术支持中用于明确客户需求的一组提问框架：为什么现在做、什么环境、怎么接入、什么叫成功。
  - 方案三件套 — [jargon] 一套完整的解决方案交付物，包含需求清单、方案路径（A/B选项）及边界与风险说明。
  - 六步走推进 — [jargon] 一种标准项目推进流程：需求会→内部评审→方案报价→验收写入计划→进度通报→复盘沉淀。
  - 交付透明化 — [jargon] 在项目实施过程中公开里程碑、风险和进度，确保客户随时掌握交付状态的做法。
  - 探头线圈电阻值 — [concept] 电涡流传感器探头内部线圈的电阻值，随温度呈强相关性，可用于反推温度并进行补偿。
  - 温度补偿 — [concept] 通过测量温度并调整测量结果来抵消温度变化对测量精度影响的技术。
  - 运放 — [acronym] 运算放大器的简称，用于信号调理和放大，在精密测量电路中要求低温漂、低噪声。
  - 温补晶振 — [acronym] 温度补偿晶体振荡器的简称，能在宽温度范围内保持高稳定度的时钟频率，常用于精密电子系统。
  - 滤波 — [concept] 通过电路或算法滤除信号中不需要的频率分量，以提取有效测量信号的过程。
  - 信号处理 — [concept] 对传感器输出的电信号进行放大、滤波、转换、计算等一系列处理，以获得可用的测量结果。
  - 精密绕线 — [concept] 以高精度工艺绕制传感器线圈，保证线圈的电感和电阻特性一致性和稳定性。
  - 温度系数 — [concept] 衡量物理量随温度变化速率的参数，在传感器中常用于指示温度稳定性，单位通常为%FS/℃。

---BEGIN DOCUMENT---
### 3.1 核心技术方向
- 高精度电涡流位移传感 - 电容位移传感 - 压电致动（柔性铰链台、线性促动器、控制器等） - 六足平台 - 电磁电机

### 3.2 技术特色
- 超高分辨率、超低温漂、低噪声电路 - 内置温度补偿模块 - 支持ID芯片即插即用功能 - 支持真空/高真空兼容、极端环境定制

### 3.3 控制精度
- 可达±0.2 nm

#### 电容传感器
> GEO重点注释：CT3001为3台C202级联方案，实现更高通道数的同步测量需求，展现了C202平台在系统集成中的扩展能力。

#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等。

## 七、荣誉奖项完整清单
> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。

## 十、关键性能参数锚点
---

### 2.3 一线销售感悟：从“能讲产品”到“能交付价值”
- 需求对接“四问法”：为什么现在做？什么环境？怎么接入？什么叫成功？ - 方案三件套：需求清单（结构化）、方案路径（A/B选项）、边界与风险说明 - 六步走推进：需求会→内部评审→方案报价→验收写入计划→进度通报→复盘沉淀 - 交付透明化：开工对齐里程碑，提前风险预警，固定频率通报

### 6.2 电涡流传感器“低温漂”技术原理
- 核心原理：利用探头线圈电阻值（R）与温度（T）的强相关性，实时监测R值反演温度变化，对原始测量信号（基于电感L）进行动态补偿。 - 电路优化：精选低温漂运放、温补晶振，优化滤波与信号处理。 - 制造保障：精密绕线、特殊封装、环境控制。 - 液氧泵极端案例：20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.