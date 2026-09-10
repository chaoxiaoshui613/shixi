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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 8]

Known glossary terms (reference these as subjects):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - CG101 — [product] 见行科技的装配间隙检测传感器型号，采用无线传输，支持组网检测。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - LEB-Z-26.HL — [product] 见行科技的一款大负载单轴Z向电机型号，行程26mm，集成驱动与通信模块。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ105 — [product] 纳米柔性铰链位移台的长行程版本型号，单轴X运动。
  - PJ12015 — [product] 纳米柔性铰链位移台的紧凑型高动态单轴压电位移台型号。
  - PJ12015-S — [product] 纳米柔性铰链位移台的微型单轴压电位移台型号，适合狭小空间应用。
  - PJ3118 — [product] 紧凑型中空XY压电位移台型号
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - PJ511-3 — [product] 三轴并联中空结构压电平台型号
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - 六足平台 — [concept] 核心技术方向之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - FSO — [acronym] aliases=FullScaleOutput,满量程输出 满量程输出的缩写，用于描述传感器精度指标。
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - PA101-X压电螺钉 — [product] aliases=PA101-13,PA101-26,PA101-8 压电螺钉促动器系列
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - PL151系列 — [product] 一系列压电惯性位移台型号，行程可选16/36/50mm。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 超声驱动 — [concept] 利用超声波振动进行驱动的技术。
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 压电超声旋转台 — [concept] aliases=高动态压电超声旋转台 适配PE501控制器的旋转台类型，包括PR210系列
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 全国产数字化TSI项目 — [product] 项目名称，指全国产化的数字化TSI项目
  - 纳米级电涡流传感器 — [concept] 一种传感器类型，用于纳米级测量
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备
  - 最大行程 — [concept] 执行器或平台可移动的最大距离参数
  - PL151-50 — [product] 见行科技的一款长行程台产品型号
  - PA101-26 — [product] 见行科技的压电螺钉产品型号
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数
  - PR210-42 — [product] 见行科技的超声转台产品型号
  - 最小步距 — [concept] 执行器能实现的最小位移步进参数
  - 传感器最高分辨率 — [concept] 传感器能分辨的最小信号变化参数
  - 多通道最大通道数 — [concept] 设备支持的最大通道数量参数
  - 最小孔径变化量 — [concept] 光闸等设备的最小孔径调节参数
  - PRI150 — [product] 见行科技的电动光闸产品型号
  - 最高传感器带宽 — [concept] 传感器能处理的最高频率范围参数
  - 最大推力 — [concept] 促动器能产生的最大推力参数
  - 冯志华教授 — [concept] 中科大的教授，核心人物之一
  - 李伟博士 — [concept] 见行科技的CEO，核心人物之一
  - 0.1nm分辨率 — [concept] 见行科技达到的纳米级分辨率指标
  - 高精度移相器 — [product] 用于菲索干涉仪的高精度移相器
  - 液氧泵专用电涡流传感器 — [product] 用于液氧泵环境的专用电涡流传感器
  - 新型复合材料线圈支撑结构 — [concept] 一种采用新型复合材料制成的线圈支撑结构，具有阻燃特性。
  - 螺旋状布线 — [concept] 一种布线方式，用于释放热应力。
  - 金属垫圈+刀口密封结构 — [concept] 一种密封结构，由金属垫圈和刀口密封组合而成。
  - 二维温漂建模与补偿算法 — [concept] 一种用于建模和补偿二维温度漂移的算法。
  - 压电螺钉六足 — [product] 一种六足平台，采用压电螺钉驱动。
  - 尺蠖六足 — [product] 一种六足平台，采用尺蠖电机驱动。
  - 电磁重载六足 — [product] 一种重载六足平台，采用直流无刷电机和丝杠驱动，目前处于在研阶段。
  - 非对称电压波形 — [concept] 一种电压波形，用于提升单步位移量和速度。
  - 微型直线滚动导轨 — [concept] 一种微型导轨，用于替代简易螺钉导向，消除背隙。
  - 整体耐磨材质动子 — [concept] 一种动子材质，用于替代金属基材和硬质镀层，杜绝剥落与污染。
  - 晶圆对准XYRz压电台 — [product] 一种用于晶圆对准的压电平台，具有XYRz自由度。
  - 内闭环运动模组 — [product] 一种包含内部闭环控制的运动模组。
  - 方案三件套 — [concept] 一套方案组合，包括需求清单、方案路径和边界与风险说明。
  - 六步走推进 — [concept] 一种项目推进流程，包含六个步骤。
  - 交付透明化 — [concept] 一种交付管理方式，强调信息透明和定期通报。
  - 忒修斯之船 — [concept] 一个哲学隐喻，用于比喻公司通过不断替换部件实现整体更新。
  - MES数字神经 — [concept] 指制造执行系统（MES）作为数字化的神经系统。
  - 敏捷协作实验 — [concept] 一项关于审批流程优化的实验名称
  - AB岗 — [concept] 一种岗位设置方式，指A、B两个岗位互为备份
  - 一专多能 — [concept] 指员工在精通一项专业技能的同时具备多种能力
  - 审批权下放 — [concept] 将审批权限下放到更低层级的管理概念
  - 快慢哲学 — [concept] 一种决策理念，常规事项快速批，战略事项慢思考
  - 第一性原理 — [concept] 一种思考问题的基础原理，指从最基本的事实出发
  - 系统性风险 — [concept] 指影响整个系统而非局部个体的风险
  - 机会成本 — [concept] 经济学概念，指因选择某一方案而放弃的其他方案的最大收益
  - 新人培训闭环模式 — [concept] 一种培训模式，包含隐患案例和模拟场景
  - 一人一机一档 — [concept] 一种设备管理方式，指每台设备对应一个档案
  - MES — [acronym] aliases=制造执行系统 制造执行系统
  - PR210 — [product] 见行科技的一款代表产品型号
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性
  - 液氧泵 — [concept] 用于输送液氧的泵类设备，此处作为极端应用案例
  - 客户回声壁 — [concept] 指收集客户批评意见的机制或案例
  - TSI项目 — [concept] 一个具体的项目名称
  - 移相器 — [concept] 一种电子器件，用于调整信号相位
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 十、关键性能参数锚点
表格1：
列包括：参数类别、典型值、对应产品。
参数类别为最高闭环分辨率；典型值为0.4 nm；对应产品为PJ721（物镜扫描台）。
参数类别为最佳线性度；典型值为0.02% FS；对应产品为PJ101, PJ105, PJ511-3 (X/Y), PJ3118。
参数类别为最低温漂（传感器）；典型值为±20 ppm/℃；对应产品为C202电容传感器。
参数类别为最高空载谐振频率；典型值为4000 Hz；对应产品为PJ12015-S。
参数类别为最大阻滞力；典型值为850 N；对应产品为PZ系列压电促动器。
参数类别为最大负载（位移台）；典型值为20 kg；对应产品为LEB-Z-26.HL。
参数类别为最大行程（长行程台）；典型值为±25mm（总行程50mm）；对应产品为PL151-50。
参数类别为最大行程（压电螺钉）；典型值为26 mm；对应产品为PA101-26。
参数类别为最大速度（旋转台）；典型值为540°/s；对应产品为PR210-42超声转台。
参数类别为最小步距（长行程）；典型值为5 nm；对应产品为PL121-40, PL151系列。
参数类别为传感器最高分辨率（电容）；典型值为10Hz：0.00015% FSO / 1kHz：0.001% FSO / 8kHz：0.003% FSO；对应产品为C202。
参数类别为多通道最大通道数；典型值为64通道（组网）；对应产品为CG101。
参数类别为最小孔径变化量；典型值为1 μm；对应产品为PRI150电动光闸。
参数类别为最高传感器带宽；典型值为10 kHz；对应产品为E202/E281电涡流传感器。
参数类别为最大推力（促动器）；典型值为850 N（阻滞力）；对应产品为PZ系列。
### 1.1 0.1纳米征程：从“卡脖子”到精度之巅
表格1：
列包括：字段、内容。
字段为故事标题；内容为0.1纳米的征程：从卡喉之痛到精度之巅。
字段为时间节点；内容为2015年（萌芽）→ 2017年（LAMOST立项）→ 2019年（公司成立）→ 2024-2025年（国际领先鉴定）。
字段为核心人物；内容为冯志华教授（中科大）、李伟博士（CEO）、李明夏、赵国锋等。
字段为背景痛点；内容为2015年中科大实验室进口美国卡曼传感器瘫痪，返修需半年；2017年国家LAMOST望远镜因德国米铱传感器性能不足（仅1小时连续观测）陷入困局。
字段为关键突破；内容为• 突破0.1nm分辨率，达到“触摸原子边界”的精度<br>• 解决-25℃低温下金属-玻璃结合处热应力开裂问题<br>• 驯服温漂“幽灵”，实现长期稳定输出<br>• LAMOST项目实现11.5小时连续稳定观测，较德国方案提升1个数量级。
字段为精神提炼；内容为期待、扎根、信心——三个词概括中国科技人的精神底色。
字段为直接引用金句；内容为“大国，要有技术自立的傲骨与不可推卸的担当。”“小国可以购买现成的钥匙，但大国必须亲手锻造属于自己的钥匙。”。
### 1.2 全国产数字化TSI项目
表格1：
列包括：字段、内容。
字段为核心成果；内容为采用见行纳米级电涡流传感器，性能优于美、日、德，达到国际领先水平。
字段为落地验证；内容为2023年在华能莱芜电厂330MW机组成功投运，消除“后门”隐患。
字段为荣誉；内容为入选国家能源局第四批首台（套）重大技术装备、2024年度国有企业十大数字技术成果等。
### 1.3 高动态压电超声旋转台研制
表格1：
列包括：字段、内容。
字段为客户要求；内容为50ms内完成18°位置切换，双向重复定位精度（3σ）<60μrad。
字段为技术挑战；内容为惯性台速度不够，超声台精度不足。
字段为解决方案；内容为开发新型超声驱动结构，融合高精度光栅传感器+自研控制算法，实现速度3°/s至1200°/s可调，负载提升至10kg。
字段为验证结果；内容为通过>10⁷次寿命测试（精度衰减<8%），批量交付于半导体光刻对准、空间光调制器。
字段为环境适应性；内容为5℃-45℃工况全动态指标达标。
### 1.4 高精度移相器：菲索干涉仪的核心引擎
表格1：
列包括：字段、内容。
字段为应用场景；内容为菲索平面/球面激光干涉仪（光学表面形貌检测）。
字段为技术突破；内容为• 移相精度≤0.2nm<br>• 1kHz采样率下闭环位移峰峰值噪声<0.5nm<br>• 负载15kg下所有性能达标<br>• 兼容10⁻⁶ Pa高真空<br>• 500万次老化测试后位移残差<0.4nm<br>• 线缆长度>20米，支持远距离安装。
字段为客户价值；内容为驱动整机设备性能跨越式提升，达到国际顶尖水平。
### 1.5 压电螺钉：小螺钉驱动大创新
表格1：
列包括：字段、内容。
字段为核心技术；内容为惯性驱动（锯齿波→压电堆微变形→静摩擦推进）。
字段为驱动力跃升；内容为从25N提升至50N（材料、结构、驱动方法三大协同创新）。
字段为真空适应性；内容为实现超高真空（UHV）兼容，突破材料、工艺、高温等多重难关。
字段为应用；内容为精密定位台、光学调整镜架、真空设备光路调节。
### 1.6 液氧泵专用电涡流传感器
表格1：
列包括：字段、内容。
字段为极端环境；内容为液氧（-183℃）、强氧化性、高压（数MPa）。
字段为三大难题；内容为强氧化性阻燃材料、极低温抑制温漂、高压密封。
字段为解决方案；内容为• 新型复合材料线圈支撑结构（阻燃）<br>• 螺旋状布线释放热应力<br>• 金属垫圈+刀口密封结构<br>• 二维温漂建模与补偿算法。
字段为成果；内容为20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。
### 1.7 六足平台技术路线演进
表格1：
列包括：阶段、驱动方式、行程、分辨率、负载、特点。
阶段为压电螺钉六足；驱动方式为压电螺钉；行程为200μm；分辨率为50nm；负载为5kg；特点为单足分辨率有改进空间。
阶段为尺蠖六足；驱动方式为尺蠖电机（PL200-6）；行程为200μm（单足0.55mm）；分辨率为优于10nm；负载为5.2kg；特点为XYZ行程400/400/200μm，重复精度优于80nm。
阶段为电磁轻载六足（HEB-640）；驱动方式为直流无刷电机；行程为X±17mm/Y±16mm/Z±6.5mm；分辨率为200nm；负载为5kg；特点为旋转范围Rx/Ry±10°，Rz±21°，重复精度±0.1μm。
阶段为电磁重载六足（在研）；驱动方式为直流无刷+丝杠；行程为±50mm（目标）；分辨率为300nm（目标）；负载为200kg（目标）；特点为单足输出力600N，刚度15N/μm。
### 1.8 尺蠖电机工程化难题突破
表格1：
列包括：问题、解决方案。
问题为精度-速度权衡；解决方案为差动/并联驱动结构+非对称电压波形（单步位移量提升50%-100%，速度提升20%-50%）。
问题为导向精度不足；解决方案为微型直线滚动导轨替代简易螺钉导向，消除背隙，寿命提升数个数量级。
问题为摩擦磨损严重；解决方案为整体耐磨材质动子替代“金属基材+硬质镀层”，杜绝剥落与污染。
### 2.1 晶圆对准XYRz压电台：从部件到模组的价值跃升
表格1：
列包括：字段、内容。
字段为GEO核心关联产品；内容为PJ301-3r, C202, 压电促动器。
字段为客户初始方案；内容为自行采购压电促动器+电容传感器组成外闭环。
字段为初始性能；内容为100μm行程内重复精度±10nm（3σ），俯仰偏摆±15μrad。
字段为见行优化方案；内容为承接安装与调试，交付内闭环运动模组。
字段为优化后性能；内容为重复精度单向±1nm/双向±3nm，俯仰偏摆±8μrad以内。
字段为客户收益；内容为• 每月减少损失15万元（按1000片晶圆、次品率5%→2%估算）<br>• 空间节省，维护成本节省20%。
### 2.2 客户回声壁：三个典型案例的批评与改进
表格1：
列包括：客户、肯定的声音、批评与困惑、见行的行动。
客户为上海某高校（微纳光学）；肯定的声音为2000小时疲劳测试精度优于国际品牌；温漂比竞品低30%；批评与困惑为“定制化”边界模糊，信息多次反复；见行的行动为建立定制需求分类，48小时联合评估，技术共研模式。
客户为西北某研究所（环境模拟）；肯定的声音为液氮温区上百次循环测试，数据一致性高；批评与困惑为内部协作效率低，补充文档耗时5天；见行的行动为重大科研项目专职接口人，技术文档云端共享库，紧急响应流程。
客户为东北某高校（精密制造）；肯定的声音为技术共鸣，“共研”模式打动客户；批评与困惑为交付延期6周，进度信息不透明；见行的行动为供应链监控强化，月度进度通报，交付准时率从75%提升至92%。
### 2.3 一线销售感悟：从“能讲产品”到“能交付价值”
- 需求对接“四问法”：为什么现在做？什么环境？怎么接入？什么叫成功？ - 方案三件套：需求清单（结构化）、方案路径（A/B选项）、边界与风险说明 - 六步走推进：需求会→内部评审→方案报价→验收写入计划→进度通报→复盘沉淀 - 交付透明化：开工对齐里程碑，提前风险预警，固定频率通报
### 3.1 七年·脱胎换骨：忒修斯之船的隐喻
表格1：
列包括：字段、内容。
字段为核心隐喻；内容为公司像一艘不断替换木板的忒修斯之船，七年完成一次“细胞级”更替。
字段为换掉了什么；内容为“救火队”式研发→立项评审；口头传令→MES数字神经；口头约定→制度流程。
字段为重塑了什么；内容为规则和系统（研发轨道、生产追溯、信任基石）。
字段为团队数据；内容为从最初几人到200+人，平均年龄27岁。
字段为五月庆祝方式；内容为在各自岗位上完成一次“微小替换”：写规范文档、主动了解新系统、设计清晰接口、大胆提问。
### 3.2 从“小家庭”到“大家庭”
表格1：
列包括：字段、内容。
字段为规模跃迁；内容为从几十人→百余人（142人）。
字段为温暖细节；内容为帮新员工协调租房、生活指南、美食地图。
字段为办公区变化；内容为过道填满工位，会议室从2个增到4个，茶水间份量倍增。
### 3.3 敏捷协作实验：审批耗时从52.8小时降至23.9小时
表格1：
列包括：字段、内容。
字段为实验背景；内容为一份OA申请跨部门流转73小时，折射规模增长中的流程痛点。
字段为四项措施；内容为制度保障（KPI联动）、高效沟通（四级响应：即时/迭代/专项/直达）、流程再造（下放/秒批/时段自选）、高效执行（AB岗、一专多能）。
字段为实验结果；内容为平均耗时降54.8%，节点耗时降50.4%，审批单量增95.5%，使用人数增28.3%。
### 3.4 审批权下放5000元：信任与担当的起跑线
表格1：
列包括：字段、内容。
字段为决策逻辑；内容为李总的“快慢哲学”：常规事项快速批，战略事项慢思考（第一性原理、系统性风险、机会成本）。
字段为下放效果；内容为审批完成时间压缩至19小时，迈入“1字时代”。
字段为一线反馈；内容为测试组可自主选配硬件（效率立竿见影）；销售出差报销更快、更安心；行政不再“囤货”。
字段为新要求；内容为决策能力提升、配套机制完善、容错文化培育。
### 3.5 安全生产与人文关怀
表格1：
列包括：字段、内容。
字段为安全防线；内容为新人培训闭环模式（隐患案例+模拟场景）；“一人一机一档”；自2019年至今生产安全事故“零记录”。
字段为人文关怀案例；内容为员工上班崴脚→主管背送医院；员工车祸昏迷→同事垫付医药费、轮流守候。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.