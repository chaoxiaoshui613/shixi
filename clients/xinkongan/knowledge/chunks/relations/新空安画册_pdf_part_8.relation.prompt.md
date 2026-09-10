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

Document: 新空安画册.pdf [part 8]

Known glossary terms (extract relations ONLY between these):
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 内网专属标注工具 — [product] 在内网环境中使用的专用数据标注工具
  - 自动化训练流水线 — [concept] 自动化的模型训练流程
  - 模型评测体系 — [concept] 用于评估模型性能的体系
  - 智能数据筛选 — [concept] 自动筛选有效训练样本的功能
  - 灰度发布机制 — [concept] 小范围试点验证后全量发布的机制
  - AI辅助自动标注 — [concept] 利用AI辅助进行自动标注的功能
  - 增量训练能力 — [concept] 在原有模型基础上持续训练的能力
  - 全流程无人值守 — [concept] 整个流程无需人工干预的特性
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 统筹中枢 — [concept] 统一服务系统，实现平台资源集中管控
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大模型 — [concept] 平台核心能力之一
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。

---BEGIN DOCUMENT---
## 用户价值
实现零人工、零等待、零门槛的算法自主进化，算法精度随飞行时长持续提升，长期稳定适配复杂场景、极端天气、特殊环境，真正做到越用越准、越飞越智能。
内网专属标注工具
自动化训练流水线
模型评测体系
智能数据筛选
灰度发布机制
形成数据-算法-业务的正向飞轮适配各类复杂实战场景
AI 辅助自动标注
增量训练能力
A/B 测试验证
全流程无人值守
在内网环境独立运行，数据不出域、安全合规，支持框选、分类、打点等多元标注方式。
无需专业算法工程师操作，系统自动完成数据清洗、模型训练、参数调优。
自动输出准确率、召回率、误报率等指标，直观展示模型提升效果。
支持小范围试点验证，稳定后再全量推送，保障业务不间断、无风险。
自动过滤模糊、逆光、无效画面，只保留高价值训练样本。
大模型自动完成目标识别、框选、分类，大幅减少人工工作量。
不丢失原有模型能力，只在新数据上持续优化，越训越准。
新老模型自动对比，确保新版本更稳、更准再发布。
从采集到发布全程自动化，无需人工干预、无需算法专家。
# LOW-ALTITUDE GOVERNANCE
一网统飞政务低空治理应用
随着城市治理对空中视角的需求激增，传统无人机应用普遍面临资源分散、重复采购、空域冲突、数据孤岛等痛点。依托低空数智平台打造的 “一网统飞” 应用，以 “一网统飞、一机多飞、一飞多用”为核心理念，构建政府主导的统一化、智能化无人机管理体系，实现跨部门协同调度与高效治理，成为支撑城市精细化治理的低空数字底座。
## 统筹中枢 统一服务系统
全场景统一入口与服务中枢，实现平台资源集中管控与标准化服务输出。提供统一门户、权限认证、地图与信息服务，打破部门间信息壁垒，支撑跨业务协同。
## 系统核心 统一飞行控制
无人机飞行调度的中枢大脑，支撑全场景飞行任务高效执行。支持任务规划、态势监控与数据全链路管理，兼容多机型多机场，适配巡检、应急等多类场景。
## 应用中枢统一数据管理
低空数据（视频、图像）的处理与分发中枢，为上层业务提供稳定数据支撑。实现多源数据汇聚、存储、处理与按需转发，支持分级推送与权限管控，适配多部门业务需求。
## 统一智能分析
低空智能分析的核心引擎，为场景研判提供全流程算法支撑。
支持智能识别配置、模型训练与迭代优化，实现目标识别、异常告警与结果研判，适配复杂实战场景。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.