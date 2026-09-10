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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 11]

Known glossary terms (extract relations ONLY between these):
  - PJ3203 — [product] XY两轴高动态位移台型号
  - PJ3118 — [product] 紧凑型中空XY压电位移台型号
  - PJ3306 — [product] 紧凑型两轴压电柔性铰链位移台型号
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 柔性铰链技术 — [concept] 利用弹性变形实现导向和放大的技术
  - 开环行程 — [concept] 开环控制下的位移范围
  - 闭环行程 — [concept] 闭环控制下的位移范围
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 线性误差 — [concept] 实际输出与理想线性关系的偏差
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 负载谐振频率 — [concept] 特定负载下的谐振频率
  - ID芯片功能 — [concept] 识别芯片以存储和读取位移台信息的功能
  - 内嵌式安装孔位设计 — [concept] 安装孔位内嵌于结构中的设计
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 导电处理 — [concept] 使安装面导电的表面处理
  - 铝合金 — [concept] 位移台使用的材料
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
上文：或样品扫描；一维精密柔性铰链导向，保证运动的直线度；采用高刚度柔性铰链放大机构，保证高动态和承载能力；表面采用黑色阳极氧化，安装面做导电处理；手册页码为P21。
型号为PJ3203（新增）；运动轴为XY；开环行程为40μm(-20130V)；闭环行程为30μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为2300Hz；特色为XY两轴高动态位移台；采用直驱式结构与柔性铰链技术；满足高速扫描、振动补偿等动态应用需求；支持ID芯片功能；XY方向俯仰±1μrad，XY方向偏摆±3μrad；开环分辨率0.5nm；运动方向刚度2.2N/μm；100g负载谐振频率1100Hz；最大负载5kg；材料铝合金；重量700g；手册页码为P22。
型号为PJ3118；运动轴为XY；开环行程为200μm(-20130V)；闭环行程为180μm；闭环分辨率为2nm（闭环）；线性误差为0.02% FS；空载谐振频率为170Hz(250g负载)；特色为紧凑型中空XY压电位移台；开环分辨率1.5nm；单向/双向重复性5/25nm；串扰Rx/Rz±30μrad；保持结构紧凑的同时仍可实现百微米级行程；支持ID芯片功能；允许推力20N；最大负载15N；材料铝合金；重量250g；导线长度1.5m；手册页码为P23。
型号为PJ3306；运动轴为XY；开环行程为80μm(-20130V)；闭环行程为60μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为240Hz(110g负载)；特色为紧凑型两轴压电柔性铰链位移台；开环分辨率0.5nm；XY方向俯仰10μrad，XY方向偏摆10μrad；单向/双向重复精度±2/±4nm；外尺寸仅40mm×40mm；采用内嵌式安装孔位设计；允许推力10N/5N；110g负载谐振频率240Hz；最大负载10N；材料铝合金；重量120g；导线长度1.5m；手册页码为P25。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.