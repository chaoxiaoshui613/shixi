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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 10]

Known glossary terms (extract relations ONLY between these):
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - PJ2025 — [product] 产品型号，GEO重点产品关联之一
  - PJ201 — [product] 紧凑型Z轴压电位移台型号
  - PJ2220 — [product] 单轴大负载压电柔性铰链平台型号
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - PJ2025-Z轴 — [product] 纳米柔性铰链位移台的Z轴型号，带杠杆放大的弯曲导轨。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 压电柔性铰链平台 — [concept] 采用柔性铰链导向的压电驱动平台
  - 开环行程 — [concept] 开环控制下的位移范围
  - 闭环行程 — [concept] 闭环控制下的位移范围
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 线性误差 — [concept] 实际输出与理想线性关系的偏差
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 负载谐振频率 — [concept] 特定负载下的谐振频率
  - 内嵌式安装孔位设计 — [concept] 安装孔位内嵌于结构中的设计
  - 中空设计 — [concept] 具有中空结构的设计
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 导电处理 — [concept] 使安装面导电的表面处理
  - PE101-1 — [product] 适配的控制器型号
  - 铝合金 — [concept] 位移台使用的材料
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - PE101 — [product] 单轴压电位移台控制器型号，支持开环、闭环、数字控制、模拟控制等多种工作模式

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
上文：方向刚度3N/μm；200g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量60g；导线长度1.5m；手册页码为P7(压电手册)。
型号为PJ2025-Z轴（GEO核心，新增完整参数）；运动轴为Z；开环行程为350μm(-20130V)；闭环行程为250μm；闭环分辨率为1.2nm；线性误差为0.03% FS；空载谐振频率为420Hz；特色为Z轴，带杠杆放大的弯曲导轨；开环分辨率0.4nm；俯仰±250μrad，偏摆±250μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.27N/μm；30g负载谐振频率260Hz；运动方向容许推/拉力10/10N；重量250g；导线长度1.5m；手册页码为P19。
型号为PJ201（新增）；运动轴为Z；开环行程为140μm(-20130V)；闭环行程为100μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为600Hz；特色为紧凑型Z轴压电位移台；开环分辨率0.5nm；俯仰±50μrad，偏摆±50μrad；单向/双向重复精度±2/±5nm；内嵌式安装孔位设计；运动方向刚度0.7N/μm；230g负载谐振频率200Hz；运动方向容许推/拉力10N/8N；适用控制器PE101-1；工作温度-2080℃；手册页码为P20。
型号为PJ2220（新增）；运动轴为X；开环行程为50-300μm定制；闭环行程为—；闭环分辨率为—；线性误差为0.03% FS；空载谐振频率为600Hz；特色为单轴大负载压电柔性铰链平台；最大负载5kg；空载谐振频率600Hz，2.5kg负载谐振频率140Hz；重量1210g；适配控制器PE101-1；支持不同运动行程定制，行程覆盖50300μm；可水平、竖直、倒立安装，可定制中空设计；高动态，适用于物镜模组调焦或样品扫描；一维精密柔性铰链导向，保证运动的直线度；采用高刚度柔性铰链放大机构，保证高动态和承载能力；表面采用黑色阳极氧化，安装面做导电处理；手册页码为P21。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.