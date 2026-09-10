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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 43]

Known glossary terms (extract relations ONLY between these):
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
  - 股权激励 — [concept] 一种激励员工的方式，通过给予股权或期权
  - 技术职称 — [concept] 对专业技术人员的技术水平进行评价的称号
  - 集成电路专业高级工程师 — [concept] 一种专业技术职称，针对集成电路领域
  - 合肥市高层次人才 — [concept] 合肥市认定的一类人才称号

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

Extract concept relations. Return ONLY valid JSON per the schema.