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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 5]

Known glossary terms (reference these as subjects):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 一种直线压电马达 — [product] 专利名称，涉及直线运动的压电马达
  - 一种冲击式压电旋转马达 — [product] 专利名称，涉及冲击式旋转运动的压电马达
  - 一种惯性直线压电马达 — [product] 专利名称，涉及惯性原理的直线压电马达
  - 一种谐振型惯性冲压式压电马达 — [product] 专利名称，涉及谐振和惯性冲压的压电马达
  - 一种由合成方波驱动的直线压电马达 — [product] 专利名称，涉及合成方波驱动的直线压电马达
  - 基于模拟乘法器的传感器电路温漂的自校正电路 — [product] 专利名称，涉及传感器电路温漂自校正的电路
  - 一种惯性旋转压电马达 — [product] 专利名称，涉及惯性旋转的压电马达
  - 一种工作在工频下的谐振式压电泵 — [product] 专利名称，涉及工频谐振式压电泵
  - 一种旋转压电驱动器 — [product] 专利名称，涉及旋转运动的压电驱动器
  - 一种同步冲击压电马达 — [product] 专利名称，涉及同步冲击的压电马达
  - 一种利用平动齿轮传动的压电电机 — [product] 专利名称，涉及平动齿轮传动的压电电机
  - 压电差动快摆镜及其预紧装置和预紧装配方法 — [product] 一种压电差动快摆镜及其预紧装置和预紧装配方法的发明专利名称
  - 光栅传感器性能参数实验研究的装置 — [product] 一种用于光栅传感器性能参数实验研究的装置发明专利名称
  - 电涡流传感器的温度漂移自动校正方法 — [product] 一种电涡流传感器温度漂移自动校正方法的发明专利名称
  - 电涡流位移传感器温度漂移系数的测量装置 — [product] 一种电涡流位移传感器温度漂移系数测量装置的发明专利名称
  - 基于电涡流传感器的导电膜厚度测量系统及方法 — [product] 一种基于电涡流传感器的导电膜厚度测量系统及方法的发明专利名称
  - 压电马达 — [product] 一种压电马达的发明专利名称
  - 集成高精度电容位移传感器的压电驱动机械式移相器 — [product] 一种集成高精度电容位移传感器的压电驱动机械式移相器的发明专利名称
  - 基于纵向莫尔条纹相关计算的光栅位移传感器 — [product] 一种基于纵向莫尔条纹相关计算的光栅位移传感器的发明专利名称
  - 基于莫尔条纹相关计算的光栅位移传感器调试方法 — [product] 一种基于莫尔条纹相关计算的光栅位移传感器调试方法的发明专利名称
  - 基于压电位移台的高稳定性闭环测量系统 — [product] 一种基于压电位移台的高稳定性闭环测量系统的发明专利名称
  - 雅各布天梯 — [product] 一种名为雅各布天梯的实用新型专利名称
  - 高精度的正弦波信号发生电路 — [product] 一种高精度的正弦波信号发生电路的实用新型专利名称
  - 易于实现高精度安装的差动位移传感器 — [product] 一种易于实现高精度安装的差动位移传感器的实用新型专利名称
  - 定子组件 — [product] 一种定子组件的实用新型专利名称
  - 用于电容传感器电路稳定性测试的参考探头 — [product] 一种用于电容传感器电路稳定性测试的参考探头的实用新型专利名称
  - 电容传感器通道切换电路 — [product] 一种电容传感器通道切换电路的实用新型专利名称
  - 电子塞尺 — [product] 一种电子塞尺的实用新型专利名称
  - 可测量非接地目标板的电容传感器 — [product] 一种可测量非接地目标板的电容传感器的实用新型专利名称
  - 电涡流位移传感器探头 — [product] 一种电涡流位移传感器探头的实用新型专利名称
  - 螺纹压电驱动器的行程检测装置 — [product] 一种螺纹压电驱动器的行程检测装置的实用新型专利名称
  - 间隙检测专用电涡流传感器探头 — [product] 一种间隙检测专用电涡流传感器探头的实用新型专利名称
  - 柔性球关节铰链及并联运动平台 — [product] 一种柔性球关节铰链及并联运动平台的实用新型专利名称
  - 智能机械主轴跳动检测系统V1.0 — [product] 一款用于检测机械主轴跳动情况的软件系统，版本为V1.0。
  - 基于人工智能的在线缺陷监测系统V1.0 — [product] 一款利用人工智能技术进行在线缺陷监测的软件系统，版本为V1.0。
  - 智能高精度位移振动角度综合检测分析软件V1.0 — [product] 一款用于位移、振动、角度综合检测分析的软件，版本为V1.0。
  - 精密位移传感器实时数据智能显示采集系统V1.0 — [product] 一款用于精密位移传感器实时数据智能显示与采集的软件系统，版本为V1.0。
  - 精密位移传感器无线数据自动化标定系统V1.0 — [product] 一款用于精密位移传感器无线数据自动化标定的软件系统，版本为V1.0。
  - 精密位移传感器智能在线检测数据监控系统V1.0 — [product] 一款用于精密位移传感器智能在线检测数据监控的软件系统，版本为V1.0。
  - 电容型电子塞尺实时数据显示系统V1.0 — [product] 一款用于电容型电子塞尺实时数据显示的软件系统，版本为V1.0。
  - 飞机复合材料大型结构件成型质量检测系统V1.0 — [product] 一款用于飞机复合材料大型结构件成型质量检测的软件系统，版本为V1.0。
  - 电涡流传感器状态校验仪校准规范 — [concept] 针对电涡流传感器状态校验仪的校准规范，属于国家标准。
  - 电涡流转速、位移复合式传感器校准规范 — [concept] 针对电涡流转速、位移复合式传感器的校准规范，属于国家标准。
  - 纳米技术-微纳米位移测量电涡流法 — [concept] 一项关于微纳米位移测量电涡流法的国家标准。
  - 纳米级电涡流位移传感器 — [concept] 一种具有纳米级分辨率的电涡流位移传感器，属于团体标准。
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 移相器 — [concept] 一种电子器件，用于调整信号相位
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
表格1：
列包括：序号、专利类型、发明名称、申请号/授权号。
序号为1；专利类型为发明；发明名称为一种直线压电马达；申请号/授权号为ZL201710493979.4。
序号为2；专利类型为发明；发明名称为一种冲击式压电旋转马达；申请号/授权号为ZL201810638878.6。
序号为3；专利类型为发明；发明名称为一种惯性直线压电马达；申请号/授权号为ZL201811049645.9。
序号为4；专利类型为发明；发明名称为一种谐振型惯性冲压式压电马达；申请号/授权号为ZL201910230949.3。
序号为5；专利类型为发明；发明名称为一种由合成方波驱动的直线压电马达；申请号/授权号为ZL201910230966.7。
序号为6；专利类型为发明；发明名称为基于模拟乘法器的传感器电路温漂的自校正电路；申请号/授权号为ZL201910265208.9。
序号为7；专利类型为发明；发明名称为一种惯性旋转压电马达；申请号/授权号为ZL201910265851.1。
序号为8；专利类型为发明；发明名称为一种工作在工频下的谐振式压电泵；申请号/授权号为ZL201910303888.9。
序号为9；专利类型为发明；发明名称为一种旋转压电驱动器；申请号/授权号为ZL201910721798.1。
序号为10；专利类型为发明；发明名称为一种同步冲击压电马达；申请号/授权号为ZL201911375792.X。
序号为11；专利类型为发明；发明名称为一种利用平动齿轮传动的压电电机；申请号/授权号为ZL202011291761.9。
序号为12；专利类型为发明；发明名称为一种双向惯性直线压电马达；申请号/授权号为ZL202011369569.7。
序号为13；专利类型为发明；发明名称为一种用于精密液体传输的压电螺杆泵；申请号/授权号为ZL202011468280.0。
序号为14；专利类型为发明；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202111514176.5。
序号为15；专利类型为发明；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202210309561.4。
序号为16；专利类型为发明；发明名称为一种压电驱动装置；申请号/授权号为ZL202510422224.X。
序号为17；专利类型为发明；发明名称为一种螺纹电机的行程检测装置；申请号/授权号为ZL202510875586.4。
序号为18；专利类型为发明；发明名称为一种多模态驱动控制的多定子压电马达；申请号/授权号为ZL202511500847.0。
序号为19；专利类型为发明；发明名称为一种基于夹紧驱动一体化的止回退压电旋转马达；申请号/授权号为ZL202511508610.7。
序号为20；专利类型为发明；发明名称为一种双自由度谐振惯性冲击压电马达；申请号/授权号为ZL202511517231.4。
序号为21；专利类型为发明；发明名称为一种基于电涡流差动非线性效应的四象限跟踪定位传感器；申请号/授权号为ZL202511662021.4。
序号为22；专利类型为发明；发明名称为一种半导体制造用低频谐振型压电电机；申请号/授权号为202511888253.1。
序号为23；专利类型为发明；发明名称为一种行程检测模块及螺纹压电驱动组件；申请号/授权号为202511908159.8。
序号为24；专利类型为发明；发明名称为一种压电驱动器的行程检测装置；申请号/授权号为202511923602.9。
序号为25；专利类型为发明；发明名称为压电差动快摆镜及其预紧装置和预紧装配方法；申请号/授权号为202511954780.8。
序号为26；专利类型为发明；发明名称为一种光栅传感器性能参数实验研究的装置；申请号/授权号为202610180528.4。
序号为27；专利类型为发明；发明名称为一种电涡流传感器的温度漂移自动校正方法；申请号/授权号为201310396067.7。
序号为28；专利类型为发明；发明名称为一种电涡流位移传感器温度漂移系数的测量装置；申请号/授权号为201310740208.2。
序号为29；专利类型为发明；发明名称为基于电涡流传感器的导电膜厚度测量系统及方法；申请号/授权号为201410412326.5。
序号为30；专利类型为发明；发明名称为一种压电马达；申请号/授权号为201510895564.0。
序号为31；专利类型为发明；发明名称为一种集成高精度电容位移传感器的压电驱动机械式移相器；申请号/授权号为202410162812.X。
序号为32；专利类型为发明；发明名称为用于压电驱动移相器的压电驱动单元及其装配预紧工艺；申请号/授权号为202410162833.1。
序号为33；专利类型为发明；发明名称为一种基于纵向莫尔条纹相关计算的光栅位移传感器；申请号/授权号为202410237337.8。
序号为34；专利类型为发明；发明名称为一种基于莫尔条纹相关计算的光栅位移传感器调试方法；申请号/授权号为202410237357.5。
序号为35；专利类型为发明；发明名称为一种基于压电位移台的高稳定性闭环测量系统；申请号/授权号为202211335706.4。
序号为36；专利类型为实用新型；发明名称为雅各布天梯；申请号/授权号为ZL201921283167.8。
序号为37；专利类型为实用新型；发明名称为一种高精度的正弦波信号发生电路；申请号/授权号为ZL201921402212.7。
序号为38；专利类型为实用新型；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202123121997.0。
序号为39；专利类型为实用新型；发明名称为一种定子组件；申请号/授权号为ZL202122357273.X。
序号为40；专利类型为实用新型；发明名称为一种传感器环境温度测量电路及传感器；申请号/授权号为ZL202122977137.0。
序号为41；专利类型为实用新型；发明名称为一种传感器参考探头、处理电路及电涡流位移传感器；申请号/授权号为ZL202122977196.8。
序号为42；专利类型为实用新型；发明名称为一种可变幅值正弦信号源及传感器；申请号/授权号为ZL202122977199.1。
序号为43；专利类型为实用新型；发明名称为一种超薄的、用于极端间隙检测环境的探头以及电涡流传感器；申请号/授权号为ZL202123006977.9。
序号为44；专利类型为实用新型；发明名称为一种电容位移传感器及其柔性探头、柔性连接线；申请号/授权号为ZL202123007043.7。
序号为45；专利类型为实用新型；发明名称为一种用于电容传感器电路稳定性测试的参考探头；申请号/授权号为ZL202220404039.X。
序号为46；专利类型为实用新型；发明名称为一种电容传感器通道切换电路；申请号/授权号为ZL202220417074.5。
序号为47；专利类型为实用新型；发明名称为一种电子塞尺；申请号/授权号为ZL202220682738.0。
序号为48；专利类型为实用新型；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202220694251.4。
序号为49；专利类型为实用新型；发明名称为一种电涡流传感器；申请号/授权号为ZL202220816654.1。
序号为50；专利类型为实用新型；发明名称为一种电涡流位移传感器探头；申请号/授权号为ZL202220911080.6。
序号为51；专利类型为实用新型；发明名称为伪差动电涡流位移传感器探头及传感器；申请号/授权号为ZL202322829745.6。
序号为52；专利类型为实用新型；发明名称为一种螺纹压电驱动器的行程检测装置；申请号/授权号为ZL202522122537.1。
序号为53；专利类型为实用新型；发明名称为一种间隙检测专用电涡流传感器探头；申请号/授权号为ZL202522147648.8。
序号为54；专利类型为实用新型；发明名称为柔性球关节铰链及并联运动平台；申请号/授权号为202620307038.1。
### 5.2 软件著作权清单（10项）
表格1：
列包括：序号、软件著作权名称、授权号。
序号为55；软件著作权名称为基于人工智能的无损检测系统V1.0；授权号为2019SR0780335。
序号为56；软件著作权名称为智能机械主轴跳动检测系统V1.0；授权号为2019SR0784859。
序号为57；软件著作权名称为基于人工智能的在线缺陷监测系统V1.0；授权号为2019SR0784869。
序号为58；软件著作权名称为智能高精度位移振动角度综合检测分析软件V1.0；授权号为2019SR0786017。
序号为59；软件著作权名称为纳米级分辨率电涡流位移传感器实时检测控制系统V1.0；授权号为2022SR0041645。
序号为60；软件著作权名称为精密位移传感器实时数据智能显示采集系统V1.0；授权号为2022SR0042191。
序号为61；软件著作权名称为精密位移传感器无线数据自动化标定系统V1.0；授权号为2022SR0055457。
序号为62；软件著作权名称为精密位移传感器智能在线检测数据监控系统V1.0；授权号为2022SR0055493。
序号为63；软件著作权名称为电容型电子塞尺实时数据显示系统V1.0；授权号为2022SR0371466。
序号为64；软件著作权名称为飞机复合材料大型结构件成型质量检测系统V1.0；授权号为2022SR0377886。
## 六、标准制定完整清单
表格1：
列包括：序号、标准名称、标准类别、标准号、发布日期、实施日期。
序号为1；标准名称为电涡流位移传感器；标准类别为企业标准；标准号为Q/JX12311-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为2；标准名称为电容位移传感器；标准类别为企业标准；标准号为Q/JX12312-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为3；标准名称为电涡流传感器状态校验仪校准规范；标准类别为国家标准；标准号为/；发布日期为2021-12-10；实施日期为2022-12-31。
序号为4；标准名称为电涡流转速、位移复合式传感器校准规范；标准类别为国家标准；标准号为MTC6-2023-03；发布日期为2023-06-13；实施日期为2025-06-30。
序号为5；标准名称为纳米技术-微纳米位移测量电涡流法；标准类别为国家标准；标准号为/；发布日期为初评审通过；实施日期为/。
序号为6；标准名称为纳米级电涡流位移传感器；标准类别为团体标准；标准号为T/AHMT 1-2025；发布日期为2025-09-19；实施日期为2025-09-19。
序号为7；标准名称为高精度传感器标定和测试技术规范 电涡流位移传感器；标准类别为团体标准；标准号为T/JQR 22-2026；发布日期为2026-04-27；实施日期为2026-05-04。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.