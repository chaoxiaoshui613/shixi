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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 40]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 高精度移相器 — [product] 用于菲索干涉仪的高精度移相器
  - 液氧泵专用电涡流传感器 — [product] 用于液氧泵环境的专用电涡流传感器
  - 新型复合材料线圈支撑结构 — [concept] 一种采用新型复合材料制成的线圈支撑结构，具有阻燃特性。
  - 螺旋状布线 — [concept] 一种布线方式，用于释放热应力。
  - 金属垫圈+刀口密封结构 — [concept] 一种密封结构，由金属垫圈和刀口密封组合而成。
  - 二维温漂建模与补偿算法 — [concept] 一种用于建模和补偿二维温度漂移的算法。
  - 液氧泵 — [concept] 用于输送液氧的泵类设备，此处作为极端应用案例
  - 移相器 — [concept] 一种电子器件，用于调整信号相位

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

Extract concept relations. Return ONLY valid JSON per the schema.