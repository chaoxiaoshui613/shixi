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

Document: 新空安画册.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - GIS引擎 — [concept] aliases=二三维GIS引擎 地理信息系统引擎，用于空间分析
  - 智能中枢 — [concept] 赋能平台，提供智能场景方案和算法
  - 共享架构 — [concept] 实现资源跨部门共享复用的架构
  - 全链路安全保障 — [concept] 保障飞行、数据、系统全环节安全的能力
  - 三级等保认证 — [concept] 国家信息安全等级保护三级认证
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 低空业务服务器群 — [concept] 低空业务服务器群是用于低空业务的服务器集群。
  - 多部门子系统 — [concept] 多部门子系统是指多个部门的子系统。
  - 分级权限 — [concept] 分级权限是指按级别划分的访问权限。
  - 数据隔离 — [concept] 数据隔离是指将不同数据隔离开来，保证安全。
  - 政务低空治理模式 — [concept] 政务低空治理模式是指政务领域的低空治理模式。
  - 政务网 — [concept] 网络环境类型
  - 视频专网 — [concept] 网络环境类型
  - AI算法 — [concept] 人工智能算法

---BEGIN DOCUMENT---
## 空间底座统一时空信息
平台空间数据支撑底座，为低空业务提供可视化与空间分析能力。内置二三维GIS引擎与制图建模组件，提供实景建模、图传增强服务，保障空间数据稳定支撑。
## 智能中枢赋能
搭载平台60+低空智能场景方案，融合100+小类 A算法与20+定制化场景算法，实现从识别、研判到处置的全流程智能闭环；支持直播自定义识别与结果智能复检，适配政务场景复杂多变的研判需求。
## 共享架构落地
依托平台原生共享能力，实现机场、设备、数据资源跨部门、跨层级共享复用，支持统建、共建、融合共享多种建设模式，从根源破解资源分散与重复建设难题。
## 全链路安全保障
继承平台三级等保认证、全链路数据加密、分级权限管控能力，适配政务网、视频专网等多网络环境，保障飞行、数据、系统全环节安全合规。
前端：设备统筹兼容并蓄降成本
依托平台强大的设备兼容能力，实现主流设备统筹部署，支持多型号无人机与机巢无缝接入；可复用派出所、电网充电站等现有具备网络条件的点位，无需大规模新建基建，大幅降低设备采购与部署成本，快速形成全域覆盖能力。
## 中端：分层服务按需适配集约用
针对不同部门的业务需求，依托平台的调度与共享能力，打造三类适配服务模式，实现资源按需流转，最大化提升使用效率，依托平台的数据沉淀与共享能力，即保留业务自主性与快速响应能力，支持跨部门联合任务、远程操控，大幅降低人力成本，快速支撑业务分析与报告输出。
后端：数据统合多网结合保安全
依托平台的多网络适配与数据安全能力，打通政务外网、视频专网、系统内网等多网络环境，构建 “低空业务服务器群+多部门子系统” 的一体化架构。实现交通、特警、城管等各委办局子系统的数据互通，构建分级权限与数据隔离机制，实现数据 “谁用归谁、安全可控”，打破信息壁垒，推动跨部门协作效率提升。
## 优化财政绩效
通过资源共享与复用，避免重复采购与低效运维，实现降本增效，显著提升财政资金使用效率。
## 推动制度改革
构建标准化制度体系，形成可复制、可推广的政务低空治理模式，为全国低空政务应用提供标杆范本
## 带动产业发展
依托平台数据沉淀，带动无人机、AI算法、实景三维数据等上下游产业协同发展，培育低空经济新生态。
## 升级城市治理
以低空视角赋能多领域治理，实现问题早发现、早处置，推动治理模式向精细化、智能化转型。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.