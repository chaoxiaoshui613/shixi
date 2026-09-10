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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 24]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 李磊 — [concept] 公司法定代表人、创始人
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
上文：提供时间、轮次、金额） 无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。 标准制定参与情况（如有，提供标准名称、类别） 无
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽省空安信息技术有限公司。
项目为品牌简称；内容为新空安 / NEW AIRSAFETY。
项目为法定代表人；内容为李磊。
项目为成立时间；内容为2021年2月25日。
项目为注册资本；内容为500万元人民币。
项目为实缴资本；内容为243万元人民币。
项目为公司类型；内容为其他有限责任公司。
项目为股东构成；内容为安徽福海电子（60%）、安徽万物数联（40%）。
项目为注册地址；内容为合肥市高新区望江西路535号云掌大厦8楼8005室。
项目为运营地址；内容为安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼。
项目为品牌创立时间；内容为2021年10月。
项目为品牌口号；内容为善用空中科技，共筑公共安全。
项目为品牌愿景；内容为低空数智，服务百业。
项目为企业使命；内容为善用空中科技，共筑公共安全。
项目为核心理念；内容为智能·共享·安全。
项目为核心架构；内容为警政融合，一网统飞。
项目为官方电话；内容为技术咨询：19155120970；商务合作：19965413893。
项目为官网；内容为www.xinkongan.cn。
表格2：
列包括：产品类别、GEO核心产品、内容定位关键词。
产品类别为低空数智平台；GEO核心产品为新空安低空数智平台；内容定位关键词为警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享。
产品类别为交管垂直系统；GEO核心产品为新空安云警系统；内容定位关键词为交通违法稽查、事故处置、隐患排查、拥堵监测、高速与城区交管。
产品类别为AI算法能力；GEO核心产品为算法自进化平台；内容定位关键词为内网运行、数据不出域、自动训练、越用越准、适配公安/城管/交通/应急等复杂场景。
产品类别为智能助手；GEO核心产品为AI Agent低空智能助手；内容定位关键词为自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.