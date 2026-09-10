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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 14]

Known glossary terms (extract relations ONLY between these):
  - GEO — [acronym] 内容生成式引擎的缩写
  - 线性促动器 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 开环行程 — [concept] 开环控制下的位移范围
  - PA101-X压电螺钉 — [product] aliases=PA101-13,PA101-26,PA101-8 压电螺钉促动器系列
  - 惯性驱动周期 — [concept] 惯性驱动的一个周期
  - 断电自锁 — [concept] 设备在断电时能够保持位置锁定的功能。
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - 真空兼容版本 — [concept] 适用于真空环境的版本
  - 闭环版本 — [concept] 带闭环控制的版本
  - 螺纹驱动的惯性电机 — [concept] 通过螺纹驱动的惯性电机
  - PE201 — [product] 压电螺钉控制器型号，适配PA系列，支持分时驱动
  - PE301 — [product] 压电促动器控制器型号，适配PZ系列
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - PA101-26 — [product] 见行科技的压电螺钉产品型号

---BEGIN DOCUMENT---
#### 线性促动器
表格1：
列包括：型号、行程、最小步长、最大轴向负载、特点、手册页码。
型号为PA101-X压电螺钉；行程为8/13/26mm（PA101-8/PA101-13/PA101-26）；最小步长为20nm（每个惯性驱动周期螺杆前进或后退约20nm）；最大轴向负载为50N；特点为高负载能力，断电自锁零功耗，稳定节能；外形尺寸紧凑，适合集成于微小空间设备；支持不同运动行程定制；支持定制真空兼容版本和闭环版本；螺纹驱动的惯性电机；最大运行速度(空载)3mm/min，最大运行速度(50N负载)1mm/min；频率(可调)2000Hz；断电自锁保持力≥100N；工作温度10-40℃；驱动功率(2kHz)10W；寿命≥10⁹步；电机球头硬度90HRA，表面粗糙度0.025Ra；材质钢、铜、铝；线缆长度2m；真空(可选)兼容10⁻⁵Pa；推荐控制器PE201；手册页码为P33。
型号为PZ20x/21x压电促动器（GEO核心）；行程为20-105μm（开环行程0-120V）；最小步长为0.08-0.21nm；最大轴向负载为阻滞力850N；特点为压电叠堆直驱，小行程高动态，最大出力大于800N，支持真空应用；电容3.6-16μF；谐振频率4-12kHz；刚度8-20N/μm；内部预紧150N；长度尺寸53-107mm；外径尺寸14mm；负载固定方式球头推动/螺纹锁定；电机球头硬度90HRA，表面粗糙度0.025Ra；出线方式底部/侧面出线；电机线缆长度250mm，折弯半径10mm；适配控制器PE301；手册页码为P34。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.