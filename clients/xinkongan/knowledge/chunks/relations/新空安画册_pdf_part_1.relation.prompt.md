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

Document: 新空安画册.pdf [part 1]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 合肥空天产业链 — [concept] 合肥市空天产业相关的产业链，公司为核心企业。
  - 无人机平台大数据采集 — [concept] 公司业务方向，指对无人机平台产生的大数据进行采集。
  - 信息提取 — [concept] 公司业务方向，指从数据中提取有用信息。
  - 智能决策 — [concept] 公司业务方向，指基于数据做出智能决策。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 磐石系统 — [product] aliases=磐石 公司2021年发布的三大核心系统之一。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 通用航空经营资质 — [concept] 从事通用航空业务所需的资质。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 等保三级 — [concept] 信息安全等级保护三级认证。
  - 华为鲲鹏兼容性认证 — [concept] aliases=华为鲲鹏兼容认证 华为针对其鲲鹏处理器平台的产品兼容性认证
  - 智飞融合管理系统 — [product] 公司上线的管理系统。
  - 民用无人驾驶航空器运营合格证 — [concept] aliases=无人驾驶航空器运营合格证 中国民用航空局颁发的证书，允许运营民用无人驾驶航空器。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 第三代低空数智平台 — [product] 公司迭代的第三代平台。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 联合行动系统 — [product] 风云系统升级后的功能，支持多部门多设备跨区域联合行动。
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
## 目录 CONTENTS
当城市治理从地面延伸至低空 
当警务执法从被动响应转向主动防控 
当一次飞行即可服务多个部门 
低空经济已来 
未来正在发生
01
ABOUT US关于我们
02
PRODUCT TECHNOLOGY产品技术
03
SCENARIO CASES场景案例
## 公司简介
安徽省空安信息技术有限公司于2021年创立于科创名城合肥。作为大疆官方生态合作伙伴、合肥空天产业链核心企业，公司聚焦无人机行业应用的信息化、智能化赛道，是一家专注于无人机平台大数据采集、信息提取及智能决策的国家高新技术企业。
大疆生态合作伙伴DJI Ecosystem Partner
## 发展历程
新空安 2021 年正式成立，同年发布风云、雷电、磐石三大核心系统；2022 年入局大疆生态，取得通用航空经营资质，落地全国首家无人机机场接处警全自动侦察系统，完成多部门联合行动系统升级。
2023 年公司通过等保三级、华为鲲鹏兼容认证、国家级高新技术企业认定，适配大疆机场2并上线智飞融合管理系统，业务拓展至林业巡检、大型活动安保等场景。
2024 年公司拿下无人驾驶航空器运营合格证，入选合肥低空经济重点企业，持续迭代低空智能识别算法，覆盖交通、城管、林业、应急等多领域，落地全国多地政企项目，多次获央视及大疆官方案例推荐，团队专家成为长三角低空经济智库。
2025 年发展再提速，持续适配大疆全系无人机硬件、迭代第三代低空数智平台与新空安云警系统，丰富高速巡检、应急安防等自研算法；牵头打造合肥 “空中之翼”、全国首个无人机+高速管理示范场景，上线全国标杆 “一网统飞” 低空政务平台，受邀亮相世界无人机大会、警博会等行业盛会，迎来国家发改委等众多机构考察交流，全面深耕低空经济政务、交通、警务、应急多领域落地应用。
 
 月 
产品入选安徽低空经济领 
域重点创新成果
## 企业使命善用空中科技共筑公共安全
我们将无人机、人工智能、物联网与空域管理技术深度融合，构建空地一体的智慧治理神经中枢，让每一次飞行都产生价值，让每一份数据都赋能决策。
## 企业愿景低空数智 服务百业
打造中国领先的低空数智平台服务商，推动政务飞行从"部门割据"走向"一网统管"，从"单点应用"迈向"多元共享"，让低空经济真正成为新质生产力的重要引擎。
企业价值观
以奋斗者为本
共创客户价值
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.