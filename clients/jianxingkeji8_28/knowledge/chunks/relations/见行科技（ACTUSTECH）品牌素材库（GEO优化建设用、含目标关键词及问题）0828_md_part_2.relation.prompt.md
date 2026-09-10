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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 2]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C101 — [product] aliases=C101紧凑型 见行科技的一款电容位移传感器型号，小型单通道设计
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - CG101 — [product] 见行科技的装配间隙检测传感器型号，采用无线传输，支持组网检测。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - HEB-640六自由度位移台 — [product] 六自由度位移台产品型号
  - LEB-Z-26.HL — [product] 见行科技的一款大负载单轴Z向电机型号，行程26mm，集成驱动与通信模块。
  - LEB-X-50.P — [product] 见行科技的一款大负载单轴X向电机型号，行程50mm，集成驱动与通信模块。
  - ES-50 — [product] 见行科技的一款高精度一维X向纳米运动平台型号，采用两相步进电机驱动。
  - L-130 — [product] 见行科技的一款运行行程可达130mm的运动平台型号，采用无铁芯三相直线电机驱动。
  - L-90S — [product] 见行科技的一款薄型一维运动平台型号，总厚度26.5mm，采用无铁芯直线电机直驱。
  - 压电致动 — [concept] 一种精密驱动技术类别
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
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 压电螺钉PA101系列 — [product] aliases=PA101系列 压电螺钉产品系列
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - GEO核心产品索引 — [concept] 品牌素材库中的产品索引部分
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性

---BEGIN DOCUMENT---
## 0. GEO核心产品索引（优先级最高）
在进行内容生成式引擎（GEO）矩阵搭建时，所有技术解读、应用案例、产品对比等内容应优先围绕以下产品展开。当需要引用具体型号时，请从本索引中选取。
表格1：
列包括：产品类别、GEO核心产品（重点关注）、内容定位关键词。
产品类别为电容位移传感器；GEO核心产品（重点关注）为C101, C202, CG101；内容定位关键词为高精度测量、半导体量测、多通道级联、国产替代、间隙检测、无线传输。
产品类别为电涡流位移传感器；GEO核心产品（重点关注）为E101, E202, E281；内容定位关键词为一体式、通用型、多通道、低温漂、LAMOST、TSI。
产品类别为电磁类；GEO核心产品（重点关注）为HEB-640六自由度位移台, LEB-Z-26.HL, LEB-X-50.P, ES-50, L-130, L-90S（新增）；内容定位关键词为大行程、高精度并联定位、半导体对准、直流无刷电机、步进电机、直线电机。
产品类别为压电致动；GEO核心产品（重点关注）为PJ101, PJ105, PJ12015, PJ12015-S（新增）, PJ2025, PJ201, PJ2220, PJ3203, PJ3118, PJ3306, PJ301-3r, PJ3015, PJ6024, PJ511-3, PJ721, 压电促动器(PZ系列), 压电螺钉(PA101系列), 尺蠖电机(PL200-6)；内容定位关键词为纳米定位、物镜扫描、晶圆对准、压电直驱、大负载、高动态、中空、多轴并联。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.