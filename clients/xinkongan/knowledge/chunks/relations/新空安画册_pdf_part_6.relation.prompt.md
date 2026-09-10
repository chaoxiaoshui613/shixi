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

Document: 新空安画册.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 自进化引擎 — [concept] 算法自进化平台内置的自动化闭环能力组件，实现数据采集-标注-训练-发布全链路自动化
  - 国标级事故勘察 — [concept] 符合GA/T49-2019道路交通事故现场绘图标准，自动生成勘察图的能力
  - 智能指挥调度 — [concept] 支持航线自主绘制/自动生成，警情秒级下发、人机协同处置的指挥调度能力
  - 全链路数据打通 — [concept] 无缝对接交管集指平台，数据实时同步，支持本地私有化部署的能力
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 功能操作智能指引 — [concept] 以问答形式提供全场景操作教学、流程指引、功能答疑的能力
  - 交管集指平台 — [product] 交管集成指挥平台，用于数据实时同步对接
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 私有化部署 — [concept] 部署模式
  - 大模型 — [concept] 平台核心能力之一
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
## 国标级事故勘察
符合GA/T49-2019 道路交通事故现场绘图标准，自动生成勘察图，比例尺误差＜10cm，证据规范有效。
智能指挥调度
支持航线自主绘制 / 自动生成，警情秒级下发、人机协同处置，数据大屏实时可视化管控全局。
## 全链路数据打通
无缝对接交管集指平台，数据实时同步，支持本地私有化部署，全面适配国产化系统要求。
## AI Agent Assistant
AI Agent 依托大模型自然语言交互能力，面向低空全业务场景打造智能专属助手。无需复杂手动操作，通过对话式指令，即可自主完成航线任务调度、算法匹配分析、数据报表统计、远程飞行操控、操作流程指引等全链路自动化工作，把繁琐操作交给 AI 代理，大幅降低使用门槛，提升低空业务作业效率。
## 算法自进化平台
打破传统算法固化困境，内置自进化引擎，实现数据采集-标注-训练-发布全链路自动化，形成 “越用越准” 的飞轮效应；算法精度随实战数据持续迭代优化，适配各类复杂实战场景，精准捕捉每一个目标，解决传统算法对复杂环境适配差的痛点。
## Algorithm Self-Evolution
传统低空 AI 算法普遍存在 “出厂即固化” 的痛点：部署后无法适配本地复杂场景，准确率随环境变化持续下降，且依赖厂商定期更新模型，迭代周期长、响应慢。新空安创新打造算法自进化平台，内置全流程自动化闭环能力，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，让目标检测算法在实战中持续学习、自主优化，形成越用越准、越飞越稳的长效飞轮效应，彻底打破算法固化瓶颈，全面适配公安、城管、交通、应急等各类复杂低空实战场景。
## 任务与算法智能联动
依托语言交互下达指令，AI Agent 自动理解业务需求，自主规划航线、创建任务、智能排期下发；
同时根据场景自动匹配加载对应 AI 识别算法，无需人工手动选配，实现 “一句话发任务、自动配算法、多场景分析”；
全程自主监控任务进度，异常自动感知、及时提醒，全程无人值守也能稳妥落地。
## 功能操作智能指引
以问答形式，提供全场景操作教学、流程指引、功能答疑；用户有任何操作疑问，直接向 AI Agent 提问，即可获得步骤式精准引导，覆盖任务创建、设备调度、远程操控、数据查看等全部流程；
新手无需学习繁杂菜单，随问随教、即学即用，大幅降低系统上手和培训成本。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.