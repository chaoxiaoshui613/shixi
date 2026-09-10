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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 18]

Known glossary terms (extract relations ONLY between these):
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 控制器 — [concept] 压电致动技术中的一种组件
  - PE201 — [product] 压电螺钉控制器型号，适配PA系列，支持分时驱动
  - PE301 — [product] 压电促动器控制器型号，适配PZ系列
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - PE501 — [product] 压电超声旋转台控制器型号，适配PR210系列
  - 压电超声旋转台 — [concept] aliases=高动态压电超声旋转台 适配PE501控制器的旋转台类型，包括PR210系列
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 外部触发信号 — [concept] 用于控制电机运动的外部信号
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - PR210 — [product] 见行科技的一款代表产品型号

---BEGIN DOCUMENT---
#### 运动控制器/驱动器
上文：-sub15；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；尺寸125×90×35mm³；手册页码为P46。
型号为PE501；适配产品为压电超声旋转台（PR210系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；传感器分辨率0.34μrad；旋转台传感器接口HD-sub15；旋转台驱动接口四芯航空插头；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；工作温度0-50℃；尺寸165×110×35mm³；手册页码为P47。
型号为PE301；适配产品为压电促动器（PZ系列）；最大轴数为3；关键特性为用于驱动压电促动器；配套开发的易用控制软件；支持专用指令集；模拟/数字输入；电压噪声<0.3mVrms@500Hz；手册页码为P49。
型号为PE201；适配产品为压电螺钉（PA系列）；最大轴数为4（分时驱动）；关键特性为用于驱动压电螺钉；可使用切换通道分时驱动4支压电螺钉；配套开发的易用控制软件；支持多个控制器级联；三角波驱动，驱动电压0120V；驱动频率2kHz（30Hz3kHz可调）；支持专用指令集对压电惯性电机进行更加灵活的操作；控制类型开环驱动；最大输出功率/通道15W；过热保护；控制接口USB、Ethernet；驱动电压输出接口4芯航插；重量0.615kg；尺寸16510737mm；工作电压DC24V，最大电流0.6A；工作温度0-50℃；手册页码为P49。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.