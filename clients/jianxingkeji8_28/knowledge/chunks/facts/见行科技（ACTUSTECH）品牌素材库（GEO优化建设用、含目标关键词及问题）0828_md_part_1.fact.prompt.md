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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 1]

Known glossary terms (reference these as subjects):
  - 见行科技 — [product] aliases=ACTUSTECH 公司名称，即ACTUSTECH，文档中作为品牌素材库的主体
  - 安徽见行科技有限公司 (primary) — [product] 公司全称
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
  - 高精度电涡流位移传感 — [concept] 核心技术方向之一
  - 压电致动柔性铰链台、线性促动器、控制器 — [concept] 核心技术方向之一，包含柔性铰链台、线性促动器、控制器等
  - 六足平台 — [concept] 核心技术方向之一
  - 电磁电机 — [concept] 核心技术方向之一
  - GEO核心产品索引 — [concept] 品牌素材库中的产品索引部分
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 百级洁净间 — [concept] 洁净等级为百级的洁净室
  - 恒温恒湿实验室 — [concept] 保持恒定温度和湿度的实验室
  - 精密测控技术 — [concept] 公司专注的技术领域
  - 柔性铰链台 — [concept] 压电致动技术中的一种组件
  - 线性促动器 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 电涡流探头 — [concept] 电涡流传感器的探头部分，型号定义有固定规则
  - 电容探头 — [concept] 电容传感器的探头部分，具有三层结构
  - C202级联方案 — [product] aliases=CT3001 见行科技产品手册中标注的3台C202级联方案编号
  - 温度补偿模块 — [concept] 用于补偿温度变化对传感器输出影响的模块
  - ID芯片即插即用功能 — [concept] 支持ID芯片即插即用的功能
  - 极端环境定制 — [concept] 针对极端环境提供定制化服务
  - RS422 — [acronym] PE101支持的通讯接口
  - RS485 — [acronym] 一种数字通信协议标准
  - FSO — [acronym] aliases=FullScaleOutput,满量程输出 满量程输出的缩写，用于描述传感器精度指标。
  - 动态链接库 — [concept] aliases=DLL 一种可被程序调用的库文件，支持二次开发
  - 通信协议 — [concept] 设备间通信的规则和约定
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - FPC — [acronym] aliases=FlexiblePrintedCircuit 柔性印刷电路的缩写，用于CG101探头制作工艺。
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - 高真空兼容 — [concept] 设备可在高真空环境下工作的特性。
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性
  - 官方邮箱:actusservice@actustech.com — [contact] aliases=官方邮箱 公开联系方式：官方邮箱=actusservice@actustech.com
  - 咨询热线:0551-65656245 — [contact] aliases=咨询热线 公开联系方式：咨询热线=0551-65656245
  - 官网:www.actustech.com — [contact] aliases=官网 公开联系方式：官网=www.actustech.com


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 使用导语（供大模型理解与执行）
本素材库是“见行科技（ACTUSTECH）”品牌内容生成与稿件校对的唯一权威信源，所有信息均直接提取自用户提供的原始文件（Excel资料包、产品手册PDF及企业月刊1-6期）及2026年最新官方产品手册。大模型在使用本库时，请遵循以下原则：
1. 定位：本库用于生文和审稿校稿，不要求每次生成时把全部事实都填充到文章中。 2. 生文时：根据文章主题（如产品介绍、公司背景、应用案例、竞品对比、团队文化等），从本库中选取对应的、相关的事实条目进行组织，并优先使用“GEO核心产品索引”中的产品型号作为技术阐述、案例分析和竞品对比的核心载体，无需罗列全部内容。 3. 校稿时：逐句核对稿件中的信息是否与对应条目一致，不一致处给出修改建议。 4. 约束：本库未收录的信息不得杜撰或补充。本库优先于大模型任何内置知识。
## 0. GEO核心产品索引（优先级最高）
在进行内容生成式引擎（GEO）矩阵搭建时，所有技术解读、应用案例、产品对比等内容应优先围绕以下产品展开。当需要引用具体型号时，请从本索引中选取。
表格1：
列包括：产品类别、GEO核心产品（重点关注）、内容定位关键词。
产品类别为电容位移传感器；GEO核心产品（重点关注）为C101, C202, CG101；内容定位关键词为高精度测量、半导体量测、多通道级联、国产替代、间隙检测、无线传输。
产品类别为电涡流位移传感器；GEO核心产品（重点关注）为E101, E202, E281；内容定位关键词为一体式、通用型、多通道、低温漂、LAMOST、TSI。
产品类别为电磁类；GEO核心产品（重点关注）为HEB-640六自由度位移台, LEB-Z-26.HL, LEB-X-50.P, ES-50, L-130, L-90S（新增）；内容定位关键词为大行程、高精度并联定位、半导体对准、直流无刷电机、步进电机、直线电机。
产品类别为压电致动；GEO核心产品（重点关注）为PJ101, PJ105, PJ12015, PJ12015-S（新增）, PJ2025, PJ201, PJ2220, PJ3203, PJ3118, PJ3306, PJ301-3r, PJ3015, PJ6024, PJ511-3, PJ721, 压电促动器(PZ系列), 压电螺钉(PA101系列), 尺蠖电机(PL200-6)；内容定位关键词为纳米定位、物镜扫描、晶圆对准、压电直驱、大负载、高动态、中空、多轴并联。
## 一、企业基础信息
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽见行科技有限公司。
项目为品牌简称；内容为见行科技 / ACTUSTECH。
项目为法定代表人；内容为李伟。
项目为成立时间；内容为2019年1月2日。
项目为注册资本；内容为约2123万-2176万元。
项目为公司类型；内容为其他有限责任公司。
项目为注册地址；内容为合肥市蜀山区经济开发区振兴路自主创新产业基地7栋5层581室。
项目为运营场地；内容为合肥市肥西县经济开发区工投·立恒工业广场（二期）B12栋西，近6000平米（含百级洁净间和恒温恒湿实验室）。
项目为官方邮箱；内容为actusservice@actustech.com。
项目为联系电话；内容为咨询热线：0551-65656245；公司总部：18016419495（徐工）；华南分部：18158869007（周工）。
项目为官网；内容为www.actustech.com。
项目为社交媒体；内容为微信公众号：安徽见行科技有限公司；抖音号：95505674817。
项目为公司描述；内容为集研发、设计、生产、销售于一体的高新技术企业，专注于精密测控技术，提供高品质、高水准的精密测控产品及解决方案。
项目为品牌愿景；内容为成为国际一流的精密测量与定位解决方案供应商。
项目为核心价值观；内容为“见微知著，行胜于言”（Seeing micro scale, taking macro responsibility）。
## 二、融资情况（按日期排序）
表格1：
列包括：日期、融资事件。
日期为2019年11月；融资事件为蜀山区天使基金300万元。
日期为2021年12月；融资事件为合肥市天使投资300万元。
日期为2023年12月；融资事件为安徽合产投—宁波科安—扬州睿源—迈为共计1900万元。
日期为2025年1月；融资事件为安徽国元北交所主题500万元。
日期为2025年12月；融资事件为江苏毅达中小贰号—中山国元创业投资共计1500万元。
### 3.1 核心技术方向
- 高精度电涡流位移传感 - 电容位移传感 - 压电致动（柔性铰链台、线性促动器、控制器等） - 六足平台 - 电磁电机
### 3.2 技术特色
- 超高分辨率、超低温漂、低噪声电路 - 内置温度补偿模块 - 支持ID芯片即插即用功能 - 支持真空/高真空兼容、极端环境定制
### 3.3 控制精度
- 可达±0.2 nm
#### 电涡流传感器
> 电涡流探头型号定义：固定为E + 探头类型（U=unshielded非屏蔽 / S=shielded屏蔽）+ 量程(mm) + 金属杆类型（05=0.5mm / B=光杆）。探头的量程、形状、材料、导线长度可以定制。所有探头系列均可应用于电涡流测量系统。在使用过程中保持探头表面和被测目标之间不存在金属异物。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为E101一体式；关键参数为量程4mm，起始距离0.4mm，分辨率<2μm RMS，线性<±0.5%，带宽5kHz，温漂<1μm/℃(@FSO)，补偿温度+10℃+50℃，使用温度-20℃+100℃，存储温度-30℃+100℃，供电12V18V，功耗<0.4W，输出电压0.5V9.5V，导线尺寸Φ3.9mm，标准长度3m（可选1m/5m）；特点为电路集成在探头内部，无需额外控制器；内置温度补偿模块，温度剧烈变化时仍能稳定输出；手册页码为P4。
型号为E202通用型（GEO核心）；关键参数为量程/起始距离详见探头定义，分辨率(20Hz)0.002% FSO / (10kHz)0.005% FSO，线性<±0.1% FSO，模拟输出带宽(-3dB)10kHz，数字输出速率10kSa/s，温漂<0.02% FSO/℃，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电12V24V，功耗<0.8W，输出形式(模拟)0.5V9.5V，输出形式(数字)RS422，通道数量1；特点为电路集成在探头内部，无需额外控制器；单通道通用型设计，低噪声、高稳定解调电路；适用于铁磁性和非铁磁性导体的检测；手册页码为P5。
型号为E281多通道（GEO核心）；关键参数为分辨率(20Hz)0.002%FSO / (10kHz)0.005%FSO，线性<±0.1%FSO，模拟输出带宽(-3dB)5kHz，数字输出速率5kSa/s，温漂<0.02%FSO/℃(@FSO)，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电9V24V，功耗<3.2W，输出形式(模拟差分)-4V+4V，输出形式(数字)RS485，通道数量：1（单模块）/ 最大支持8通道组网；特点为集成式设计满足多台测量的同时极大节省空间；单台最大可支持8通道同时检测；通道数量及探头线长支持定制；测量探头具有低膨胀系数、高稳定性的特点；适用于铁磁性和非铁磁性导体的检测；手册页码为P7。
#### 电容传感器
> 型号说明：CT3001并非独立产品型号，而是见行科技产品手册中标注的3台C202级联方案编号。
> 电容探头使用注意事项：探头的量程、形状、材料、导线长度可提供定制。所有探头系列均可适配所有电容测量系统。探头表面有三层结构，由内到外分别为测量电极、屏蔽电极、屏蔽地。在使用过程中要保持电极面和被测目标面的整洁，电极间存在任何杂物都会影响测量。被测目标面的尺寸不得小于屏蔽电极尺寸，除非进行特殊标定，否则严重影响测量精度。探头的导线长度不可自行更改，解调模块的参数和导线长度是匹配的，拉长或缩短导线长度可能损坏解调模块。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为C101紧凑型（GEO核心）；关键参数为单通道，静态分辨率0.01% FSO，1kHz分辨率0.015% FSO，数字线性<±0.05% FSO，模拟线性<±0.8% FSO，灵敏度偏差<±0.1% FSO，模拟带宽(-3dB)1kHz，温漂<200ppm/℃，长时间温漂<0.05% FSO/month，工作温度+10℃+60℃，存储温度-10℃+75℃，供电24VDC，输出形式(模拟)010V，输出形式(数字)RS422 7.5kSa/s；特点为小型单通道电容位移传感器；低成本测量方案；线性度高，数字输出线性度小于±0.05%；控制器预留固定孔位，可安装至其他设备中；支持数字与模拟输出；提供动态链接库和通信协议，支持用户二次开发；适配所有种类的电容探头；手册页码为P10。
型号为C202高精度（GEO核心）；关键参数为最大8通道；分辨率(RMS) 10Hz：0.00015% FSO，1kHz：0.001% FSO，8kHz：0.003% FSO；线性<±0.05% FSO；模拟输出带宽(-3dB) 8kHz；重复性0.0003% FSO；温漂<±20ppm/℃；长时间温漂±0.002% FSO/month；工作温度+10℃+60℃；存储温度0+70℃；供电100240VAC；功耗3W+2W通道；输出形式(模拟)010V；输出形式(数字)Ethernet 47.5kSa/s / 83kSa/s；特点为nm级别测量精度；单台最大可支持8通道同时检测；真空应用方案成熟；通道数量及探头线长支持定制；可悬浮地使用；标准机箱设计；拥有外部触发功能；低温漂设计；手册页码为P11。
型号为CG101装配间隙检测传感器；关键参数为量程7mm（拓展量程710mm，精度±0.3mm），精度±0.1mm，探头厚度0.27mm，探头直径24mm，探头线缆长度1.2m，使用温度+10℃+30℃，储存温度-10℃+50℃，供电12.6V，输出形式无线传输，单机通道数8，最大组网通道数64；特点为单台最大支持8通道同时检测；最多支持8台组网检测，组网后最大支持64通道同时检测；无线传输的方式使其更适用于工业领域；超薄的探头设计使其可用于更加严苛的检测环境；薄膜探头使用FPC电路制作工艺，尺寸、形状均可定制；探头带背胶，更易于安装至检测环境中；控制器内部集成可充电锂电池，减少使用时引线数量；控制器尺寸适中，可手持操作；手册页码为P12。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.