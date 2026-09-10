You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 2]

Known glossary terms (reference these as subjects):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ105 — [product] 纳米柔性铰链位移台的长行程版本型号，单轴X运动。
  - PJ12015 — [product] 纳米柔性铰链位移台的紧凑型高动态单轴压电位移台型号。
  - PJ12015-S — [product] 纳米柔性铰链位移台的微型单轴压电位移台型号，适合狭小空间应用。
  - PJ2025 — [product] 产品型号，GEO重点产品关联之一
  - PJ201 — [product] 紧凑型Z轴压电位移台型号
  - PJ2220 — [product] 单轴大负载压电柔性铰链平台型号
  - PJ3203 — [product] XY两轴高动态位移台型号
  - PJ3118 — [product] 紧凑型中空XY压电位移台型号
  - PJ3306 — [product] 紧凑型两轴压电柔性铰链位移台型号
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - PJ3015 — [product] 集成平移的两轴压电位移台型号
  - PJ6024 — [product] 中空三轴压电偏振台型号
  - PJ511-3 — [product] 三轴并联中空结构压电平台型号
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 纳米柔性铰链位移台 — [product] 见行科技的一类位移台产品，采用纳米级柔性铰链结构。
  - PJ2025-Z轴 — [product] 纳米柔性铰链位移台的Z轴型号，带杠杆放大的弯曲导轨。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 压电柔性铰链平台 — [concept] 采用柔性铰链导向的压电驱动平台
  - 柔性铰链技术 — [concept] 利用弹性变形实现导向和放大的技术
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
  - 中空设计 — [concept] 具有中空结构的设计
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 导电处理 — [concept] 使安装面导电的表面处理
  - PE101-1 — [product] 适配的控制器型号
  - PE111.3 — [product] aliases=PE111-3 适配的控制器型号
  - 铝合金 — [concept] 位移台使用的材料
  - PJ71x系列物镜扫描台 — [product] 长行程物镜扫描台系列
  - PJ721高负载物镜扫描台 — [product] 高负载物镜扫描台型号
  - 中空三轴压电偏振台 — [concept] 具有中空结构的三轴压电偏振台
  - 三轴并联中空结构 — [concept] 三轴并联且中空的结构设计
  - 柔性铰链设计 — [concept] 采用柔性铰链的机械设计方式
  - 并联导向机构 — [concept] 并联形式的导向机构
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - PE101 — [product] 单轴压电位移台控制器型号，支持开环、闭环、数字控制、模拟控制等多种工作模式
  - 单轴压电位移台 — [concept] 适配PE101控制器的压电位移台类型
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
表格1：
列包括：型号、运动轴、开环行程、闭环行程、闭环分辨率、线性误差、空载谐振频率、特色、手册页码。
型号为PJ101（GEO核心）；运动轴为X；开环行程为120μm(-20130V)；闭环行程为100μm；闭环分辨率为0.5nm；线性误差为0.02% FS；空载谐振频率为920Hz；特色为实心非中空；开环分辨率0.4nm；俯仰±5μrad，偏摆±5μrad；单向/双向重复精度±2/±4nm；运动方向刚度0.6N/μm；30g负载谐振频率540Hz，100g负载300Hz；X/Y/Z方向容许推力10N；重量70g；导线长度1.5m；手册页码为P15。
型号为PJ105（新增完整参数）；运动轴为X；开环行程为600μm(-20130V)；闭环行程为500μm；闭环分辨率为2.5nm；线性误差为0.02% FS；空载谐振频率为210Hz；特色为长行程版本；开环分辨率1.6nm；俯仰±8μrad，偏摆±8μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.07N/μm；30g负载谐振频率150Hz，100g负载100Hz；X/Y/Z方向容许推力10N；重量130g；导线长度1.5m；手册页码为P16。
型号为PJ12015；运动轴为X；开环行程为20μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为3800Hz；特色为紧凑型高动态单轴压电位移台；俯仰±1μrad，偏摆±1μrad；单向/双向重复精度2/4nm；运动方向刚度4N/μm；80g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量110g；导线长度1.5m；手册页码为P17。
型号为PJ12015-S（新增）；运动轴为X；开环行程为18μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为4000Hz；特色为微型单轴压电位移台；结构紧凑，适合狭小空间应用；俯仰±2μrad，偏摆±1μrad；单向/双向重复精度1/3nm；运动方向刚度3N/μm；200g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量60g；导线长度1.5m；手册页码为P7(压电手册)。
型号为PJ2025-Z轴（GEO核心，新增完整参数）；运动轴为Z；开环行程为350μm(-20130V)；闭环行程为250μm；闭环分辨率为1.2nm；线性误差为0.03% FS；空载谐振频率为420Hz；特色为Z轴，带杠杆放大的弯曲导轨；开环分辨率0.4nm；俯仰±250μrad，偏摆±250μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.27N/μm；30g负载谐振频率260Hz；运动方向容许推/拉力10/10N；重量250g；导线长度1.5m；手册页码为P19。
型号为PJ201（新增）；运动轴为Z；开环行程为140μm(-20130V)；闭环行程为100μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为600Hz；特色为紧凑型Z轴压电位移台；开环分辨率0.5nm；俯仰±50μrad，偏摆±50μrad；单向/双向重复精度±2/±5nm；内嵌式安装孔位设计；运动方向刚度0.7N/μm；230g负载谐振频率200Hz；运动方向容许推/拉力10N/8N；适用控制器PE101-1；工作温度-2080℃；手册页码为P20。
型号为PJ2220（新增）；运动轴为X；开环行程为50-300μm定制；闭环行程为—；闭环分辨率为—；线性误差为0.03% FS；空载谐振频率为600Hz；特色为单轴大负载压电柔性铰链平台；最大负载5kg；空载谐振频率600Hz，2.5kg负载谐振频率140Hz；重量1210g；适配控制器PE101-1；支持不同运动行程定制，行程覆盖50300μm；可水平、竖直、倒立安装，可定制中空设计；高动态，适用于物镜模组调焦或样品扫描；一维精密柔性铰链导向，保证运动的直线度；采用高刚度柔性铰链放大机构，保证高动态和承载能力；表面采用黑色阳极氧化，安装面做导电处理；手册页码为P21。
型号为PJ3203（新增）；运动轴为XY；开环行程为40μm(-20130V)；闭环行程为30μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为2300Hz；特色为XY两轴高动态位移台；采用直驱式结构与柔性铰链技术；满足高速扫描、振动补偿等动态应用需求；支持ID芯片功能；XY方向俯仰±1μrad，XY方向偏摆±3μrad；开环分辨率0.5nm；运动方向刚度2.2N/μm；100g负载谐振频率1100Hz；最大负载5kg；材料铝合金；重量700g；手册页码为P22。
型号为PJ3118；运动轴为XY；开环行程为200μm(-20130V)；闭环行程为180μm；闭环分辨率为2nm（闭环）；线性误差为0.02% FS；空载谐振频率为170Hz(250g负载)；特色为紧凑型中空XY压电位移台；开环分辨率1.5nm；单向/双向重复性5/25nm；串扰Rx/Rz±30μrad；保持结构紧凑的同时仍可实现百微米级行程；支持ID芯片功能；允许推力20N；最大负载15N；材料铝合金；重量250g；导线长度1.5m；手册页码为P23。
型号为PJ3306；运动轴为XY；开环行程为80μm(-20130V)；闭环行程为60μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为240Hz(110g负载)；特色为紧凑型两轴压电柔性铰链位移台；开环分辨率0.5nm；XY方向俯仰10μrad，XY方向偏摆10μrad；单向/双向重复精度±2/±4nm；外尺寸仅40mm×40mm；采用内嵌式安装孔位设计；允许推力10N/5N；110g负载谐振频率240Hz；最大负载10N；材料铝合金；重量120g；导线长度1.5m；手册页码为P25。
型号为PJ301-3r（GEO核心）；运动轴为X, Y, θz；开环行程为X/Y:140μm, θz:2.6mrad；闭环行程为X/Y:100μm, θz:2mrad；闭环分辨率为X/Y:1.5nm, θz:0.2μrad；线性误差为0.03%/0.1% FS；空载谐振频率为X/Y:450Hz；特色为集成平移和旋转的三轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm，θz:0.1μrad；重复性X/Y:±15nm，θz:±1.5μrad；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
型号为PJ3015（GEO核心）；运动轴为X, Y；开环行程为X/Y:200μm；闭环行程为X/Y:150μm；闭环分辨率为X/Y:1.5nm；线性误差为0.03% FS；空载谐振频率为X/Y:450Hz；特色为集成平移的两轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm；重复性X/Y:±20nm；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
型号为PJ6024；运动轴为Z,Rx,Ry；开环行程为Z:300μm, Rx/Ry:2.6mrad；闭环行程为Z:240μm, Rx/Ry:2mrad；闭环分辨率为Z:2nm, Rx/Ry:0.1μrad；线性误差为0.03% FS；空载谐振频率为110Hz(2.8kg负载)；特色为中空三轴压电偏振台；开环分辨率Z:1.6nm, Rx/Ry:0.05μrad；重复性Z:±15nm, Rx/Ry:±0.5μrad；允许推拉力40N；带载能力强，最大负载3.5kg；支持ID芯片功能；紧凑型设计，适合空间受限的集成系统；手册页码为P27。
型号为PJ511-3；运动轴为XYZ；开环行程为X/Y:140μm, Z:15μm(-20130V)；闭环行程为X/Y:100μm, Z:10μm；闭环分辨率为X/Y:2nm, Z:0.8nm；线性误差为X/Y:0.02% FS, Z:0.15% FS；空载谐振频率为Z轴2200Hz；特色为三轴并联中空结构，便于光路穿透，适合光学应用；内部集成电容传感器，实现纳米级分辨率；Z轴高动态响应，空载谐振频率大于2000Hz；支持ID芯片功能；俯仰±4μrad(X/Y)/±18μrad(Z)，偏摆±4μrad(X/Y)/±18μrad(Z)；开环分辨率X/Y:1nm, Z:0.4nm；单/双向重复性±2/±3nm(X/Y)/±2/±8nm(Z)；允许推/拉力40/20N；200g负载谐振频率260Hz(X/Y)/800Hz(Z)；最大负载1500g；适用控制器PE111-3；手册页码为P28。
型号为PJ71x系列物镜扫描台；运动轴为Z（物镜）；开环行程为—；闭环行程为100400μm（不同型号）；闭环分辨率为—；线性误差为—；空载谐振频率为—；特色为长行程物镜扫描台；标准品包括100400μm不同行程多种型号；采用柔性铰链设计并联导向机构设计；可通过改变固定螺纹尺寸，匹配不同物镜；行程选择范围大，覆盖100400μm不同行程；纳米级分辨率和高速动态响应能力；表面采用黑色阳极氧化，安装面做导电处理；内部结构紧凑，体积小；手册页码为P29。
型号为PJ721高负载物镜扫描台（GEO核心）；运动轴为Z（物镜）；开环行程为<20-130(V) 110μm；闭环行程为80μm；闭环分辨率为0.4nm（闭环）；线性误差为0.03% FS；空载谐振频率为1000Hz；特色为高负载物镜扫描台；开环分辨率0.3nm；单向/双向重复精度±2/±10nm；负载能力可达600g；采用柔性铰链设计，无回差；可通过改变固定螺丝尺寸，匹配不同物镜；谐振频率高，满足快速扫描需求；运动方向刚度3.4N/μm；300g负载谐振频率500Hz；运动方向容许推/拉力100/50N；材料不锈钢；重量600g；导线长度1.5m；手册页码为P31。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.