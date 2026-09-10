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

Document: 新空安画册.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 低空数智算法工厂 — [product] 用于生成和管理低空数智算法的工厂或平台。
  - 一网统飞服务器 — [product] 用于统一管理飞行任务的服务器。
  - 公安算法应用 — [product] 应用于公安部门的算法应用。
  - 交管算法应用 — [product] 应用于交通管理部门的算法应用。
  - 环保算法应用 — [product] 应用于环保部门的算法应用。
  - 水利算法应用 — [product] 应用于水利部门的算法应用。
  - 公安业务系统 — [product] 公安部门的业务系统。
  - 交通业务系统 — [product] 交通部门的业务系统。
  - 环保业务系统 — [product] 环保部门的业务系统。
  - 水利业务系统 — [product] 水利部门的业务系统。
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 高速异常巡查 — [concept] 对高速公路异常情况进行巡查。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 市容整治 — [concept] 对市容环境进行整治的算法或功能。
  - 秸秆焚烧 — [concept] 检测秸秆焚烧的算法或功能。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 车辆违法监测 — [concept] 监测车辆违法行为的算法或功能。
  - 道路隐患排查 — [concept] aliases=道路隐患智能排查 自动识别路面抛洒物、坑洼裂缝、动物闯入，实时告警并闭环处置的排查能力
  - 消防通道占用 — [concept] 检测消防通道被占用的算法或功能。
  - 人员聚集检测 — [concept] 检测人员聚集的算法或功能。
  - 工地监管 — [concept] 对工地施工进行监管的算法或功能。
  - 河堤养护 — [concept] 对河堤进行养护的算法或功能。
  - 防盗巡查 — [concept] 用于防盗的巡查算法或功能。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
## 智能
构建感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合，实现复杂场景自主响应。 
支持任务动态调度与路径优化，可根据现场情况自动调整执行策略，提升任务效率与精准度。 
提供场景化决策辅助，将识别结果转化为可落地的处置建议，助力一线快速判断与行动。
## 共享
打造清晰的资源共享体系，让机场、设备等资源在多部门、多层级间按需流转，实现价值最大化。 
适配多样化建设模式，无论是集中统筹还是多方共建，都能实现资源高效复用，避免重复投入。 
推动数据成果跨场景复用，一次采集的数据可支撑多类业务需求。
## 安全
构建覆盖系统、数据、飞行的全维度安全防护体系，从架构到业务流程，均满足政务场景合规要求。 
实现权限与数据精细化管控，不同主体的使用边界清晰，数据流转全程可追溯、可审计。 
兼顾飞行合规与数据安全，既保障空域内规范执行，也为敏感信息提供可靠防护支撑。
## 易用
以一线业务场景为核心设计操作流程，贴合用户习惯，降低学习使用成本，可快速上手。 
支持功能灵活组合与配置，用户可根据自身业务需求搭建专属工作流，避免冗余功能干扰。 
简化任务执行全流程操作，从触发到成果输出实现轻量化处理，让系统真正服务于业务效率提升。
## 一网多用
基于新空安低空数智平台，提供符合各政府部门低空飞行业务场景的服务和应用，整合各部门的优势资源，实现多种政务服务的整合与共享，提供跨部门、跨层级的综合性服务，打破信息孤岛，实现跨部门的信息互联互通。
公安部门
交通部门
环保部门
公安算法应用
水利部门
一网统飞服务器
公安业务系统
交管算法应用
低空数智算法工厂
环保算法应用
水利算法应用
交通业务系统
智能化多元应用场景
环保业务系统
水利业务系统
## 一飞多用
当多场景需求集中在一个区域时，在单次飞行任务航线中划分不同场景任务航段，根据需求，在不同航段设置相应航点动作，配置不同AI算法，提升设备使用效能。
一次飞行，多项需求数据全采，各取所需
车流量监测
高速异常巡查
应急车道占用
市容整治
秸秆焚烧
森林防火
车辆违法监测
道路隐患排查
消防通道占用
人员聚集检测
工地监管
河堤养护
防盗巡查
防溺水巡查
河道污染巡查
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.