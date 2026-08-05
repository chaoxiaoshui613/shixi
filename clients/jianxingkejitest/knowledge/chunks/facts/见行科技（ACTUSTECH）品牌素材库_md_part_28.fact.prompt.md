You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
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

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 28]

Known glossary terms (reference these as subjects):
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - OA — [acronym] 办公自动化系统，用于在线处理审批、流程、沟通等日常办公任务。
  - KPI — [acronym] 关键绩效指标，用于量化衡量业务目标达成情况，常构成企业管理的指标体系。
  - 敏捷协作 — [concept] 借鉴敏捷方法论的组织协作方式，强调小步快跑、频繁反馈和跨团队同步。
  - 四级响应 — [jargon] 企业内部将沟通响应按紧急程度和层级分为即时、迭代、专项、直达四种方式，以保证信息高效传达。
  - 流程再造 — [concept] 对企业现有业务流程进行根本性再设计，以大幅提升效率、降低成本或改善质量。
  - 秒批 — [jargon] 审批流程由系统快速自动完成，无需逐级人工等待，显著缩短审批时间。
  - AB岗 — [jargon] 每个关键岗位设置A、B两名责任人，A岗缺席时B岗能及时补位，保障业务连续性。
  - 一专多能 — [jargon] 员工在精通一项核心技能的同时掌握多种辅助技能，以增强岗位弹性和团队灵活性。
  - 第一性原理 — [concept] 回归问题最本质的前提和基本规律进行推理，而不是依赖类比或既有经验。
  - 系统性风险 — [concept] 由整个系统或市场引发、无法通过局部调整或分散化消除的风险。
  - 机会成本 — [concept] 选择某个方案时因放弃其他可选方案而失去的最大潜在收益。
  - 容错文化 — [concept] 组织鼓励尝试和容忍失败，让员工能从错误中学习并持续创新的管理文化。
  - 闭环模式 — [concept] 管理流程在计划、执行、检查、改进之间形成封闭循环，确保问题被完整处理并持续优化。
  - 一人一机一档 — [jargon] 安全生产管理方式：每名员工固定使用一台设备并建立独立档案，便于追溯和责任认定。
  - 股权激励 — [concept] 公司以股权或期权等权益工具给予员工长期激励，使员工利益与公司发展绑定。
  - 行权通道 — [concept] 期权持有人行使期权权利、按约定价格购买公司股票的具体渠道或机制。
  - 集成电路专业高级工程师 — [concept] 在集成电路领域经国家评定认可的高级工程师职称，代表较高的专业技术水平。
  - 合肥市高层次人才 — [concept] 合肥市对高层次专业人才进行的官方认定，入选者通常可享受人才政策待遇。
  - 线束 — [concept] 将多根电线或电缆按电路要求捆扎在一起的组件，是电子设备中传输信号和电力的常见部件。
  - 灌胶 — [concept] 将胶水或树脂灌入元器件内部或接口处，用于固定、绝缘、防潮和保护的制造工艺。
  - 二维传感器 — [concept] 能够同时测量两个方向或维度物理量（如平面位置、两路信号）的传感器，常用于精密定位与测量。

---BEGIN DOCUMENT---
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
### 3.6 人才发展与组织能力跃迁
表格1：
列包括：字段、内容。
字段为人才数据；内容为22人（2022年末）→52人（2023）→98人（2024）→142人（2025）。
字段为股权激励；内容为首批3位内部伙伴（2023冬）；外部专家行权通道（2024）。
字段为技术职称；内容为4人晋升集成电路专业高级工程师；4人入选合肥市高层次人才。
字段为年轻化；内容为90后部门负责人占比83.3%，95后管理者占比41.7%。
字段为导师传承案例；内容为实习生李浩宇在导师叶郦斌带领下，3个月独立完成二维传感器项目（从线束、焊接、灌胶到组装）。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.