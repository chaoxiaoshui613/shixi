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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 20]

Known glossary terms (extract relations ONLY between these):
  - ES-50 — [product] 见行科技的一款高精度一维X向纳米运动平台型号，采用两相步进电机驱动。
  - L-130 — [product] 见行科技的一款运行行程可达130mm的运动平台型号，采用无铁芯三相直线电机驱动。
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 铝合金 — [concept] 位移台使用的材料
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 电磁类位移台 — [concept] 文档中列出的位移台类别，包含多个型号
  - 交叉滚子导轨 — [concept] aliases=交叉滚柱导轨 一种导轨类型，用于L-130和L-90S平台，支持定制防蠕动型号。
  - 两相步进电机 — [concept] 一种电机类型，用于驱动ES-50平台，输出转矩大、稳定性高。
  - 直线光栅尺 — [concept] 一种测量装置，内置在平台中，实现高定位精度。
  - 光电限位开关 — [concept] 一种限位开关，与光栅尺配合工作。
  - 无铁芯三相直线电机 — [concept] 一种直线电机类型，用于驱动L-130和L-90S平台，无齿槽效应。
  - 增量式线性编码器 — [concept] 一种编码器，集成在L-130平台中，用于反馈信号。
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数

---BEGIN DOCUMENT---
#### 电磁类位移台
上文：误差±2μm；Y/Z向允许推力250N/500N；Rx/Ry/Rz方向允许力矩60N.m/30N.m/30N.m；工作电压24V；质量3kg；手册页码为P54。
型号为ES-50；行程为50150mm；最小位移增量为0.02μm（设计分辨率）；单/双向重复精度为0.51μm（单向）；负载为200N推力，50N推力（电机）；驱动为两相步进电机；特点为高精度的一维X向纳米运动平台；采用两相步进电机驱动，输出转矩大、稳定性高；丝杆端部配有滚花手轮，实现在线与离线调节；一体化主体材质铝合金，表面黑色阳极氧化；采用精密滚珠丝杆传动、交叉滚子导轨导向；内置直线光栅尺，实现高定位精度与重复定位精度；配合光电限位开关工作，闭环最大速度40mm/s；最小运动量0.10.2μm；角度串扰(pitch/yaw)±200μrad(每100mm)；最大速度2040mm/s；螺杆导程12mm；支持叠加X向与Y向；手册页码为P55。
型号为L-130（新增）；行程为130mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为8kg（最大负载）；驱动为无铁芯三相直线电机；特点为运行行程可达130mm；采用无铁芯直线电机驱动，无齿槽效应；采用交叉滚柱导轨，支持定制防蠕动交叉滚柱导轨；支持定制不同分辨率的光栅尺，达到低速高精定位相关应用；平台尺寸设计紧凑；运动速度可达200mm/s（空载，取决于编码器分辨率和频率）；编码器反馈信号支持定制；可叠加组合XY二维台；光栅尺分辨率(支持定制)4.8μm；导轨交叉滚柱导轨；集成传感器增量式线性编码器，反馈信号(支持定制)/信号周期A/B正交RS-422/20μm；最小运动增量0.02μm；最大速度200mm/s(空载)；直线度/平面度±2μm/±2μm；俯仰/偏摆±100μrad/±50μrad；平台质量5.9Kg；接口D-sub 26(母头)电机端 D-sub 15(公头)传感器端；外观尺寸290mm160mm51.5mm；平台材料铝，阳极氧化；手册页码为P56。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.