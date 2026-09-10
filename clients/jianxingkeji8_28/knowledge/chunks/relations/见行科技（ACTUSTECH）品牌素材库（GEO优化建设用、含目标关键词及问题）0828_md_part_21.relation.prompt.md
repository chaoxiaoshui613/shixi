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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 21]

Known glossary terms (extract relations ONLY between these):
  - L-90S — [product] 见行科技的一款薄型一维运动平台型号，总厚度26.5mm，采用无铁芯直线电机直驱。
  - 控制器 — [concept] 压电致动技术中的一种组件
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 电磁类位移台 — [concept] 文档中列出的位移台类别，包含多个型号
  - 交叉滚子导轨 — [concept] aliases=交叉滚柱导轨 一种导轨类型，用于L-130和L-90S平台，支持定制防蠕动型号。
  - 无铁芯三相直线电机 — [concept] 一种直线电机类型，用于驱动L-130和L-90S平台，无齿槽效应。
  - 上位机软件 — [product] 配套控制器的软件，用于波形编辑、伺服参数自整定等功能。
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数

---BEGIN DOCUMENT---
#### 电磁类位移台
上文：9Kg；接口D-sub 26(母头)电机端 D-sub 15(公头)传感器端；外观尺寸290mm160mm51.5mm；平台材料铝，阳极氧化；手册页码为P56。
型号为L-90S（新增）；行程为90mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为2kg（最大负载）；驱动为无铁芯三相直线电机；特点为薄型一维运动平台，总厚度26.5mm；高动态响应与微米级定位精度；采用高刚性交叉滚柱导轨（可定制防蠕动型号）；无铁芯直线电机直驱，运动无齿槽效应；光栅尺分辨率支持定制(4.8μm)；最大速度150mm/s(空载)；直线度/平面度±4μm/±4μm；俯仰/偏摆±100μrad；平台质量1.5Kg(含线)；线缆长度1.5m；外观尺寸215mm97mm26.5mm；平台材料铝，阳极氧化；手册页码为P10(电磁手册)。
#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.