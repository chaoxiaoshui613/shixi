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

Document: 新空安画册.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 道路隐患排查 — [concept] aliases=道路隐患智能排查 自动识别路面抛洒物、坑洼裂缝、动物闯入，实时告警并闭环处置的排查能力
  - 自进化引擎 — [concept] 算法自进化平台内置的自动化闭环能力组件，实现数据采集-标注-训练-发布全链路自动化
  - 全域感知 — [concept] 以无人机为天空之眼开展全域巡航，网格化覆盖高速路网与城区街巷的感知能力
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 事前预防风险前置 — [concept] 道路隐患智能排查、非法闯入主动预警、拥堵态势感知等事前预防能力
  - 事中处置高效管控 — [concept] 交通违法稽查、交通事故快处、交通秩序劝导等事中处置能力
  - 事后追溯全链可查 — [concept] 视频离线分析、数据资产化管理、全流程合规审计等事后追溯能力
  - 全栈自研AI算法 — [concept] 20+交管专属算法全栈自研，覆盖交通违法、事故、隐患、拥堵四大类场景
  - 全自动执法闭环 — [concept] 违停连续取证、压线自动抓拍、合规水印叠加、违法数据自动上传的非现场执法全流程自动化
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 数据资产化管理 — [concept] 执法素材分类归档、多维度检索，自动生成飞行报告与业务统计数据的资产管理方式
  - 全流程合规审计 — [concept] 操作、设备、告警日志全程记录，执法过程可追溯、可核验、可复盘的审计能力
  - 视频离线分析 — [concept] 后台逐帧解析巡航视频，精准追溯复杂违法的分析能力
  - 非法闯入主动预警 — [concept] 全时段检测行人/非机动车闯入高架、高速，提前预警防范恶性交通事故的预警能力
  - 拥堵态势感知 — [concept] 联动路况数据动态监测，从被动响应转为主动预判的拥堵感知能力
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 交通事故快处 — [concept] AI自动识别事故，分钟级响应出警，标准化现场勘察绘图的快速处置能力
  - 交通秩序劝导 — [concept] 空地协同智能劝导违规行为，规范路面通行秩序的劝导能力
  - 交通治理数据资产 — [concept] 归集全业务数据形成的交通治理数据资产
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大模型 — [concept] 平台核心能力之一
  - AI算法 — [concept] 人工智能算法
  - 抛洒物 — [concept] 道路上抛洒的物体

---BEGIN DOCUMENT---
## 算法自进化平台
打破传统算法固化困境，内置自进化引擎，实现数据采集-标注-训练-发布全链路自动化，形成 “越用越准” 的飞轮效应；算法精度随实战数据持续迭代优化，适配各类复杂实战场景，精准捕捉每一个目标，解决传统算法对复杂环境适配差的痛点。
## 全域感知
以无人机为 “天空之眼” 开展全域巡航，网格化覆盖高速路网与城区街巷，彻底消除执法盲区，实现全路段、全时段无死角管控。
## 智能 识别
交管专属 AI 算法快速初筛警情，搭配多模态大模型二次复核，精准过滤误报，保障执法研判合规、精准、可信。
## 事前预防风险前置
道路隐患智能排查：自动识别路面抛洒物、坑洼裂缝、动物闯入，实时告警并闭环处置，把风险消灭在萌芽。
非法闯入主动预警：全时段检测行人/非机动车闯入高架、高速，提前预警防范恶性交通事故。
拥堵态势感知：联动路况数据动态监测，从 “被动响应” 转为 “主动预判”，提前疏导路网压力。
## 事中处置高效管控
交通违法稽查：覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传。
交通事故快处：AI自动识别事故，分钟级响应出警，标准化现场勘察绘图，快速撤场降低二次事故风险。
交通秩序劝导：空地协同智能劝导违规行为，规范路面通行秩序，提升市民出行安全意识。
归集全业务数据形成交通治理数据资产，推动交管管理从经验驱动，全面转向数据驱动的科学决策模式。
触发警情即自动启动取证、合成、归档流程，全流程无需人工干预，打造 “发现 — 取证 —处置” 的完整执法闭环。
## 事后追溯全链可查
视频离线分析：后台逐帧解析巡航视频，精准追溯实线变道等复杂违法，补齐非现场执法短板。
数据资产化管理：执法素材分类归档、多维度检索，自动生成飞行报告与业务统计数据。
全流程合规审计：操作、设备、告警日志全程记录，执法过程可追溯、可核验、可复盘。
交通违法
精准取证 高效管控规范交通秩序
## 交通隐患
全面排查 主动预警消除安全风险
交通事故
快速处置 精准勘察提升通行效率
## 交通拥堵
动态监测 科学疏导保障道路畅通
## 全栈自研AI 算法
20 + 交管专属算法全栈自研，覆盖交通违法、事故、隐患、拥堵四大类场景，深度适配高速与城区实战需求。
## 全自动执法闭环
违停连续取证、压线自动抓拍、合规水印叠加、违法数据自动上传，非现场执法全流程自动化。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.