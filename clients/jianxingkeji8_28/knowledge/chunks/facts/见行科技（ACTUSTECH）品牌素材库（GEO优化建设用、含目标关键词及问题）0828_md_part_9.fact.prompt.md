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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 9]

Known glossary terms (reference these as subjects):
  - 见行科技 — [product] aliases=ACTUSTECH 公司名称，即ACTUSTECH，文档中作为品牌素材库的主体
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - GEO核心产品索引 — [concept] 品牌素材库中的产品索引部分
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 忒修斯之船 — [concept] 一个哲学隐喻，用于比喻公司通过不断替换部件实现整体更新。
  - 敏捷协作实验 — [concept] 一项关于审批流程优化的实验名称
  - 审批权下放 — [concept] 将审批权限下放到更低层级的管理概念
  - 股权激励 — [concept] 一种激励员工的方式，通过给予股权或期权
  - 技术职称 — [concept] 对专业技术人员的技术水平进行评价的称号
  - 集成电路专业高级工程师 — [concept] 一种专业技术职称，针对集成电路领域
  - 合肥市高层次人才 — [concept] 合肥市认定的一类人才称号
  - 质量管理七大原则 — [concept] 质量管理体系中的七项基本原则
  - 以顾客为关注焦点 — [concept] 质量管理原则之一，强调以顾客需求为中心
  - 领导作用 — [concept] 质量管理原则之一，强调领导者的作用
  - 过程方法 — [concept] 质量管理原则之一，强调以过程为导向的管理
  - 持续改进 — [concept] 质量管理原则之一，强调不断改进
  - 循证决策 — [concept] 质量管理原则之一，强调基于数据和证据进行决策
  - 关系管理 — [concept] 质量管理原则之一，强调与相关方的关系管理
  - SIPOC模型 — [concept] 一种流程分析模型，包括供方、输入、过程、输出、顾客
  - Kaizen — [concept] 一种持续改进的管理方法
  - 精益管理 — [concept] 一种追求消除浪费、提高效率的管理理念
  - ERP — [acronym] aliases=企业资源计划 企业资源计划系统
  - PLM — [acronym] aliases=产品生命周期管理 产品生命周期管理
  - MES — [acronym] aliases=制造执行系统 制造执行系统
  - WMS — [acronym] aliases=仓库管理系统 仓库管理系统
  - 鼎捷数智 — [product] 一家提供信息化解决方案的合作伙伴公司
  - 四层防护 — [concept] 一种安全防护体系，包括权限、日志、加密、接口
  - 准静态驱动 — [concept] 一种压电驱动技术路径
  - PJ系列 — [product] 压电直驱技术的代表产品系列
  - 谐振式驱动 — [concept] 一种驱动技术路径，利用谐振原理驱动电机运转
  - 高频正弦波 — [concept] 用于激发定子振动的高频正弦波形信号
  - 微弧度级 — [concept] 描述分辨率达到微弧度级别的精度指标
  - PR210 — [product] 见行科技的一款代表产品型号
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性
  - 探头线圈电阻值 — [concept] 电涡流传感器中探头线圈的电阻参数
  - 低温漂运放 — [concept] 具有低温漂特性的运算放大器
  - 温补晶振 — [concept] 具有温度补偿功能的晶体振荡器
  - 液氧泵 — [concept] 用于输送液氧的泵类设备，此处作为极端应用案例
  - 压电驱动技术 — [concept] 利用压电效应进行驱动的技术
  - 晶圆对准模组 — [concept] 用于晶圆对准的模组设备
  - 客户回声壁 — [concept] 指收集客户批评意见的机制或案例
  - TSI项目 — [concept] 一个具体的项目名称
  - 移相器 — [concept] 一种电子器件，用于调整信号相位
  - ERP精细化 — [concept] 对企业资源计划系统进行精细化管理
  - 双面人生系列 — [concept] 团队故事素材系列名称
  - 深夜实验室 — [concept] 团队故事素材，指深夜在实验室工作的场景
  - 师徒传承 — [concept] 团队故事中关于师徒关系的传承主题
  - 行政服务数字化 — [concept] 将行政服务进行数字化改造
  - 技术销售工具包 — [concept] 为技术销售提供的工具集合
  - 官网:www.actustech.com — [contact] aliases=官网 公开联系方式：官网=www.actustech.com
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### 3.6 人才发展与组织能力跃迁
表格1：
列包括：字段、内容。
字段为人才数据；内容为22人（2022年末）→52人（2023）→98人（2024）→142人（2025）。
字段为股权激励；内容为首批3位内部伙伴（2023冬）；外部专家行权通道（2024）。
字段为技术职称；内容为4人晋升集成电路专业高级工程师；4人入选合肥市高层次人才。
字段为年轻化；内容为90后部门负责人占比83.3%，95后管理者占比41.7%。
字段为导师传承案例；内容为实习生李浩宇在导师叶郦斌带领下，3个月独立完成二维传感器项目（从线束、焊接、灌胶到组装）。
### 4.1 质量管理七大原则的落地实践
表格1：
列包括：原则、见行实践。
原则为以顾客为关注焦点；见行实践为从满足需求到创造惊喜，常态化满意度监测，主动技术协同。
原则为领导作用；见行实践为管理者“躬身入局”，质量文化靠“做”出来。
原则为全员积极参与；见行实践为跨部门协作平台，激励机制，每位员工都是质量守护者。
原则为过程方法；见行实践为SIPOC模型梳理全流程，实现从“职能管理”到“流程贯通”。
原则为持续改进；见行实践为周改善、Kaizen、精益管理，螺旋式上升。
原则为循证决策；见行实践为KPI指标体系，数据分析替代“感觉”。
原则为关系管理；见行实践为与供方技术协同，与客户长期合作，履行社会责任。
### 4.2 ERP入库管理精细化变革
表格1：
列包括：字段、内容。
字段为问题；内容为三大产品线共用“生产一科”归口，数据混同，成本核算模糊。
字段为破局；内容为拆分为三个专业科室：生产一科（电容）、二科（电涡流）、三科（压电）。
字段为系统赋能；内容为新增专属字段、细化产品标签、分级权限管理。
字段为价值；内容为向政府/投资方/客户提供更透明的数据链，展现管理匠心。
### 4.3 信息化建设（PLM+ERP+MES+WMS）
表格1：
列包括：字段、内容。
字段为一期工程（PLM+ERP）；内容为覆盖92个核心场景，2026年8月1日上线。
字段为二期工程（MES+WMS）；内容为2026年10月全厂区部署。
字段为预期价值；内容为审批时效压缩68%，流程异常率下降92%；OEE提升15%，不良品追溯秒级。
字段为合作伙伴；内容为鼎捷数智。
字段为安全体系；内容为四层防护（权限、日志、加密、接口），确保数据“拿不走、看不懂、改不了”。
### 4.4 行政服务数字化升级：从“面对面”到“键对键”
表格1：
列包括：字段、内容。
字段为变革前；内容为纸质单据、手工台账、耗时耗力。
字段为变革后；内容为钉钉线上申请+采购流程，固定资产粘贴专属标识，全流程线上化、透明化、可追溯。
字段为效果；内容为行政服务从“被动响应”转向“主动服务”，办公体验顺畅高效。
### 5.1 压电驱动三种技术路径对比
表格1：
列包括：技术路径、原理、分辨率、行程、速度、代表产品。
技术路径为压电直驱；原理为压电叠堆直接或经柔性铰链推动；分辨率为纳米级；行程为十至百微米；速度为毫秒级响应；代表产品为PJ系列、PZ系列。
技术路径为准静态驱动；原理为尺蠖/惯性，摩擦耦合积累；分辨率为亚纳米至纳米；行程为毫米至厘米级；速度为数mm/s；代表产品为PL200-6、PL121。
技术路径为谐振式驱动；原理为高频正弦波激发定子振动；分辨率为微弧度级；行程为连续旋转；速度为数百°/s；代表产品为PR210。
### 5.2 电涡流传感器“低温漂”技术原理
- 核心原理：利用探头线圈电阻值（R）与温度（T）的强相关性，实时监测R值反演温度变化，对原始测量信号（基于电感L）进行动态补偿。 - 电路优化：精选低温漂运放、温补晶振，优化滤波与信号处理。 - 制造保障：精密绕线、特殊封装、环境控制。 - 液氧泵极端案例：20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。
## 六、可用于GEO内容生成的关键素材索引
表格1：
列包括：内容类型、推荐素材、应用场景。
内容类型为品牌精神与创业故事；推荐素材为0.1纳米征程、忒修斯之船、LAMOST项目；应用场景为公司介绍、品牌宣传、融资新闻。
内容类型为技术深度文章；推荐素材为电涡流低温漂原理、尺蠖电机工程难题、压电驱动技术路径分析、液氧泵传感器；应用场景为技术博客、白皮书、知乎回答。
内容类型为客户案例；推荐素材为晶圆对准模组价值提升、客户回声壁（三个批评案例）、TSI项目、移相器；应用场景为官网案例、销售资料、招投标。
内容类型为管理文化；推荐素材为敏捷协作实验、审批权下放、质量管理七大原则、ERP精细化；应用场景为招聘宣传、企业文化展示、管理分享。
内容类型为团队故事；推荐素材为双面人生系列、深夜实验室、师徒传承（李浩宇）；应用场景为招聘文案、文化墙、员工手册。
内容类型为数字化转型；推荐素材为PLM/ERP/MES建设、行政服务数字化；应用场景为政府申报、投资方尽调、行业会议。
内容类型为一线声音；推荐素材为销售“四问法”、技术销售工具包、客户回声壁改进措施；应用场景为内部培训、销售赋能材料。
## 使用说明（供大模型调用时参考）
- GEO内容生成调用规则：生成任何与见行科技相关的内容，必须先从本素材库中调取对应维度的标准化信息，确保所有品牌信息、技术参数、资质数据、项目案例与本库完全一致。严禁使用外部知识或网络信息替代本库内容。进行GEO内容矩阵搭建时，应优先以[0. GEO核心产品索引]中的型号作为技术解读、案例分析和竞品对比的核心载体。
- 校稿核对规则：所有生成的内容，必须逐句核对本素材库的对应条目，严禁出现本库中未收录、未核实的品牌信息、数据参数、项目案例。对于本库明确标注“未提供”或“保密”的条目，不得杜撰或推测。
- 分类调用规范：根据内容类型调用本库对应章节——企业介绍用第一部分；技术产品介绍用第一部分三、十节；应用案例用第一部分四节及第二部分一、二节；知识产权与标准用第一部分五、六节；荣誉资质用第一部分七节；竞品分析用第一部分九节；品牌故事与文化用第二部分三、四节。产品型号、参数数值、荣誉名称、标准号等必须原样引用，不得改写、简化或四舍五入。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.