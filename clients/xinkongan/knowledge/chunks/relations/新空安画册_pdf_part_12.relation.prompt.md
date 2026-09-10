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

Document: 新空安画册.pdf [part 12]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 工地监管 — [concept] 对工地施工进行监管的算法或功能。
  - 统一指挥调度 — [concept] 统一指挥调度是指通过指挥中心一键发起协同任务。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 指挥调度中心 — [product] 负责任务规划、空域管理等统一指挥调度的中心。
  - 应急无人机解决方案 — [product] 面向应急救援场景的无人机整体方案。
  - 红外热成像无人机 — [product] 搭载红外热成像设备的无人机，用于火源定位等。
  - 空中城管 — [product] 面向城市管理场景的无人机解决方案。
  - AI自动比对 — [concept] 利用人工智能进行自动图像比对的技术。
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 应急管理 — [concept] 行业应用场景，涵盖突发事件处置和灾害评估。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 应急救援 — [concept] 应急情况下的救援业务
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
## 指挥调度中心
负责全平台任务规划、空域管理、航迹监控、告警处置与远程控制，实现对无人机的统一指挥调度。
## 综合管控与数据中台
整合航迹、空域、任务、告警等全维度数据，支撑公安业务闭环管理；同时提供第三方系统接入能力，无缝对接接处警、GIS 平台等业务系统。
## 应急管理·空地一体救援
面向自然灾害、事故灾难等突发事件的应急救援场景，新空安提供"侦察—通信—投送—评估"全流程的应急无人机解决方案。灾害发生后，无人机可快速飞抵灾区上空，实时回传灾情影像，辅助指挥部门制定救援方案。在通信中断的情况下，无人机可搭载通信中继设备，快速恢复灾区通信网络。此外，无人机还可执行物资投送、搜救定位等任务，极大提升应急救援效率和成功率。
在消防灭火场景中，红外热成像无人机可穿透烟雾，精准定位火源位置和蔓延方向，实时监测火势发展态势，为消防指挥员制定灭火方案提供关键数据支撑。在化工泄漏等危险品事故中，无人机可替代人员进入危险区域进行侦察，确保人员安全的同时获取第一手现场信息。
## 城市管理·精细化治理助手
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。
## 高速公路·千里通途守护者
通过每隔约10公里布设机场，覆盖区域路段，由指挥端统一管理，实现无人化、自动化、智能化巡检，提升隐患识别率覆盖高速道路设施 / 路面隐患巡检、事故处置、交通流量巡检、交通违法巡查等场景，实现隐患发现、取证、处置等功能。
## 农业农村·乡村振兴空中力量
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.