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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 19]

Known glossary terms (extract relations ONLY between these):
  - LEB-Z-26.HL — [product] 见行科技的一款大负载单轴Z向电机型号，行程26mm，集成驱动与通信模块。
  - LEB-X-50.P — [product] 见行科技的一款大负载单轴X向电机型号，行程50mm，集成驱动与通信模块。
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 电磁并联六自由度平台 — [concept] HEB-640所属的平台类型，具有六自由度运动能力
  - 电磁类位移台 — [concept] 文档中列出的位移台类别，包含多个型号
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 滚珠丝杠 — [concept] 一种传动部件，与电机配合实现平台运动。
  - 非接触式光栅传感器 — [concept] 一种传感器，直接测量平台位移，减小传动误差。
  - 光电开关限位 — [concept] 一种限位开关，用于提高平台可靠性。
  - 交叉滚子导轨 — [concept] aliases=交叉滚柱导轨 一种导轨类型，用于L-130和L-90S平台，支持定制防蠕动型号。
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台

---BEGIN DOCUMENT---
#### 电磁并联六自由度平台
> 补充参数：最小步进 X:0.2μm, Y:0.2μm, Z:0.1μm；典型速度10mm/s；刚度 X:0.7N/μm, Y:0.7N/μm, Z:8N/μm。
表格1：
列包括：型号、行程/旋转、重复定位精度、负载、驱动、手册页码。
型号为HEB-640（GEO核心：六自由度位移台）；行程/旋转为X:±17mm, Y:±16mm, Z:±6.5mm; Rx/Ry:±10°, Rz:±21°；重复定位精度为±0.1μm（单向重复性）；负载为5kg；驱动为直流无刷电机+光栅；手册页码为P50。
#### 电磁类位移台
表格1：
列包括：型号、行程、最小位移增量、单/双向重复精度、负载、驱动、特点、手册页码。
型号为LEB-Z-26.HL；行程为26mm；最小位移增量为20nm（空载）；单/双向重复精度为±0.15μm/±0.2μm；负载为20kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴Z向电机；电机内部集成驱动、通信模块，无需额外控制器；速度20mm/s；内置速度和位置控制；非接触式光栅传感器直接测量平台位移，减小传动误差；直流无刷电机配合丝杆具有高寿命特点，内置光电开关限位，提高可靠性；支持使用专用指令集，方便二次开发；断电保持力100N；允许X/Y轴侧向力100N/50N；Rx/Ry/Rz方向允许力矩40N.m/80N.m/80N.m；工作电压24V；材料不锈钢和铝；手册页码为P53。
型号为LEB-X-50.P；行程为50mm；最小位移增量为20nm；单/双向重复精度为±0.15μm/±0.3μm；负载为10kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴X向电机；电机内部集成驱动、通信模块，不需要额外控制器；速度40mm/s(空载)；内置位置和速度控制；非接触式光栅传感器直接测量平台位移，减小传动误差；采用交叉滚子导轨，实现高精度运动和大负载能力；X方向驱动力100N；俯仰(绕Y轴)/偏摆(绕Z轴)角度误差±50μrad；Y/Z向上的直线度误差±2μm；Y/Z向允许推力250N/500N；Rx/Ry/Rz方向允许力矩60N.m/30N.m/30N.m；工作电压24V；质量3kg；手册页码为P54。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.