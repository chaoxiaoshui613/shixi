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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 7]

Known glossary terms (reference these as subjects):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 柔性铰链台 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - 数字控制 — [concept] 控制器支持的一种工作模式，采用数字信号
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - PIPhysikInstrumente — [product] aliases=PhysikInstrumente 德国竞品公司，全球压电定位龙头
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - PICMA陶瓷 — [concept] PI公司的压电陶瓷技术，具有长寿命特点
  - P-621 — [product] PI公司的对标产品型号，对应见行PJ101
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - Micro-Epsilon米铱 — [product] aliases=Micro-Epsilon 德国竞品公司，高端传感器领导者
  - 光谱共焦传感器 — [product] Micro-Epsilon的传感器类型
  - capaNCDT — [product] Micro-Epsilon的电容传感器产品系列，对应见行C202
  - SmarAct — [product] 德国竞品公司，超紧凑纳米定位专家
  - 压电直线台 — [product] 一种基于压电驱动的直线运动平台
  - SLC-17 — [product] SmarAct的压电直线台型号，高度仅8.5mm
  - SLC系列 — [product] SmarAct的压电直线台产品系列
  - Aerotech — [product] 美国竞品公司，精密运动控制领域厂商。
  - Newport — [product] 美国竞品公司，光学综合供应商。
  - piezosystemjena — [product] 德国竞品公司，中高端OEM定制厂商。
  - nPoint — [product] 美国竞品公司，高端纳米定位专家。
  - Queensgate — [product] 英国竞品公司，显微镜纳米定位领导者。
  - 哈尔滨芯明天 — [product] 中国竞品公司，国产压电纳米定位龙头。
  - 无锡厚德 — [product] 中国竞品公司，旋转机械监测厂商。
  - 天津善测 — [product] 中国竞品公司，高端装备在线监测厂商。
  - 多场低温科技 — [product] 中国竞品公司，极端环境纳米运动控制方案商。
  - 阿米精控 — [product] 中国竞品公司，皮米级电容传感器新锐。
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - 无铁芯电机 — [concept] 无铁芯结构的电机，用于精密运动控制。
  - 激光振镜 — [concept] 激光扫描用振镜，精密定位组件。
  - XPS控制器 — [product] Newport的控制器产品，用于运动控制。
  - 光学平台 — [concept] 光学实验用隔振平台，精密支撑设备。
  - 物镜定位器 — [concept] 用于物镜精密定位的装置。
  - Z轴台 — [concept] Z轴方向纳米定位平台。
  - XY台 — [concept] XY平面纳米定位平台。
  - 晶圆台 — [concept] 用于晶圆定位的精密平台。
  - TSI仪表 — [concept] 汽轮机监测仪表，用于旋转机械。
  - 叶尖间隙系统 — [concept] 测量叶片尖端间隙的系统。
  - 主轴误差分析仪 — [concept] 分析主轴回转误差的仪器。
  - 赛米精密 — [product] 一家竞品公司，生产六自由度定位台等精密定位产品
  - 三英精控 — [product] 一家竞品公司，生产纳米定位台、电容传感器等超精密运动控制产品
  - 纳米定位台 — [concept] 一种能够实现纳米级定位精度的定位平台
  - 偏摆镜 — [concept] 一种用于光束偏转或角度调整的镜片装置
  - 气浮平台 — [concept] 一种利用气体悬浮原理实现高精度运动或隔振的平台
  - 隐冠半导体 — [product] 一家竞品公司，生产精密运动台、压电产品等半导体装备精密运动系统
  - 精密运动台 — [concept] 一种用于精密定位和运动控制的平台设备
  - 压电产品 — [concept] 基于压电效应原理的各类产品，如压电位移台、压电促动器等
  - 特种电机 — [concept] 具有特殊性能或用途的电机
  - 汉诺精密 — [product] 一家竞品公司，生产纳米级压电平台等产品
  - 纳米级压电平台 — [concept] 一种基于压电驱动、可实现纳米级定位精度的平台
  - 卓立汉光 — [product] 一家竞品公司，生产压电台、扫描台等光学精密运动产品
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备
  - 六轴并联 — [concept] 一种具有六个轴并联结构的定位机构
  - 低温压电 — [concept] 适用于低温环境的压电产品
  - 卓聚科技 — [product] 一家竞品公司，生产压电直线/旋转台、超低温系列等产品
  - 超低温系列 — [concept] 适用于超低温环境的系列产品
  - M-Nanox — [product] 一家竞品公司，生产压电直线台、纳米操作机等产品
  - 纳米操作机 — [concept] 一种用于纳米尺度操作或定位的机器
  - 偏摆台 — [concept] 一种用于角度偏转或调整的平台
  - 零振装备 — [product] 一家竞品公司，生产精密隔振平台
  - 精密隔振平台 — [concept] 一种用于隔离振动、提供稳定支撑的平台
  - PJ系列 — [product] 压电直驱技术的代表产品系列
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
表格1：
列包括：竞品公司、地区、对标产品、核心精度/优势、主要应用行业、市场定位、价格梯队、核心竞争劣势、核心对标见行产品、核心参数差距、采购/合作优势。
竞品公司为PI (Physik Instrumente)；地区为德国；对标产品为柔性铰链台、促动器、六足、控制器；核心精度/优势为全球压电定位龙头，pm级分辨率，PICMA陶瓷寿命；主要应用行业为半导体、光子学、航空航天等；市场定位为全球行业标杆；价格梯队为最高；核心竞争劣势为价格极高，交付8-16周，本地化弱；核心对标见行产品为P-621 ↔ PJ101；六足 ↔ 六自由度位移台；核心参数差距为见行优势：ID芯片、价格30-50%、交付1-4周、本地定制；采购/合作优势为行业品牌标杆。
竞品公司为Micro-Epsilon米铱；地区为德国；对标产品为电容/电涡流/光谱共焦传感器；核心精度/优势为电容30pm分辨率，电涡流频响100kHz，-270800℃；主要应用行业为半导体、汽车、航空航天；市场定位为全球高端传感器领导者；价格梯队为高；核心竞争劣势为不做压电位移台，单件价格高；核心对标见行产品为capaNCDT ↔ C202；电涡流 ↔ E202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为传感器行业标杆。
竞品公司为SmarAct；地区为德国；对标产品为压电直线台、六足、旋转台；核心精度/优势为SLC-17仅8.5mm高，重复精度±25nm，UHV/低温兼容；主要应用行业为半导体、显微镜、真空；市场定位为超紧凑纳米定位专家；价格梯队为中高；核心竞争劣势为行程偏小，闭环精度不如PI；核心对标见行产品为SLC系列 ↔ 见行；核心参数差距为见行优势：精度更高、价格40-60%；采购/合作优势为超紧凑设计可借鉴。
竞品公司为Aerotech；地区为美国；对标产品为压电台、无铁芯电机、激光振镜；核心精度/优势为闭环线性度0.007%，0.05nm分辨率；主要应用行业为半导体、激光加工；市场定位为精密运动全方案；价格梯队为高；核心竞争劣势为压电产品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
竞品公司为Newport；地区为美国(MKS)；对标产品为压电台、XPS控制器、光学平台；核心精度/优势为光学平台全球领先，0.2nm分辨率；主要应用行业为光学、激光、科研；市场定位为光学综合供应商；价格梯队为高；核心竞争劣势为压电产品不够专精，交期长；核心对标见行产品为NP系列 ↔ PJ系列；核心参数差距为见行优势：闭环线性度更优、ID芯片；采购/合作优势为光学市场渠道。
竞品公司为piezosystem jena；地区为德国；对标产品为单/三轴台、物镜定位器、促动器；核心精度/优势为0.2nm开环分辨率，行程至1500μm，大负载20kg；主要应用行业为半导体、光刻；市场定位为中高端OEM定制；价格梯队为中高；核心竞争劣势为产品线不如PI全，无长行程惯性产品；核心对标见行产品为PX系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%更优、ID芯片；采购/合作优势为30年品牌积淀。
竞品公司为nPoint；地区为美国；对标产品为单/双/三轴纳米台、控制器；核心精度/优势为线性度0.01%，位置噪声0.2nm，谐振1.4kHz；主要应用行业为AFM、纳米光刻；市场定位为高端纳米定位专家；价格梯队为高端；核心竞争劣势为产品线窄，无促动器/惯性产品；核心对标见行产品为NPX60 ↔ PJ101；核心参数差距为见行优势：ID芯片、价格30-50%；采购/合作优势为AFM市场参考。
竞品公司为Queensgate；地区为英国(Prior)；对标产品为Z轴台、XY台、晶圆台、控制器；核心精度/优势为首创电容闭环，24位数字控制，SP超薄13.7mm；主要应用行业为显微镜、AFM；市场定位为显微镜纳米定位领导者；价格梯队为中高端；核心竞争劣势为线性度0.2%一般，偏重显微镜；核心对标见行产品为SP系列 ↔ PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
竞品公司为哈尔滨芯明天；地区为中国；对标产品为单/多轴压电台、促动器、控制器；核心精度/优势为国产先行者，闭环线性度0.05%FS，可定制低温/真空；主要应用行业为半导体、显微镜；市场定位为国产压电纳米定位龙头；价格梯队为中；核心竞争劣势为线性度0.05%不如见行，无电容/电涡流传感器；核心对标见行产品为XP-630 ↔ PJ101；核心参数差距为见行优势：线性度0.02%更优、电容传感器、ID芯片；采购/合作优势为国产先行者品牌。
竞品公司为无锡厚德；地区为中国；对标产品为振动/位移变送器、TSI仪表；核心精度/优势为工业级可靠性，4-20mA输出；主要应用行业为电力、石化、汽轮机；市场定位为旋转机械监测；价格梯队为低；核心竞争劣势为非压电纳米定位领域，精度为工业级；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，非直接竞品；采购/合作优势为可互补合作。
竞品公司为天津善测；地区为中国；对标产品为电容/电涡流传感器、叶尖间隙系统；核心精度/优势为亚纳米级，高温电容，与天大实验室合作；主要应用行业为航空航天、电力；市场定位为高端装备在线监测；价格梯队为中；核心竞争劣势为不做压电位移台，未形成闭环控制；核心对标见行产品为nanoCDMS ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为航空航天客户资源。
竞品公司为多场低温科技；地区为中国；对标产品为低温压电旋转/扫描/线性台；核心精度/优势为30mK超低温，UHV兼容，35T强磁场；主要应用行业为量子计算、低温物理；市场定位为极端环境纳米运动控制唯一国产方案；价格梯队为中高；核心竞争劣势为常温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
竞品公司为阿米精控；地区为中国；对标产品为电容传感器、主轴误差分析仪；核心精度/优势为分辨率0.02nm，线性度0.015%，带宽2kHz；主要应用行业为压电微位移、电子显微镜；市场定位为皮米级电容传感器国产新锐；价格梯队为中高；核心竞争劣势为仅传感器无位移台，产品线极窄；核心对标见行产品为PC06 ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为可作传感器供应商。
竞品公司为赛米精密；地区为中国；对标产品为六自由度定位台；核心精度/优势为设计分辨率2.5nm，250kg大负载，行程100mm/60°；主要应用行业为半导体、精密光学；市场定位为六自由度大负载定位平台；价格梯队为中；核心竞争劣势为分辨率2.5nm较粗糙，品牌知名度低；核心对标见行产品为SH-660 ↔ 见行无六足；核心参数差距为见行优势：纳米级精度远超2.5nm；采购/合作优势为六足大负载可互补。
竞品公司为三英精控；地区为中国；对标产品为纳米定位台、电容传感器、偏摆镜、气浮平台；核心精度/优势为国家级专精特新小巨人，闭环分辨率0.1nm，自研电容传感器；主要应用行业为半导体、大科学装置；市场定位为国产超精密运动控制标杆；价格梯队为中；核心竞争劣势为闭环线性度未公开0.02%级别，无ID芯片；核心对标见行产品为NS系列 ↔ 见行；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为国家标准制定者。
竞品公司为隐冠半导体；地区为中国；对标产品为精密运动台、压电产品、特种电机；核心精度/优势为国家级专精特新小巨人，400+人，专利400+；主要应用行业为半导体装备；市场定位为半导体装备精密运动系统核心供应商；价格梯队为中高；核心竞争劣势为压电产品线较弱，侧重半导体集成方案；核心对标见行产品为VLS200 ↔ 见行；核心参数差距为见行优势：压电位移台更专精、线性度0.02%；采购/合作优势为半导体设备渠道。
竞品公司为汉诺精密；地区为中国；对标产品为纳米级压电平台（定制）；核心精度/优势为亚纳米分辨率0.5nm，±3nm定位精度，ID芯片，真空兼容；主要应用行业为半导体检测、AFM；市场定位为国产纳米级压电平台领航者；价格梯队为中；核心竞争劣势为2022年才推出压电产品，产品线窄；核心对标见行产品为纳米压电平台 ↔ PJ系列；核心参数差距为见行优势：产品线更完整、品牌积累更长；采购/合作优势为定制化可参考。
竞品公司为卓立汉光；地区为中国；对标产品为压电台、扫描台、六轴并联、低温压电；核心精度/优势为闭环分辨率0.2nm，光谱仪+运动控制综合方案；主要应用行业为半导体、光学、材料；市场定位为光学精密运动综合供应商；价格梯队为中；核心竞争劣势为闭环线性度未突出0.02%，无ID芯片；核心对标见行产品为S系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为光学市场渠道。
竞品公司为卓聚科技；地区为中国；对标产品为压电直线/旋转台、超低温系列、PECVD；核心精度/优势为超低温-269℃兼容，旋转台360°行程；主要应用行业为半导体、真空、低温；市场定位为真空/低温压电+镀膜综合供应商；价格梯队为中；核心竞争劣势为压电台精度一般（20nm），无电容/电涡流传感器；核心对标见行产品为NF系列 ↔ PJ系列；核心参数差距为见行优势：精度远高于20nm；采购/合作优势为设备整体方案可互补。
竞品公司为M-Nanox；地区为苏州；对标产品为压电直线台、纳米操作机、偏摆台、六足；核心精度/优势为开环分辨率0.4nm，12-80mm跨尺度，SEM用4×3操作机；主要应用行业为半导体检测、SEM/FIB；市场定位为SEM纳米操作/跨尺度定位新锐；价格梯队为中；核心竞争劣势为品牌非常新，重复定位±100nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
竞品公司为零振装备；地区为中国；对标产品为精密隔振平台；核心精度/优势为准零刚度隔振技术，主被动混合隔振；主要应用行业为精密测量、光学实验；市场定位为精密隔振解决方案；价格梯队为低-中；核心竞争劣势为非压电定位领域，产品为隔振；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，隔振是定位系统上游配套；采购/合作优势为可作系统级方案互补。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.