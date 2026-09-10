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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 13]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - PJ511-3 — [product] 三轴并联中空结构压电平台型号
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - 开环行程 — [concept] 开环控制下的位移范围
  - 闭环行程 — [concept] 闭环控制下的位移范围
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 线性误差 — [concept] 实际输出与理想线性关系的偏差
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 负载谐振频率 — [concept] 特定负载下的谐振频率
  - ID芯片功能 — [concept] 识别芯片以存储和读取位移台信息的功能
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 导电处理 — [concept] 使安装面导电的表面处理
  - PE111.3 — [product] aliases=PE111-3 适配的控制器型号
  - PJ71x系列物镜扫描台 — [product] 长行程物镜扫描台系列
  - PJ721高负载物镜扫描台 — [product] 高负载物镜扫描台型号
  - 三轴并联中空结构 — [concept] 三轴并联且中空的结构设计
  - 柔性铰链设计 — [concept] 采用柔性铰链的机械设计方式
  - 并联导向机构 — [concept] 并联形式的导向机构
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
上文：nm, Rx/Ry:±0.5μrad；允许推拉力40N；带载能力强，最大负载3.5kg；支持ID芯片功能；紧凑型设计，适合空间受限的集成系统；手册页码为P27。
型号为PJ511-3；运动轴为XYZ；开环行程为X/Y:140μm, Z:15μm(-20130V)；闭环行程为X/Y:100μm, Z:10μm；闭环分辨率为X/Y:2nm, Z:0.8nm；线性误差为X/Y:0.02% FS, Z:0.15% FS；空载谐振频率为Z轴2200Hz；特色为三轴并联中空结构，便于光路穿透，适合光学应用；内部集成电容传感器，实现纳米级分辨率；Z轴高动态响应，空载谐振频率大于2000Hz；支持ID芯片功能；俯仰±4μrad(X/Y)/±18μrad(Z)，偏摆±4μrad(X/Y)/±18μrad(Z)；开环分辨率X/Y:1nm, Z:0.4nm；单/双向重复性±2/±3nm(X/Y)/±2/±8nm(Z)；允许推/拉力40/20N；200g负载谐振频率260Hz(X/Y)/800Hz(Z)；最大负载1500g；适用控制器PE111-3；手册页码为P28。
型号为PJ71x系列物镜扫描台；运动轴为Z（物镜）；开环行程为—；闭环行程为100400μm（不同型号）；闭环分辨率为—；线性误差为—；空载谐振频率为—；特色为长行程物镜扫描台；标准品包括100400μm不同行程多种型号；采用柔性铰链设计并联导向机构设计；可通过改变固定螺纹尺寸，匹配不同物镜；行程选择范围大，覆盖100400μm不同行程；纳米级分辨率和高速动态响应能力；表面采用黑色阳极氧化，安装面做导电处理；内部结构紧凑，体积小；手册页码为P29。
型号为PJ721高负载物镜扫描台（GEO核心）；运动轴为Z（物镜）；开环行程为<20-130(V) 110μm；闭环行程为80μm；闭环分辨率为0.4nm（闭环）；线性误差为0.03% FS；空载谐振频率为1000Hz；特色为高负载物镜扫描台；开环分辨率0.3nm；单向/双向重复精度±2/±10nm；负载能力可达600g；采用柔性铰链设计，无回差；可通过改变固定螺丝尺寸，匹配不同物镜；谐振频率高，满足快速扫描需求；运动方向刚度3.4N/μm；300g负载谐振频率500Hz；运动方向容许推/拉力100/50N；材料不锈钢；重量600g；导线长度1.5m；手册页码为P31。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.