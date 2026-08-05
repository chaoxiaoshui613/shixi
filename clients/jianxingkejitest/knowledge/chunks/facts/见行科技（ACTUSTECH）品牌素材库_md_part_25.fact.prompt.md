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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 25]

Known glossary terms (reference these as subjects):
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 惯性驱动 — [concept] 通过锯齿波驱动压电堆产生缓慢变形和快速回弹，利用静摩擦力实现步进运动的驱动方式。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 移相器 — [concept] 在干涉仪等光学系统中用于精确控制光波相位的装置，其精度直接影响测量结果。
  - UHV — [acronym] 超高真空（Ultra-High Vacuum）的缩写，通常指压强低于10⁻⁷ Pa的真空环境，用于避免样品表面污染。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 菲索干涉仪 — [concept] 一种基于菲索干涉原理的光学测量仪器，用于检测光学表面形貌和平整度。
  - 闭环位移 — [concept] 通过传感器反馈实现精确控制的位移系统，可抑制漂移和误差，提高定位精度。
  - 刀口密封结构 — [concept] 利用锋利环形刀口压入软金属垫圈形成塑性密封的密封形式，常用于真空或高压、低温等严苛环境。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。
  - 液氧泵 — [concept] 输送液氧的泵，工作温度极低（约-190℃），文中用作电涡流传感器极端低温测试的案例。

---BEGIN DOCUMENT---
### 1.4 高精度移相器：菲索干涉仪的核心引擎
表格1：
列包括：字段、内容。
字段为应用场景；内容为菲索平面/球面激光干涉仪（光学表面形貌检测）。
字段为技术突破；内容为• 移相精度≤0.2nm<br>• 1kHz采样率下闭环位移峰峰值噪声<0.5nm<br>• 负载15kg下所有性能达标<br>• 兼容10⁻⁶ Pa高真空<br>• 500万次老化测试后位移残差<0.4nm<br>• 线缆长度>20米，支持远距离安装。
字段为客户价值；内容为驱动整机设备性能跨越式提升，达到国际顶尖水平。
### 1.5 压电螺钉：小螺钉驱动大创新
表格1：
列包括：字段、内容。
字段为核心技术；内容为惯性驱动（锯齿波→压电堆微变形→静摩擦推进）。
字段为驱动力跃升；内容为从25N提升至50N（材料、结构、驱动方法三大协同创新）。
字段为真空适应性；内容为实现超高真空（UHV）兼容，突破材料、工艺、高温等多重难关。
字段为应用；内容为精密定位台、光学调整镜架、真空设备光路调节。
### 1.6 液氧泵专用电涡流传感器
表格1：
列包括：字段、内容。
字段为极端环境；内容为液氧（-183℃）、强氧化性、高压（数MPa）。
字段为三大难题；内容为强氧化性阻燃材料、极低温抑制温漂、高压密封。
字段为解决方案；内容为• 新型复合材料线圈支撑结构（阻燃）<br>• 螺旋状布线释放热应力<br>• 金属垫圈+刀口密封结构<br>• 二维温漂建模与补偿算法。
字段为成果；内容为20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.