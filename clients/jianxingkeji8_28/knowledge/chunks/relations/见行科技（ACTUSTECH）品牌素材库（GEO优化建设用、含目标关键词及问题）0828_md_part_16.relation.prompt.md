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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 16]

Known glossary terms (extract relations ONLY between these):
  - 铝合金 — [concept] 位移台使用的材料
  - 断电自锁 — [concept] 设备在断电时能够保持位置锁定的功能。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - PR120-50压电旋转滤光盘 — [product] 一种压电旋转滤光盘型号，可安装5片滤光片。
  - PR210-42压电超声旋转台 — [product] 一种压电超声旋转台型号，旋转速度快，负载能力高。
  - PRI150系列电动光闸 — [product] 一种电动光闸系列，光圈大小可精确控制。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 高真空兼容 — [concept] 设备可在高真空环境下工作的特性。
  - 闭环最小步距 — [concept] 闭环控制下可实现的最小步进距离。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 空载最大速度 — [concept] 无负载时设备的最大运动速度。
  - 最大驱动转矩 — [concept] 设备能够提供的最大驱动转矩。
  - 保持转矩 — [concept] 设备在静止状态下能够保持的转矩。
  - 光栅闭环 — [concept] 使用光栅传感器进行闭环控制的驱动方式。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 超声驱动 — [concept] 利用超声波振动进行驱动的技术。
  - 专用控制软件 — [concept] 为特定设备设计的控制软件。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - PE211 — [product] 压电惯性位移台控制器型号，适配PL121-40、PL151系列
  - 压电超声旋转台 — [concept] aliases=高动态压电超声旋转台 适配PE501控制器的旋转台类型，包括PR210系列
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数
  - PR210-42 — [product] 见行科技的超声转台产品型号
  - 最小步距 — [concept] 执行器能实现的最小位移步进参数
  - 最小孔径变化量 — [concept] 光闸等设备的最小孔径调节参数
  - PRI150 — [product] 见行科技的电动光闸产品型号
  - PR210 — [product] 见行科技的一款代表产品型号

---BEGIN DOCUMENT---
#### 旋转平台
表格1：
列包括：型号、旋转范围、闭环最小步距、空载最大速度、特点、手册页码。
型号为PR120-50压电旋转滤光盘；旋转范围为>360°；闭环最小步距为5μrad；空载最大速度为1r/min；特点为可安装5片滤光片（滤光孔直径50.8mm），灵活配置，支持多场景多条件使用需求；惯性驱动和光栅闭环，适用高精密旋转定位场合；高精度，高稳定性；能够断电自锁；支持专用控制软件以及指令集进行控制；高真空兼容；双向重复定位精度(3sigma)<250μrad；传感器类型光栅传感器，分辨率0.38μrad；尺寸164.6×32×172mm³；质量(不含线缆)537±10g；最大驱动转矩60Nm；电气接口D-sub15；手册页码为P40。
型号为PR210-42压电超声旋转台；旋转范围为>360°；闭环最小步距为100μrad；空载最大速度为540°/s；特点为旋转速度快；高负载能力，法向负载可达到10kg；超声驱动和光栅闭环，适用快速高精密旋转定位场合；高精度，高稳定性；可实现快速启停；支持专用控制软件以及指令集进行控制；断电自锁；双向重复定位精度(3sigma)<100μrad；传感器类型光栅传感器，分辨率0.34μrad；转台直径42mm；尺寸52.5×50×28mm³；质量(不含线缆)150±10g；最大驱动转矩0.08Nm；保持转矩≥0.16Nm；电气接口四芯航空插头和HD-sub15；手册页码为P41。
型号为PRI150系列电动光闸；旋转范围为光阑孔径：PRI150-7为0.56.8mm；PRI150-18为218mm；闭环最小步距为最小孔径变化量1μm；空载最大速度为孔径变化速度2mm/s；特点为光圈大小精确控制；可定制；压电惯性驱动；结构紧凑；可支持专用控制软件以及指令集进行控制；断电自锁；单向重复性20μm；传感器类型光栅传感器，分辨率0.3μrad；重量<90g(PRI150-7)/<120g(PRI150-18)；尺寸60×55×13mm³；电缆长度1.5m；推荐电控PE211/PE212-X；材料铝合金等；特殊版本选项：真空版本；手册页码为P42。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.