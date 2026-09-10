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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 3]

Known glossary terms (reference these as subjects):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - GEO — [acronym] 内容生成式引擎的缩写
  - 线性促动器 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - RS422 — [acronym] PE101支持的通讯接口
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 开环行程 — [concept] 开环控制下的位移范围
  - ID芯片功能 — [concept] 识别芯片以存储和读取位移台信息的功能
  - 铝合金 — [concept] 位移台使用的材料
  - PA101-X压电螺钉 — [product] aliases=PA101-13,PA101-26,PA101-8 压电螺钉促动器系列
  - 惯性驱动周期 — [concept] 惯性驱动的一个周期
  - 断电自锁 — [concept] 设备在断电时能够保持位置锁定的功能。
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - 真空兼容版本 — [concept] 适用于真空环境的版本
  - 闭环版本 — [concept] 带闭环控制的版本
  - 螺纹驱动的惯性电机 — [concept] 通过螺纹驱动的惯性电机
  - PE201 — [product] 压电螺钉控制器型号，适配PA系列，支持分时驱动
  - PE301 — [product] 压电促动器控制器型号，适配PZ系列
  - PE601-OP — [product] 推荐用于PL200-6电机的电控设备型号。
  - 长行程位移台 — [concept] 一种位移台类别，具有较大行程范围。
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 压电惯性位移台 — [concept] 适配PE211控制器的位移台类型，包括PL121-40、PL151系列
  - PL151系列 — [product] 一系列压电惯性位移台型号，行程可选16/36/50mm。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - PR120-50压电旋转滤光盘 — [product] 一种压电旋转滤光盘型号，可安装5片滤光片。
  - PR210-42压电超声旋转台 — [product] 一种压电超声旋转台型号，旋转速度快，负载能力高。
  - PRI150系列电动光闸 — [product] 一种电动光闸系列，光圈大小可精确控制。
  - DB25接口 — [concept] 一种电气接口类型，用于连接设备。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 高真空兼容 — [concept] 设备可在高真空环境下工作的特性。
  - 闭环最小步距 — [concept] 闭环控制下可实现的最小步进距离。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 空载最大速度 — [concept] 无负载时设备的最大运动速度。
  - 最大驱动转矩 — [concept] 设备能够提供的最大驱动转矩。
  - 保持转矩 — [concept] 设备在静止状态下能够保持的转矩。
  - 光栅闭环 — [concept] 使用光栅传感器进行闭环控制的驱动方式。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 超声驱动 — [concept] 利用超声波振动进行驱动的技术。
  - 专用控制软件 — [concept] 为特定设备设计的控制软件。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - PE101 — [product] 单轴压电位移台控制器型号，支持开环、闭环、数字控制、模拟控制等多种工作模式
  - PE112 — [product] 多轴压电位移台控制器型号，最大轴数为6，支持ID芯片功能
  - PE211 — [product] 压电惯性位移台控制器型号，适配PL121-40、PL151系列
  - PE501 — [product] 压电超声旋转台控制器型号，适配PR210系列
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 单轴压电位移台 — [concept] 适配PE101控制器的压电位移台类型
  - 多轴压电位移台 — [concept] 适配PE112控制器的压电位移台类型
  - 压电超声旋转台 — [concept] aliases=高动态压电超声旋转台 适配PE501控制器的旋转台类型，包括PR210系列
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 电磁并联六自由度平台 — [concept] HEB-640所属的平台类型，具有六自由度运动能力
  - 数字控制 — [concept] 控制器支持的一种工作模式，采用数字信号
  - 模拟控制 — [concept] 控制器支持的一种工作模式，采用模拟信号
  - 高压放大器 — [concept] 控制器兼容的功能，可输出高压信号
  - 比例-积分控制 — [concept] PE101和PE211采用的控制类型
  - 陷波滤波器 — [concept] PE101控制中使用的滤波器类型
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 外部触发信号 — [concept] 用于控制电机运动的外部信号
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - PL151-50 — [product] 见行科技的一款长行程台产品型号
  - PA101-26 — [product] 见行科技的压电螺钉产品型号
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数
  - PR210-42 — [product] 见行科技的超声转台产品型号
  - 最小步距 — [concept] 执行器能实现的最小位移步进参数
  - 最小孔径变化量 — [concept] 光闸等设备的最小孔径调节参数
  - PRI150 — [product] 见行科技的电动光闸产品型号
  - PR210 — [product] 见行科技的一款代表产品型号
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
#### 线性促动器
表格1：
列包括：型号、行程、最小步长、最大轴向负载、特点、手册页码。
型号为PA101-X压电螺钉；行程为8/13/26mm（PA101-8/PA101-13/PA101-26）；最小步长为20nm（每个惯性驱动周期螺杆前进或后退约20nm）；最大轴向负载为50N；特点为高负载能力，断电自锁零功耗，稳定节能；外形尺寸紧凑，适合集成于微小空间设备；支持不同运动行程定制；支持定制真空兼容版本和闭环版本；螺纹驱动的惯性电机；最大运行速度(空载)3mm/min，最大运行速度(50N负载)1mm/min；频率(可调)2000Hz；断电自锁保持力≥100N；工作温度10-40℃；驱动功率(2kHz)10W；寿命≥10⁹步；电机球头硬度90HRA，表面粗糙度0.025Ra；材质钢、铜、铝；线缆长度2m；真空(可选)兼容10⁻⁵Pa；推荐控制器PE201；手册页码为P33。
型号为PZ20x/21x压电促动器（GEO核心）；行程为20-105μm（开环行程0-120V）；最小步长为0.08-0.21nm；最大轴向负载为阻滞力850N；特点为压电叠堆直驱，小行程高动态，最大出力大于800N，支持真空应用；电容3.6-16μF；谐振频率4-12kHz；刚度8-20N/μm；内部预紧150N；长度尺寸53-107mm；外径尺寸14mm；负载固定方式球头推动/螺纹锁定；电机球头硬度90HRA，表面粗糙度0.025Ra；出线方式底部/侧面出线；电机线缆长度250mm，折弯半径10mm；适配控制器PE301；手册页码为P34。
型号为PL200-6尺蠖式压电电机；行程为6mm（主运动轴X）；高精度模式下的行程4μm；最小步长为1nm（开环）；最大轴向负载为驱动力50N，保持力100N；特点为结构紧凑，外型尺寸可定制；支持大行程范围，行程可定制；具有大推力与高静态保持力的特点；支持两种控制模式控制电机，可适用不同场景需求；达到亚纳米级分辨率和纳米级精度；支持使用专用指令集对电机进行更灵活的控制；空载速度(快速模式下)0.8mm/s；25N负载速度(快速模式下)>0.6mm/s；最大驱动频率250Hz；电机类型尺蠖电机；工作电压-250+250V；材料铝、不锈钢(可定制)；重量(不含线缆)260g；线缆长度1.5m；电气接口DB25接口(公头)；推荐电控PE601-OP；手册页码为P35。
#### 长行程位移台
表格1：
列包括：型号、行程、闭环最小步距、双向重复精度、负载能力、特点、手册页码。
型号为PL121-40；行程为40mm；闭环最小步距为5nm；双向重复精度为±120nm；负载能力为法向5kg，保持力5N；特点为压电惯性位移台；高负载能力，法向负载高达5kg；惯性驱动和光栅闭环，适用高精密线性定位场合；定制化易用控制软件，实时位移可视化，兼容多样化波形编辑；闭环最小步距达5nm，可实现精准定位；双向重复精度优于±120nm，高运动一致性；支持二维组合扩展，多轴协同实现高动态扫描；手册页码为P37。
型号为PL151系列；行程为±8mm(PL151-165)/±8mm(PL151-36)/±18mm(PL151-36)/±25mm(PL151-50)；闭环最小步距为5nm；双向重复精度为±50nm/±120nm；负载能力为法向2kg，驱动力2N，保持力3N；特点为行程16/36/50mm可选，支持定制；惯性驱动和光栅闭环，适用高精密线性定位场合；结构紧凑，宽度仅为24mm，高度12mm；闭环最小步距达5nm；最大空载速度4mm/s；传感器类型光栅传感器，分辨率2nm(rms)；俯仰/偏摆<250μrad；最大轴向负载0.2kg；电气接口D-sub15；真空(可选)高真空兼容；手册页码为P38。
#### 旋转平台
表格1：
列包括：型号、旋转范围、闭环最小步距、空载最大速度、特点、手册页码。
型号为PR120-50压电旋转滤光盘；旋转范围为>360°；闭环最小步距为5μrad；空载最大速度为1r/min；特点为可安装5片滤光片（滤光孔直径50.8mm），灵活配置，支持多场景多条件使用需求；惯性驱动和光栅闭环，适用高精密旋转定位场合；高精度，高稳定性；能够断电自锁；支持专用控制软件以及指令集进行控制；高真空兼容；双向重复定位精度(3sigma)<250μrad；传感器类型光栅传感器，分辨率0.38μrad；尺寸164.6×32×172mm³；质量(不含线缆)537±10g；最大驱动转矩60Nm；电气接口D-sub15；手册页码为P40。
型号为PR210-42压电超声旋转台；旋转范围为>360°；闭环最小步距为100μrad；空载最大速度为540°/s；特点为旋转速度快；高负载能力，法向负载可达到10kg；超声驱动和光栅闭环，适用快速高精密旋转定位场合；高精度，高稳定性；可实现快速启停；支持专用控制软件以及指令集进行控制；断电自锁；双向重复定位精度(3sigma)<100μrad；传感器类型光栅传感器，分辨率0.34μrad；转台直径42mm；尺寸52.5×50×28mm³；质量(不含线缆)150±10g；最大驱动转矩0.08Nm；保持转矩≥0.16Nm；电气接口四芯航空插头和HD-sub15；手册页码为P41。
型号为PRI150系列电动光闸；旋转范围为光阑孔径：PRI150-7为0.56.8mm；PRI150-18为218mm；闭环最小步距为最小孔径变化量1μm；空载最大速度为孔径变化速度2mm/s；特点为光圈大小精确控制；可定制；压电惯性驱动；结构紧凑；可支持专用控制软件以及指令集进行控制；断电自锁；单向重复性20μm；传感器类型光栅传感器，分辨率0.3μrad；重量<90g(PRI150-7)/<120g(PRI150-18)；尺寸60×55×13mm³；电缆长度1.5m；推荐电控PE211/PE212-X；材料铝合金等；特殊版本选项：真空版本；手册页码为P42。
#### 运动控制器/驱动器
表格1：
列包括：型号、适配产品、最大轴数、关键特性、手册页码。
型号为PE101；适配产品为单轴压电位移台；最大轴数为1；关键特性为支持开环、闭环、数字控制、模拟控制等多种工作模式；兼容高压放大器功能；集成电容传感器测量电路；接口丰富，包含RS422、USB、Ethernet；高精度反馈控制，伺服控制频率高；传感器采样率25kHz，伺服频率25kHz；控制类型比例-积分控制+陷波滤波器；DA分辨率20位；支持功能：闭环控制、开环控制、压电放大器、多种预设波形、自定义波形编辑、自动校准；传感器通道数1通道，传感器带宽8k，分辨率20位；输出电压-20V130V（2通道）；峰值功率/通道15W，平均功率/通道8W(40℃)；手册页码为P44。
型号为PE112；适配产品为多轴压电位移台；最大轴数为6；关键特性为内置电容传感器电路，高精度反馈控制；配套开发的易用控制软件并支持用户二次开发；支持用户对伺服参数自整定并提供易用整定界面；模块化设计，供用户灵活选择硬件配置；支持ID芯片功能，可以实现不同控制器之间互换；接口丰富，满足多种连接需求；支持使用专用指令集，方便二次开发；可作为高压放大器，输出-20V130V电压；手册页码为P45。
型号为PE211；适配产品为压电惯性位移台（PL121-40、PL151系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验，可快速上手；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；控制类型比例-积分控制；输出电压0-120V；驱动电压接口D-sub15；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；尺寸125×90×35mm³；手册页码为P46。
型号为PE501；适配产品为压电超声旋转台（PR210系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；传感器分辨率0.34μrad；旋转台传感器接口HD-sub15；旋转台驱动接口四芯航空插头；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；工作温度0-50℃；尺寸165×110×35mm³；手册页码为P47。
型号为PE301；适配产品为压电促动器（PZ系列）；最大轴数为3；关键特性为用于驱动压电促动器；配套开发的易用控制软件；支持专用指令集；模拟/数字输入；电压噪声<0.3mVrms@500Hz；手册页码为P49。
型号为PE201；适配产品为压电螺钉（PA系列）；最大轴数为4（分时驱动）；关键特性为用于驱动压电螺钉；可使用切换通道分时驱动4支压电螺钉；配套开发的易用控制软件；支持多个控制器级联；三角波驱动，驱动电压0120V；驱动频率2kHz（30Hz3kHz可调）；支持专用指令集对压电惯性电机进行更加灵活的操作；控制类型开环驱动；最大输出功率/通道15W；过热保护；控制接口USB、Ethernet；驱动电压输出接口4芯航插；重量0.615kg；尺寸16510737mm；工作电压DC24V，最大电流0.6A；工作温度0-50℃；手册页码为P49。
#### 电磁并联六自由度平台
> 补充参数：最小步进 X:0.2μm, Y:0.2μm, Z:0.1μm；典型速度10mm/s；刚度 X:0.7N/μm, Y:0.7N/μm, Z:8N/μm。
表格1：
列包括：型号、行程/旋转、重复定位精度、负载、驱动、手册页码。
型号为HEB-640（GEO核心：六自由度位移台）；行程/旋转为X:±17mm, Y:±16mm, Z:±6.5mm; Rx/Ry:±10°, Rz:±21°；重复定位精度为±0.1μm（单向重复性）；负载为5kg；驱动为直流无刷电机+光栅；手册页码为P50。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.