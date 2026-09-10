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

Document: 新空安画册.pdf [part 10]

Known glossary terms (extract relations ONLY between these):
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 低空警务应用 — [concept] aliases=LOW-ALTITUDEPOLICING 低空警务应用是指利用低空飞行器（如无人机）进行警务活动的应用领域。
  - 空地一体立体化巡逻 — [concept] 空地一体立体化巡逻是一种结合空中和地面力量的巡逻模式。
  - 可视化接处警 — [concept] 可视化接处警是指通过无人机等设备实现可视化接警和处置的流程。
  - 交通巡逻 — [concept] 交通巡逻是指利用无人机进行交通管理相关的巡逻活动。
  - 重点区域布控 — [concept] 重点区域布控是指对特定重点区域进行常态化巡逻和防控。
  - 专题宣传 — [concept] 专题宣传是指利用无人机进行特定主题的宣传活动。
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 信息共享 — [concept] 信息共享是指将现场态势等信息在多方之间实时同步共享。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 多端设备一体化接入 — [concept] 多端设备一体化接入是指将多种设备统一接入平台并协同调度。
  - 统一指挥调度 — [concept] 统一指挥调度是指通过指挥中心一键发起协同任务。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 电子沙盘 — [concept] 电子沙盘是一种数字化的沙盘工具，用于态势展示和指挥。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 机器狗 — [product] 机器狗是一种四足机器人，用于地面侦察等任务。
  - 无人车 — [product] 无人车是一种无人驾驶的车辆。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。

---BEGIN DOCUMENT---
## LOW-ALTITUDE POLICING
低空警务应用
空地一体立体化巡逻
## 应用场景
侦查
·接警侦查 ·刑事侦查
联合行动
巡逻 监控
·重点区域和边界巡逻·禁渔执法
·立体化安保 ·应急处突
·防溺水管控 ·防偷钓
多无人机与多部门人员跨区协同行动
## 可视化接处警
接警后，无人机机场0时差响应，自动起飞前往侦察，快速定位。不惧路面拥堵，第一时间快速抵达：实时画面回传，可分享给指挥中心平台、合侦快破中心、交警指挥中心和现场侦办民警，现场无人机可打开爆闪灯以及空中喊话，震慑现场。
## 交通巡逻
搭载车流量、应急车道占用、违法停车、违规驾驶等算法，实现 事故快处快撤，违法违停取证，事故现场报告，缓解路面拥堵等 功能。
搜救 搜捕
交通管理
应急搜救 搜捕罪犯
高速巡查移动卡口
执法 取证
踏查罂粟 抓赌
·事故处理 ·路政巡查
·人/车流量统计·交通疏导
## 重点区域布控
常态化巡逻防控：通过规划好的航线，对辖区内重点区域开展巡逻，重点目标定期拍照，进行日检，时检. 
对地面巡逻车辆及人员进行巡航，实现巡逻防控全方位，构建立体巡查模式。
## 专题宣传
利用无人机移动速度快、覆盖区域广等优势，在各居民区、集市等人流较密集的区域开展反诈等专题宣传。可导入航线，实现无人机重复复飞，周期性覆盖宣传。
## 组织行动人员
灵活选配：跨区域、多小组联合行动
制定预案责任分割、划区域联合行动
## 预案制定、信息分发
快速制定行动预案/区域划分，资源布置/行动制定，人员关联
行动部署选择行动人员选择行动区域关联预案
## 态势感知
视频直播现场状况 
无人机状态 
飞机、设备、人员分布
行动指挥实时调整方案远程控制电子沙盘策略
## 信息共享、空地协同
实时同步/现场态势全员共享多通路、多终端、低延时
飞手飞行控制特勤执行行动
## 多端设备一体化接入
平台打破设备壁垒，实现无人机、机场设备、无人车、机器狗、反制设备的统一接入与协同调度，构建“空-地-网”立体化感知网络，实现全域态势的无缝覆盖。
## 统一指挥调度一键联合行动
指挥中心可一键发起空地协同任务，自动调度多类设备联动作业，实现从空中侦察到地面处置的全流程闭环，大幅提升应急响应与处置效率。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.