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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 4]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 电涡流探头 — [concept] 电涡流传感器的探头部分，型号定义有固定规则
  - 温度补偿模块 — [concept] 用于补偿温度变化对传感器输出影响的模块
  - ID芯片即插即用功能 — [concept] 支持ID芯片即插即用的功能
  - 极端环境定制 — [concept] 针对极端环境提供定制化服务
  - 高真空兼容 — [concept] 设备可在高真空环境下工作的特性。
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性

---BEGIN DOCUMENT---
### 3.2 技术特色
- 超高分辨率、超低温漂、低噪声电路 - 内置温度补偿模块 - 支持ID芯片即插即用功能 - 支持真空/高真空兼容、极端环境定制
### 3.3 控制精度
- 可达±0.2 nm
#### 电涡流传感器
> 电涡流探头型号定义：固定为E + 探头类型（U=unshielded非屏蔽 / S=shielded屏蔽）+ 量程(mm) + 金属杆类型（05=0.5mm / B=光杆）。探头的量程、形状、材料、导线长度可以定制。所有探头系列均可应用于电涡流测量系统。在使用过程中保持探头表面和被测目标之间不存在金属异物。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.