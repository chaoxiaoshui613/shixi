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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 26]

Known glossary terms (extract relations ONLY between these):
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 等保三级 — [concept] 信息安全等级保护三级认证。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 行为分析 — [concept] AI算法模块，用于分析行为。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - GNSS诱骗 — [concept] aliases=GNSS欺骗 一种通过伪造卫星信号干扰无人机导航的反制技术。
  - 定向打击 — [concept] 针对特定目标进行精确反制的处置模式。
  - 宽频打击 — [concept] 在指定频段范围内进行干扰的反制模式。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 大模型 — [concept] 平台核心能力之一
  - 智能接警侦察 — [concept] 模块，实现警情一键接收、自动派发与闭环处置，低空目标智能识别与轨迹追踪，适配公安110接警体系。
  - 低空智能巡检作业 — [concept] 模块，支持固定/自定义航线全自主巡检，异常自动识别与告警，7×24小时不间断巡检。
  - 多部门协同指挥 — [concept] 模块，实现跨警种跨部门资源统一调度、实时态势共享与多端协同指挥。
  - 二三维空间数字建模 — [concept] 模块，利用低空航测数据自动处理生成高精度二三维模型，支持倾斜摄影/LiDAR多源融合。
  - 多网段安全适配 — [concept] 模块，支持跨网段跨网络部署，适配公安双网双平台架构，符合公安等保三级要求。
  - 低空侦测反制设备融合 — [concept] aliases=低空侦测反制融合 模块，实现空域侦测、反制设备联动，黑飞目标自动识别与反制，多厂商多类型设备统一接入、统一管控。
  - 多端设备统一接入管理 — [concept] 模块，支持多品牌多机型无人机、地面终端统一接入，兼容大疆主流机型，设备全生命周期管理。
  - 原生共享底座 — [concept] 模块，提供统一用户权限、组织架构、数据字典、流程引擎底座，云原生架构，多租户，支持区县到省市规模部署。
  - 公安等保三级 — [concept] 公安信息安全等级保护三级要求，多网段安全适配模块符合该要求。
  - 黑飞目标 — [concept] 低空安全领域概念，指未经许可的无人机飞行目标，需要自动识别与反制。
  - AI算法 — [concept] 人工智能算法

---BEGIN DOCUMENT---
（文档开头）
上文：为打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景。
表格4：
列包括：模块名称、核心功能、技术亮点。
模块名称为智能接警侦察；核心功能为警情一键接收、自动派发与闭环处置；低空目标智能识别与轨迹追踪；技术亮点为适配公安110接警体系，警情与低空任务自动联动。
模块名称为低空智能巡检作业；核心功能为固定/自定义航线全自主巡检；异常自动识别与告警；技术亮点为7×24小时不间断巡检，多机型统一调度。
模块名称为多部门协同指挥；核心功能为跨警种跨部门资源统一调度；实时态势共享与多端协同；技术亮点为打破部门数据壁垒，多端同步指挥。
模块名称为二三维空间数字建模；核心功能为低空航测数据自动处理生成高精度二三维模型；技术亮点为倾斜摄影/LiDAR多源融合，厘米级精度。
模块名称为智能低空算法；核心功能为目标识别、行为分析、异常告警等AI算法库；技术亮点为适配低空复杂场景，支持边缘端/云端部署。
模块名称为多网段安全适配；核心功能为跨网段跨网络部署；适配公安双网双平台架构；技术亮点为独创跨网数据安全交换技术，符合公安等保三级要求。
模块名称为低空侦测反制设备融合；核心功能为空域侦测、反制设备联动，黑飞目标自动识别与反制；技术亮点为多厂商多类型设备统一接入、统一管控。
模块名称为低空智能Agent助手；核心功能为基于大模型的智能对话助手，支持业务咨询、任务规划；技术亮点为深度适配低空警务、交管业务场景。
模块名称为多端设备统一接入管理；核心功能为多品牌多机型无人机、地面终端统一接入；技术亮点为兼容大疆主流机型，设备全生命周期管理。
模块名称为原生共享底座；核心功能为统一用户权限、组织架构、数据字典、流程引擎底座；技术亮点为云原生架构，多租户，支持区县到省市规模部署。
模块名称为低空侦测反制融合；核心功能为空域侦测、反制设备联动，黑飞目标自动识别与反制；构建探测-识别-评估-处置-存证全链路可视化防控体系；技术亮点为多厂商多类型设备统一接入、统一管控；支持白名单自动放行、黑名单分级响应、定向打击/宽频打击/GNSS诱骗等多种处置模式。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.