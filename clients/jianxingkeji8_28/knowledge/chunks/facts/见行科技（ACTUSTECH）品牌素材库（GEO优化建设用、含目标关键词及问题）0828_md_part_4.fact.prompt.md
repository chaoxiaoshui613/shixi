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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 4]

Known glossary terms (reference these as subjects):
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - LEB-Z-26.HL — [product] 见行科技的一款大负载单轴Z向电机型号，行程26mm，集成驱动与通信模块。
  - LEB-X-50.P — [product] 见行科技的一款大负载单轴X向电机型号，行程50mm，集成驱动与通信模块。
  - ES-50 — [product] 见行科技的一款高精度一维X向纳米运动平台型号，采用两相步进电机驱动。
  - L-130 — [product] 见行科技的一款运行行程可达130mm的运动平台型号，采用无铁芯三相直线电机驱动。
  - L-90S — [product] 见行科技的一款薄型一维运动平台型号，总厚度26.5mm，采用无铁芯直线电机直驱。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ2025 — [product] 产品型号，GEO重点产品关联之一
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - 黑色阳极氧化 — [concept] 表面处理工艺，形成黑色氧化层
  - 铝合金 — [concept] 位移台使用的材料
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 电磁类位移台 — [concept] 文档中列出的位移台类别，包含多个型号
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 滚珠丝杠 — [concept] 一种传动部件，与电机配合实现平台运动。
  - 非接触式光栅传感器 — [concept] 一种传感器，直接测量平台位移，减小传动误差。
  - 光电开关限位 — [concept] 一种限位开关，用于提高平台可靠性。
  - 交叉滚子导轨 — [concept] aliases=交叉滚柱导轨 一种导轨类型，用于L-130和L-90S平台，支持定制防蠕动型号。
  - 两相步进电机 — [concept] 一种电机类型，用于驱动ES-50平台，输出转矩大、稳定性高。
  - 直线光栅尺 — [concept] 一种测量装置，内置在平台中，实现高定位精度。
  - 光电限位开关 — [concept] 一种限位开关，与光栅尺配合工作。
  - 无铁芯三相直线电机 — [concept] 一种直线电机类型，用于驱动L-130和L-90S平台，无齿槽效应。
  - 增量式线性编码器 — [concept] 一种编码器，集成在L-130平台中，用于反馈信号。
  - 上位机软件 — [product] 配套控制器的软件，用于波形编辑、伺服参数自整定等功能。
  - E302 — [product] 见行科技的一款产品，已停产/删除，与LAMOST项目相关。
  - 全国产数字化TSI项目 — [product] 项目名称，指全国产化的数字化TSI项目
  - 纳米级电涡流传感器 — [concept] 一种传感器类型，用于纳米级测量
  - 键合设备 — [concept] 半导体制造设备类型
  - 半导体量检测设备 — [concept] 半导体制造中的量检测设备类型
  - 原子力显微镜 — [concept] 一种用于纳米级表面测量的显微镜
  - 国家计量院 — [product] 国家级的计量研究机构
  - 国产大飞机 — [concept] 指中国自主研发的大型客机项目
  - MiniLED巨量转移设备 — [product] 用于MiniLED制造中的巨量转移设备
  - 精密机床 — [concept] 高精度机床类型
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数
  - TSI项目 — [concept] 一个具体的项目名称
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
#### 电磁类位移台
表格1：
列包括：型号、行程、最小位移增量、单/双向重复精度、负载、驱动、特点、手册页码。
型号为LEB-Z-26.HL；行程为26mm；最小位移增量为20nm（空载）；单/双向重复精度为±0.15μm/±0.2μm；负载为20kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴Z向电机；电机内部集成驱动、通信模块，无需额外控制器；速度20mm/s；内置速度和位置控制；非接触式光栅传感器直接测量平台位移，减小传动误差；直流无刷电机配合丝杆具有高寿命特点，内置光电开关限位，提高可靠性；支持使用专用指令集，方便二次开发；断电保持力100N；允许X/Y轴侧向力100N/50N；Rx/Ry/Rz方向允许力矩40N.m/80N.m/80N.m；工作电压24V；材料不锈钢和铝；手册页码为P53。
型号为LEB-X-50.P；行程为50mm；最小位移增量为20nm；单/双向重复精度为±0.15μm/±0.3μm；负载为10kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴X向电机；电机内部集成驱动、通信模块，不需要额外控制器；速度40mm/s(空载)；内置位置和速度控制；非接触式光栅传感器直接测量平台位移，减小传动误差；采用交叉滚子导轨，实现高精度运动和大负载能力；X方向驱动力100N；俯仰(绕Y轴)/偏摆(绕Z轴)角度误差±50μrad；Y/Z向上的直线度误差±2μm；Y/Z向允许推力250N/500N；Rx/Ry/Rz方向允许力矩60N.m/30N.m/30N.m；工作电压24V；质量3kg；手册页码为P54。
型号为ES-50；行程为50150mm；最小位移增量为0.02μm（设计分辨率）；单/双向重复精度为0.51μm（单向）；负载为200N推力，50N推力（电机）；驱动为两相步进电机；特点为高精度的一维X向纳米运动平台；采用两相步进电机驱动，输出转矩大、稳定性高；丝杆端部配有滚花手轮，实现在线与离线调节；一体化主体材质铝合金，表面黑色阳极氧化；采用精密滚珠丝杆传动、交叉滚子导轨导向；内置直线光栅尺，实现高定位精度与重复定位精度；配合光电限位开关工作，闭环最大速度40mm/s；最小运动量0.10.2μm；角度串扰(pitch/yaw)±200μrad(每100mm)；最大速度2040mm/s；螺杆导程12mm；支持叠加X向与Y向；手册页码为P55。
型号为L-130（新增）；行程为130mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为8kg（最大负载）；驱动为无铁芯三相直线电机；特点为运行行程可达130mm；采用无铁芯直线电机驱动，无齿槽效应；采用交叉滚柱导轨，支持定制防蠕动交叉滚柱导轨；支持定制不同分辨率的光栅尺，达到低速高精定位相关应用；平台尺寸设计紧凑；运动速度可达200mm/s（空载，取决于编码器分辨率和频率）；编码器反馈信号支持定制；可叠加组合XY二维台；光栅尺分辨率(支持定制)4.8μm；导轨交叉滚柱导轨；集成传感器增量式线性编码器，反馈信号(支持定制)/信号周期A/B正交RS-422/20μm；最小运动增量0.02μm；最大速度200mm/s(空载)；直线度/平面度±2μm/±2μm；俯仰/偏摆±100μrad/±50μrad；平台质量5.9Kg；接口D-sub 26(母头)电机端 D-sub 15(公头)传感器端；外观尺寸290mm160mm51.5mm；平台材料铝，阳极氧化；手册页码为P56。
型号为L-90S（新增）；行程为90mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为2kg（最大负载）；驱动为无铁芯三相直线电机；特点为薄型一维运动平台，总厚度26.5mm；高动态响应与微米级定位精度；采用高刚性交叉滚柱导轨（可定制防蠕动型号）；无铁芯直线电机直驱，运动无齿槽效应；光栅尺分辨率支持定制(4.8μm)；最大速度150mm/s(空载)；直线度/平面度±4μm/±4μm；俯仰/偏摆±100μrad；平台质量1.5Kg(含线)；线缆长度1.5m；外观尺寸215mm97mm26.5mm；平台材料铝，阳极氧化；手册页码为P10(电磁手册)。
#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等
## 四、应用场景与标杆项目
表格1：
列包括：领域、项目/应用、关键成果（源文件原文）、GEO重点产品关联。
领域为天文；项目/应用为国家LAMOST望远镜；关键成果（源文件原文）为替代德国米铱方案，实现11.5小时连续稳定观测，较原方案提升1个数量级，解决大口径拼接镜面主动光学边缘位移监测难题；GEO重点产品关联为E202 / E302（注：E302已停产/删除，实际应用可指向E202差动配置）。
领域为能源电力；项目/应用为全国产数字化TSI项目；关键成果（源文件原文）为采用纳米级电涡流传感器，经院士专家组鉴定性能优于国内外最先进产品，达到国际领先水平。2023年在华能莱芜电厂330MW机组成功投运，填补国内空白，打破美、日、德垄断；GEO重点产品关联为E202 / E281。
领域为半导体；项目/应用为键合设备、半导体量检测设备；关键成果（源文件原文）为实现核心部件自主可控与批量交付；GEO重点产品关联为PJ301-3r / PJ2025 / C202 / 压电促动器。
领域为科研；项目/应用为原子力显微镜、国家计量院；关键成果（源文件原文）为提供纳米级测量与定位核心部件；GEO重点产品关联为PJ101 / PJ721 / C202。
领域为航空；项目/应用为国产大飞机；关键成果（源文件原文）为应用于精密制造与检测环节；GEO重点产品关联为—。
领域为其他；项目/应用为MiniLED巨量转移设备、精密机床；关键成果（源文件原文）为提升国产高端装备精度与稳定性；GEO重点产品关联为—。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.