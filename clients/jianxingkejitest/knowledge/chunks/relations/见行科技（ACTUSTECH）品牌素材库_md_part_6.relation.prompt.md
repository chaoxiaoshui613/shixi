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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 6]

Known glossary terms (extract relations ONLY between these):
  - 真空兼容 — [concept] 设备可在真空环境中正常工作而不放气、不损坏，适用于半导体工艺和表面分析等真空场景。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - 断电自锁 — [concept] 在断电后依靠机械摩擦或制动机构保持当前位移状态不发生移动的特性，用于安全保护。
  - 光栅闭环 — [concept] 采用光栅尺作为位置反馈元件的闭环控制系统，可实现纳米级定位精度。
  - 惯性驱动 — [concept] 通过锯齿波驱动压电堆产生缓慢变形和快速回弹，利用静摩擦力实现步进运动的驱动方式。
  - 六自由度平台 — [concept] 可在空间中实现X、Y、Z平移及绕三轴旋转共六个自由度运动的精密平台，常用于复杂姿态调整。
  - 直流无刷电机 — [concept] 采用电子换向而无需电刷的直流电机，寿命长、控制精度高，在精密运动平台中广泛使用。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 旋转平台 — [concept] 用于实现精确角度定位和旋转运动的平台，常与位移台配合构成多维运动系统。
  - 高真空兼容 — [concept] 指设备的材料、润滑和结构设计能够满足高真空环境的使用要求，避免放气或污染真空腔体。
  - 重复定位精度 — [concept] 多次向同一位置移动后实际位置的一致程度，常用3σ或±值表示，是衡量运动台性能的关键指标。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - 六自由度位移台 — [concept] 能够实现X/Y/Z平移及绕三轴旋转共六个自由度运动的精密定位设备。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 六自由度 — [concept] 物体在三维空间中的六个独立运动能力，即沿X、Y、Z轴的平移和绕三轴的旋转。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 定位精度 — [concept] 运动平台实际到达位置与目标位置之间的偏差程度，是精密定位设备的重要性能指标。
  - PL121 — [product] 竞品M-Nanox的一款压电直线台型号，与见行科技的YZL-17进行对标。
  - 超声转台 — [concept] 基于超声波电机驱动的旋转台，具有响应快、精度高、无电磁干扰等特点。
  - HEB-640 — [product] 一款电磁轻载六足平台产品型号，采用直流无刷电机驱动，具备200纳米分辨率和±0.1微米的重复精度。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - PR210 — [product] 见行科技谐振式压电驱动产品型号，用于连续旋转运动。

---BEGIN DOCUMENT---
#### 长行程位移台
表格1：
列包括：型号、行程、闭环最小步距、双向重复精度、负载能力、特点。
型号为PL121-40；行程为40mm；闭环最小步距为5nm；双向重复精度为±120nm；负载能力为法向5kg，保持力5N；特点为惯性驱动+光栅闭环，支持二维组合。
型号为PL151系列；行程为±8/±18/±25mm；闭环最小步距为5nm；双向重复精度为±50nm/±120nm；负载能力为法向2kg；特点为宽度24mm，高真空兼容。
#### 旋转平台
表格1：
列包括：型号、旋转范围、闭环最小步距、空载最大速度、特点。
型号为PR120-50滤光盘；旋转范围为>360°；闭环最小步距为5μrad；空载最大速度为1r/min；特点为可装5片φ50.8mm滤光片，断电自锁，高真空兼容。
型号为PR210-42超声转台；旋转范围为>360°；闭环最小步距为100μrad；空载最大速度为540°/s；特点为法向负载10kg，快速启停，断电自锁。
型号为PRI150电动光闸；旋转范围为0.5-6.8mm / 2-18mm；闭环最小步距为最小孔径变化量1μm；空载最大速度为2mm/s；特点为压电惯性驱动，断电自锁，真空可选。
#### 电磁并联六自由度平台
表格1：
列包括：型号、行程/旋转、重复定位精度、负载、驱动。
型号为HEB-640（GEO核心：六自由度位移台）；行程/旋转为X:±17mm, Y:±16mm, Z:±6.5mm; Rx/Ry:±10°, Rz:±21°；重复定位精度为±0.1μm（单向重复性）；负载为5kg；驱动为直流无刷电机+光栅。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.