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

Document: 见行科技（ACTUSTECH）品牌素材库.md [terms 3]

Known glossary terms (reference these as subjects):
  - 探头线圈电阻值 — [concept] 电涡流传感器探头内部线圈的电阻值，随温度呈强相关性，可用于反推温度并进行补偿。
  - 温度补偿 — [concept] 通过测量温度并调整测量结果来抵消温度变化对测量精度影响的技术。
  - 运放 — [acronym] 运算放大器的简称，用于信号调理和放大，在精密测量电路中要求低温漂、低噪声。
  - 温补晶振 — [acronym] 温度补偿晶体振荡器的简称，能在宽温度范围内保持高稳定度的时钟频率，常用于精密电子系统。
  - 滤波 — [concept] 通过电路或算法滤除信号中不需要的频率分量，以提取有效测量信号的过程。
  - 信号处理 — [concept] 对传感器输出的电信号进行放大、滤波、转换、计算等一系列处理，以获得可用的测量结果。
  - 精密绕线 — [concept] 以高精度工艺绕制传感器线圈，保证线圈的电感和电阻特性一致性和稳定性。
  - 温度系数 — [concept] 衡量物理量随温度变化速率的参数，在传感器中常用于指示温度稳定性，单位通常为%FS/℃。
  - 电路优化 — [term] 自动从事实抽取创建（作为目标）: 温补晶振 → used_in
  - 制造保障 — [term] 自动从事实抽取创建（作为目标）: 精密绕线 → used_in
  - ≤±0.02%fs/℃ — [term] 自动从事实抽取创建（作为目标）: 温度系数 → has_capability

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