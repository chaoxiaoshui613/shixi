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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 9]

Known glossary terms (extract relations ONLY between these):
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ105 — [product] 纳米柔性铰链位移台的长行程版本型号，单轴X运动。
  - PJ12015 — [product] 纳米柔性铰链位移台的紧凑型高动态单轴压电位移台型号。
  - PJ12015-S — [product] 纳米柔性铰链位移台的微型单轴压电位移台型号，适合狭小空间应用。
  - GEO — [acronym] 内容生成式引擎的缩写
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 开环行程 — [concept] 开环控制下的位移范围
  - 闭环行程 — [concept] 闭环控制下的位移范围
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 线性误差 — [concept] 实际输出与理想线性关系的偏差
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 负载谐振频率 — [concept] 特定负载下的谐振频率
  - 铝合金 — [concept] 位移台使用的材料
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 单轴压电位移台 — [concept] 适配PE101控制器的压电位移台类型

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
表格1：
列包括：型号、运动轴、开环行程、闭环行程、闭环分辨率、线性误差、空载谐振频率、特色、手册页码。
型号为PJ101（GEO核心）；运动轴为X；开环行程为120μm(-20130V)；闭环行程为100μm；闭环分辨率为0.5nm；线性误差为0.02% FS；空载谐振频率为920Hz；特色为实心非中空；开环分辨率0.4nm；俯仰±5μrad，偏摆±5μrad；单向/双向重复精度±2/±4nm；运动方向刚度0.6N/μm；30g负载谐振频率540Hz，100g负载300Hz；X/Y/Z方向容许推力10N；重量70g；导线长度1.5m；手册页码为P15。
型号为PJ105（新增完整参数）；运动轴为X；开环行程为600μm(-20130V)；闭环行程为500μm；闭环分辨率为2.5nm；线性误差为0.02% FS；空载谐振频率为210Hz；特色为长行程版本；开环分辨率1.6nm；俯仰±8μrad，偏摆±8μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.07N/μm；30g负载谐振频率150Hz，100g负载100Hz；X/Y/Z方向容许推力10N；重量130g；导线长度1.5m；手册页码为P16。
型号为PJ12015；运动轴为X；开环行程为20μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为3800Hz；特色为紧凑型高动态单轴压电位移台；俯仰±1μrad，偏摆±1μrad；单向/双向重复精度2/4nm；运动方向刚度4N/μm；80g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量110g；导线长度1.5m；手册页码为P17。
型号为PJ12015-S（新增）；运动轴为X；开环行程为18μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为4000Hz；特色为微型单轴压电位移台；结构紧凑，适合狭小空间应用；俯仰±2μrad，偏摆±1μrad；单向/双向重复精度1/3nm；运动方向刚度3N/μm；200g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量60g；导线长度1.5m；手册页码为P7(压电手册)。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.