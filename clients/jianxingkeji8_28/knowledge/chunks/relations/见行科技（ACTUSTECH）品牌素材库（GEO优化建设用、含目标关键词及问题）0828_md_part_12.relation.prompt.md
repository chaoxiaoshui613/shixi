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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 12]

Known glossary terms (extract relations ONLY between these):
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - PJ3015 — [product] 集成平移的两轴压电位移台型号
  - PJ6024 — [product] 中空三轴压电偏振台型号
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 并联运动学设计 — [concept] 多个运动轴并联驱动的设计方法
  - 开环行程 — [concept] 开环控制下的位移范围
  - 闭环行程 — [concept] 闭环控制下的位移范围
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 线性误差 — [concept] 实际输出与理想线性关系的偏差
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 负载谐振频率 — [concept] 特定负载下的谐振频率
  - ID芯片功能 — [concept] 识别芯片以存储和读取位移台信息的功能
  - 内嵌式安装孔位设计 — [concept] 安装孔位内嵌于结构中的设计
  - 大通孔设计 — [concept] 具有较大中心通孔的设计
  - PE111.3 — [product] aliases=PE111-3 适配的控制器型号
  - 铝合金 — [concept] 位移台使用的材料
  - 中空三轴压电偏振台 — [concept] 具有中空结构的三轴压电偏振台
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
上文：m；采用内嵌式安装孔位设计；允许推力10N/5N；110g负载谐振频率240Hz；最大负载10N；材料铝合金；重量120g；导线长度1.5m；手册页码为P25。
型号为PJ301-3r（GEO核心）；运动轴为X, Y, θz；开环行程为X/Y:140μm, θz:2.6mrad；闭环行程为X/Y:100μm, θz:2mrad；闭环分辨率为X/Y:1.5nm, θz:0.2μrad；线性误差为0.03%/0.1% FS；空载谐振频率为X/Y:450Hz；特色为集成平移和旋转的三轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm，θz:0.1μrad；重复性X/Y:±15nm，θz:±1.5μrad；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
型号为PJ3015（GEO核心）；运动轴为X, Y；开环行程为X/Y:200μm；闭环行程为X/Y:150μm；闭环分辨率为X/Y:1.5nm；线性误差为0.03% FS；空载谐振频率为X/Y:450Hz；特色为集成平移的两轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm；重复性X/Y:±20nm；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
型号为PJ6024；运动轴为Z,Rx,Ry；开环行程为Z:300μm, Rx/Ry:2.6mrad；闭环行程为Z:240μm, Rx/Ry:2mrad；闭环分辨率为Z:2nm, Rx/Ry:0.1μrad；线性误差为0.03% FS；空载谐振频率为110Hz(2.8kg负载)；特色为中空三轴压电偏振台；开环分辨率Z:1.6nm, Rx/Ry:0.05μrad；重复性Z:±15nm, Rx/Ry:±0.5μrad；允许推拉力40N；带载能力强，最大负载3.5kg；支持ID芯片功能；紧凑型设计，适合空间受限的集成系统；手册页码为P27。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.