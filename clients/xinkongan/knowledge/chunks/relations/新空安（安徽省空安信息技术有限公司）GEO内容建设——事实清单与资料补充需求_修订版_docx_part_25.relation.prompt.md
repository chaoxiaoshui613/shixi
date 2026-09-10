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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 25]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：。
产品类别为智能助手；GEO核心产品为AI Agent低空智能助手；内容定位关键词为自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
表格3：
列包括：产品名称、定位、核心功能。
产品名称为新空安低空数智平台；定位为警政融合一网统飞底座；核心功能为作为第三代低空数智系统，构建“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式；集成设备管理、任务调度、数据采集、算法调用、智能分析全流程闭环；覆盖公安、交通、消防、应急、林业、水利、环保、城管等60+场景化解决方案。
产品名称为新空安云警系统；定位为交警交管垂直应用；核心功能为聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测四大场景；20+交管专属算法，全栈自研，符合GA/T49-2019事故绘图标准。
产品名称为算法自进化平台；定位为AI算法自进化能力；核心功能为打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.