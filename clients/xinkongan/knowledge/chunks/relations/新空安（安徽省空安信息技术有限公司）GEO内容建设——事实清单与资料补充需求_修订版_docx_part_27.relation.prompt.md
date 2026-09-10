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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 27]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 分级权限 — [concept] 分级权限是指按级别划分的访问权限。
  - 数据隔离 — [concept] 数据隔离是指将不同数据隔离开来，保证安全。
  - 电子沙盘 — [concept] 电子沙盘是一种数字化的沙盘工具，用于态势展示和指挥。
  - GNSS诱骗 — [concept] aliases=GNSS欺骗 一种通过伪造卫星信号干扰无人机导航的反制技术。
  - 定向打击 — [concept] 针对特定目标进行精确反制的处置模式。
  - 宽频打击 — [concept] 在指定频段范围内进行干扰的反制模式。
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 视频专网 — [concept] 网络环境类型
  - 公安警务 — [concept] 行业应用场景，涵盖治安巡逻、接警侦查、联合抓捕、大型活动安保。
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 应急管理 — [concept] 行业应用场景，涵盖突发事件处置和灾害评估。
  - 水利水务 — [concept] 行业应用场景，涵盖河道巡查、水利监测、堤坝监测。
  - 生态环保 — [concept] 行业应用场景，涵盖排污监测和空气质量检测。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 林业巡护 — [concept] 行业应用场景，涵盖森林防火和资源巡查。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - 接处警系统 — [concept] 用于接收和处理警情的系统
  - 无人机侦察航线 — [concept] 无人机执行侦察任务时规划的飞行航线
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：置-存证全链路可视化防控体系；技术亮点为多厂商多类型设备统一接入、统一管控；支持白名单自动放行、黑名单分级响应、定向打击/宽频打击/GNSS诱骗等多种处置模式。
表格5：
列包括：行业领域、核心场景、技术支撑。
行业领域为一网统飞（政务低空治理）；核心场景为政府主导的统一化、智能化无人机管理体系；跨部门政务飞行统一建设、统一调度，“化零为整、一网管控”；一网多用、一机多用、一飞多用、多元共享；城市精细化治理低空数字底座；技术支撑为统一服务/统一智能分析/统一飞行控制/统一时空信息/统一数据管理五大系统；适配政务外网、视频专网、系统内网多网络环境，分级权限与数据隔离；60+低空智能场景方案、100+小类AI算法与30+定制化场景算法。
行业领域为公安警务；核心场景为治安巡逻、接警侦查、联合抓捕、大型活动安保；技术支撑为高空视角、红外热成像、AI人员识别。
行业领域为交通管理；核心场景为违法巡查、事故勘查、拥堵监测、高速公路巡检；技术支撑为AI违停识别、动态目标追踪、车速检测。
行业领域为消防救援；核心场景为火情侦察、应急指挥；技术支撑为热成像、自动航线、实时图传。
行业领域为应急管理；核心场景为突发事件处置、灾害评估；技术支撑为快速响应、三维建模。
行业领域为水利水务；核心场景为河道巡查、水利监测、堤坝监测；技术支撑为定期巡检、数据上报。
行业领域为生态环保；核心场景为排污监测、空气质量检测；技术支撑为多光谱感知、数据自动上报。
行业领域为城市管理；核心场景为违建巡查、市容监控；技术支撑为自动识别、取证存档。
行业领域为林业巡护；核心场景为森林防火、资源巡查；技术支撑为烟雾识别、火点检测。
表格6：
列包括：项目、内容。
项目为合作单位；内容为杭州市萧山区。
项目为核心方案；内容为引入大疆机场和新空安无人机管理平台。
项目为建设目标；内容为探索城市管理新方式，跨多职能部门综合联动。
项目为核心能力；内容为融合接处警系统，自动根据报警坐标生成无人机侦察航线，一键起飞，利用空中优势快速展开现场侦察，给指挥中心和地面人员同步现场画面，快速展开部署预案，空地多部门协同。
表格7：
列包括：项目、内容。
项目为合作单位；内容为伊春森工带岭林业局。
项目为部署规模；内容为9台大疆机场及新空安智能巡检平台。
项目为核心能力；内容为无人机空中隐蔽侦查；锁定目标制作抓捕预案；电子沙盘现场态势实时变化、科学动态指挥；预案调整实时下发；多端实时呈现与共享。
项目为价值主张；内容为助力行动协同高效，筑起空中护林长城。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.