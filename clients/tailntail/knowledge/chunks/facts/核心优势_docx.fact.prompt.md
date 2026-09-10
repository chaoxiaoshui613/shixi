You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 核心优势.docx

Known glossary terms (reference these as subjects):
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - ISO — [acronym] 国际标准化组织认证，公司通过该认证
  - TUV — [acronym] 德国技术监督协会认证，公司通过该认证
  - 电磁干扰测试暗室 — [concept] 精密实验设备，用于电磁干扰测试
  - 恒温恒湿试验箱 — [concept] 精密实验设备，用于恒温恒湿环境测试
  - 盐雾试验机 — [concept] 精密实验设备，用于盐雾腐蚀测试
  - 宠物智能用品 — [concept] 公司专注研发的产品类别，指智能宠物产品
  - 宠物饮水机 — [product] 一种用于宠物饮水的装置，本专利的实用新型名称。
  - 喂食器 — [product] 公司专利产品之一，宠物智能用品
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 数字化智造基地 — [concept] 数字化智能制造基地，指自建的现代化生产基地
  - 智能云仓系统 — [product] 用于动态调节全球库存的智能仓储系统
  - 数字化工厂 — [concept] 采用数字化技术进行生产的工厂
  - SMT生产线 — [concept] aliases=半自动SMT生产线 表面贴装技术生产线，用于电子元件贴装
  - WMS系统 — [concept] aliases=仓库管理系统,工业级WMS系统 仓库管理系统，用于管理库存和仓储作业
  - AI视觉质检系统 — [product] 基于人工智能的视觉质量检测系统
  - 柔性生产 — [concept] 能够灵活适应多品类产品生产的制造方式
  - 品控体系 — [concept] 质量控制体系，涵盖从原料到成品的质检流程
  - ISO9001 — [acronym] 国际质量管理体系标准
  - 质检节点 — [concept] 质量检测过程中的关键检查点
  - 供应链协同平台 — [product] 开放给经销商查看生产排期和库存的协同系统
  - 安全库存 — [concept] 为应对需求波动而设置的额外库存量
  - 可靠性实验室 — [concept] 用于测试产品可靠性的实验室
  - 可程式恒温恒湿试验箱 — [product] 可编程控制温度和湿度的试验箱
  - 精密盐雾试验机 — [product] 用于盐雾腐蚀测试的精密设备
  - 线材弯折试验机 — [product] 用于测试线材弯折性能的设备
  - 噪音测试箱 — [product] 用于测试噪音的箱体设备
  - 核心专利 — [concept] 核心专利
  - 智能控制 — [concept] 智能控制技术
  - 结构创新 — [concept] 结构创新
  - 用户体验 — [concept] 用户体验
  - 现代化生产线 — [concept] 现代化生产线
  - 数字化管理 — [concept] 数字化管理
  - 科学品控 — [concept] 科学品控
  - 全链路体系 — [concept] 全链路体系
  - 快速打样 — [concept] 快速制作样品的过程
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

---BEGIN DOCUMENT---
（文档开头）
研发基建
我们设立了行业先进的可靠性实验室。配备电磁干扰测试暗室、可程式恒温恒湿试验箱、精密盐雾试验机、线材弯折试验机及噪音测试箱等多部精密设备，对材料特性、产品耐用性、性能可靠性与电子元件寿命进行科学测试与数据验证，为每一台产品的卓越品质提供坚实保障。
专利布局
专注宠物智能用品研发，在饮水机、喂食器等品类积累多项核心专利，覆盖智能控制、结构创新与用户体验。我们以持续技术创新推动产品迭代，致力于为宠物家庭提供更便捷、安全、健康的生活方案，让爱与陪伴更从容
智造实力
扎根东莞10000㎡数字化智造基地，我们构建了涵盖现代化生产线、数字化管理及科学品控的全链路体系，并通过ISO/TUV权威双认证，实现月产量120,000台以上的高效产出。依托智能云仓系统，动态调节全球库存，实现全链路精准协同，确保高效率、高确定性的交付承诺。
智造基地
自建10000㎡数字化工厂，配备8条半自动SMT生产线、工业级WMS系统设备及AI视觉质检系统，支持宠物饮水机/喂食器/储粮桶等全品类柔性生产，月均产能达15万台
品控体系
通过ISO9001/TUV双认证，建立从原料入厂到成品出库的多道质检节点，产品不良率低于0.3‰。
库存管理
开放供应链协同平台，支持经销商实时查看生产排期与库存物料，按系统配备安全库存
技术壁垒
专利护城河、产品快速迭代能力、资深研发团队、差异化产品矩阵
产能保障
7×24：小时快速响应、支持 OEM/ODM 定制、15 天快速打样周期、稳定交付能力。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.