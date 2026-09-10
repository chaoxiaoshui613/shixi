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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 33]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 磐石系统 — [product] aliases=磐石 公司2021年发布的三大核心系统之一。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 民用无人驾驶航空器运营合格证 — [concept] aliases=无人驾驶航空器运营合格证 中国民用航空局颁发的证书，允许运营民用无人驾驶航空器。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 联合行动系统 — [product] 风云系统升级后的功能，支持多部门多设备跨区域联合行动。
  - 大疆机场智能巡检·智飞系统 — [product] 新空安推出的针对大疆机场的智能巡检和智飞系统。
  - 大疆机场远程控制功能 — [product] 新空安全网首发的功能，用于远程控制大疆机场。
  - 网络安全等级保护三级认证 — [concept] 中国网络安全等级保护体系中的三级认证，表明系统安全能力。
  - 大疆运载机FC30 — [product] aliases=FC30 大疆的运载无人机型号，新空安发布其吊载大疆机场2的执飞教程。
  - 人流量算法 — [concept] 新空安新增的算法，用于检测人流量。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。

---BEGIN DOCUMENT---
（文档开头）
上文：园区安全管理与数字化治理水平。
序号为24；案例名称为宁波市海曙区基层治理；基本描述为无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行。
表格14：
列包括：时间、事件。
时间为2021年。
时间为2021年2月；事件为安徽省空安信息技术有限公司正式成立。
时间为2021年3月；事件为新空安平台「风云」、「雷电」、「磐石」三大系统发布。
时间为2021年9月；事件为加入大疆生态企业，成为首批测试平台。
时间为2022年。
时间为2022年3月；事件为《智能巡查取证系统》全国上线。
时间为2022年4月；事件为获民航局颁发《通用航空企业经营许可证》。
时间为2022年5月；事件为全国首家无人机机场接处警全自动侦察系统上线。
时间为2022年9月；事件为新空安风云系统全新升级——多部门多设备跨区域“联合行动系统”。
时间为2022年11月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年。
时间为2023年1月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年4月；事件为全网首发大疆机场远程控制功能。
时间为2023年4月；事件为获得华为鲲鹏920互相兼容认证。
时间为2023年5月；事件为获得网络安全等级保护三级认证。
时间为2023年6月；事件为伊春森工带岭林业局启用9台大疆机场及新空安智能巡检平台。
时间为2023年6月；事件为斑马音乐节保障。
时间为2023年9月；事件为新空安无人机管理系统全新改版，三大模块融合无人机应用场景。
时间为2023年9月；事件为融合系统上线。
时间为2023年10月；事件为公司乔迁至高新区天智路27号独栋小楼。
时间为2023年10月；事件为新空安成为国家级高新技术企业。
时间为2023年10月；事件为大疆机场2发布，新空安系统已适配。
时间为2023年11月；事件为参加“警校无人机教科研建设与发展论坛”，展示多场景解决方案。
时间为2023年12月；事件为深圳市无人机协会会长杨金才到访新空安。
时间为2023年12月；事件为获得民用无人驾驶航空器运营合格证。
时间为2024年。
时间为2024年1月；事件为合肥市发改委一行领导调研新空安，将新空安作为重点服务对象。
时间为2024年1月；事件为全网首发大疆运载机FC30吊载大疆机场2执飞教程。
时间为2024年2月；事件为新增人流量算法。
时间为2024年3月；事件为太和县联合新空安开辟智慧城市管理新模式。
时间为2024年3月；事件为阜阳启用首台无人机机场，以智慧化建设赋能城市管理。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.