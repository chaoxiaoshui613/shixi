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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - AI低空智能算法仓库 — [concept] aliases=AI智能算法仓库 新空安自研的算法集合，包含30多种AI识别算法，覆盖多个领域。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 行为分析 — [concept] AI算法模块，用于分析行为。
  - 环境识别 — [concept] AI算法模块，用于识别环境。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - SaaS — [acronym] 软件即服务模式
  - 私有化部署 — [concept] 部署模式
  - 空间智能飞控 — [concept] 平台核心能力之一
  - 实时算法 — [concept] 平台核心能力之一
  - 大模型 — [concept] 平台核心能力之一
  - 视频结构化分析 — [concept] 关键技术能力
  - 全栈自研AI目标识别 — [concept] 关键技术能力
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 政务网 — [concept] 网络环境类型
  - 视频专网 — [concept] 网络环境类型
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：，在视频结构化分析、全栈自研AI目标识别等关键技术上稳居行业领先水平，深耕大安防、大交通核心赛道。
**二、核心产品体系**
**2.1 GEO核心产品索引**
表格：产品类别 GEO核心产品 内容定位关键词 低空数智平台 新空安低空数智平台 警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享 交管垂直系统 新空安云警系统 交通违法稽查、事故处置、隐患排查、拥堵监测、高速与城区交管 AI算法能力 算法自进化平台 内网运行、数据不出域、自动训练、越用越准、适配公安/城管/交通/应急等复杂场景 智能助手 AI Agent低空智能助手 自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成
**2.2 新空安低空数智平台（旗舰产品）**
作为全新第三代低空数智系统，新空安低空数智平台以“警政融合，一网统飞”为核心架构，全面覆盖公安、交通、消防、应急、林业、水利、环保、城管等多行业无人机应用场景，实现“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式。平台构建AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖。
**核心能力**：
• 空间智能飞控+实时算法+大模型深度融合
• 支持统建、共建、融合共享，实现真正的多元共享
• 全栈自主研发，数据安全可控，权限隔离机制完善
• 自研多种AI算法，小目标准确识别，自动告警、自动统计
• 超低延时视频回传、一张图指挥调度、信息实时分享、全流程数据治理
• 支持SaaS即开即用与私有化部署两种模式
平台同时支持SaaS即开即用与私有化部署两种模式，具备设备全兼容能力，适配政务网、视频专网、互联网等多网络环境；提供空间智能（飞控+实时算法+大模型深度融合）、智能对接接处警平台、智能匹配最优机场、智能处置助手等能力；构建起感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合。
覆盖规模：60+场景化解决方案，服务全国320+政企客户，100+小类AI算法与20+定制化场景算法，支持SaaS即开即用与私有化部署两种模式。
**2.3 三大核心产品系统**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.