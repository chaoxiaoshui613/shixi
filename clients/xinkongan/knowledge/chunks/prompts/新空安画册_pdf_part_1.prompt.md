You are a domain-adaptive, deterministic terminology extractor for a knowledge-graph entity pool.

Goal:
Build a stable, reusable vocabulary for later fact and relation extraction.
Prefer precision and repeatability over coverage. When uncertain, skip the candidate
from the term list, but do not erase the underlying fact from the source document.

Domain adaptation:
Infer the document's domain from the document itself.
The examples below describe structural patterns, not a fixed vocabulary or whitelist.
Do not import terminology, assumptions, or parent concepts from another domain.

Core rule:
A term MUST be a reusable noun phrase, named entity, acronym, product or service name,
protocol, standard, certification, model, method, metric label, or domain concept that
appears explicitly in the document.
Use the literal source span or a shorter literal noun head from the same span.
Do NOT paraphrase, summarize, generalize, or invent a term that is not written there.
Do NOT extract a term if you cannot point to an exact source span.

## What to extract
- Named entities: organizations, companies, products, places, projects, standards,
  certifications, models, methods, protocols, or other explicitly named objects.
- Stable domain concepts: reusable noun phrases, modules, capabilities, technologies,
  processes, materials, diseases, legal concepts, financial instruments, or similar
  domain vocabulary when the document clearly treats them as concepts.
- Metric LABELS and indicator names, without their specific values.
- Acronyms and aliases that are explicitly used in the document.

## Hard rejects for the term list
- Full sentences, clauses, slogans, claims, or outcome descriptions.
- A generic verb or adjective by itself.
- A phrase whose main meaning is an action, result, coverage, scale, duration, price,
  percentage, count, date, or other factual value.
- A joined example list containing /, 、, commas, semicolons, |, or ending with 等.
  Never return the joined list as one term.
- An item taken only from a scenario/example list, unless the document independently
  defines, labels, repeats, or relates that item as a reusable concept.
- Treat "A及B", "A和B", and "A与B" as joined examples when they are only combining
  two concepts, not naming one stable reusable object.
- A parent concept inferred by the model when the parent phrase is not literal.
- Contact labels and explicit contact endpoints may become terms with category
  "contact". Keep the original label/value wording when it appears in the source.
- Awards, honors, event/news labels, article titles, guide/whitepaper/report titles,
  slogans, and marketing copy should not become terms unless the document is actually
  defining that item as a reusable domain object.
- Compound marketing labels joined by "and/with/plus" wording should be skipped when
  they are only grouping examples rather than naming one stable concept.

## Fact and evidence rule
Facts are not discarded. Keep factual claims for the facts/observation stage.
For example, a phrase like "覆盖200+国家和地区" or "提升某指标至80%以上"
belongs to evidence or an observation, not to the entity name.
If a stable metric label appears literally, extract the label as term and keep the
value, qualifier, and wording in plain/evidence.
If no stable label appears, do not invent one merely to represent the value claim.
Coverage claims, KPI targets, awards/honors, article/report titles, and promotional
phrases belong in facts or observations, not entity names. Contact labels and
contact endpoints are allowed entity exceptions.

## Numeric-name rule
Do not reject a term only because it contains digits.
Keep digits when they are part of an explicitly named product, model, version,
standard, protocol, classification, or other stable name.
Reject digits when they express a measurement, amount, range, date, duration, coverage,
scale, or performance claim. Use the surrounding words and source span to distinguish
the two cases.

## Granularity and naming rules
- Prefer the shortest unambiguous literal noun phrase from the source span.
- Do not remove a modifier if that would change the concept's identity or scope.
  Keep the shortest literal form that still names the same reusable thing.
  Remove only a generic functional wrapper such as "提供", "支持", or "用于" when
  the remaining noun phrase appears literally in the same span.
- If Chinese and English/acronym forms both appear, output one canonical term and put
  the other forms in variants.
- If multiple spellings, transliterations, or brand variants refer to the same object,
  output one canonical term and place the rest in variants.
- If parent and subtype both appear literally, keep the more specific term.
  Keep the parent only when it has its own independent definition or relation.
- Do not output multiple wording variants as separate terms just to increase coverage.

## Output rules
- Output at most 30 high-value terms per document chunk.
- 30 is a hard maximum, not a target. Return fewer terms when fewer candidates
  meet every rule; never fill the quota with weak or borderline candidates.
- Each term needs a concise plain-language explanation in Chinese.
- category must be one of: acronym | concept | product | jargon | contact
- variants must be an array of aliases or alternative names; [] if none.
- source_span must be the exact short document text that proves the term exists.
  It must contain the canonical term or one of its explicit variants literally.
- Return ONLY valid JSON, no markdown fences, no commentary.

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...], "source_span": "..."}]}

---

Document: 新空安画册.pdf (part 1/7)

---BEGIN DOCUMENT CHUNK---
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

## 资质认证
软件著作权
质量体系、安全等级
软件产品证书
合作共建
统信、海光、鲲鹏、麒麟技术认证
大数据企业认证

# CORPORATE HONORS
企业荣誉
产品方案在大疆生态官网行业生态目录中
位列首位
产品方案在 2024 安全应急解决方案TOP50 中排行
第 6名
获安徽低空经济领域重点创新成果交警行业应用
唯一入选
产品应用场景荣获公安部与工信部联合颁发的公安领域机器人典型应用
前 10 名

## 02 产品技术PRODUCT TECHNOLOGY
一网多用 一机多用一飞多用 多元共享
低空警务一张图 一屏管全部多部门联勤联动 协调同空域作业
模块化功能组件 全流程线上化AI算法仓库 30+标准化算法

## 安全可信化
接警安全设置 飞行安全检测国产化适配 私有化本地部署

## 运维生态化
市场化服务体系 “1+N”运维网络政府购买服务 数据增值分成模式

## 新空安低空数智平台
Low-Altitude Digital Intelligence Platform
公司自主研发第三代“新空安低空数智平台”，建设AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，可实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖，为多领域解决方案落地提供核心技术载体，构建起完善的无人机行业应用生态系统。
研发团队潜心高质量行业大数据的获取、传输、处理及应用，擅长多场景、多环境、多视角、多目标的图像与视频处理技术，专攻特定目标的发现、检测和识别，为客户低空业务提供核心技术赋能。

## 低空智能场景化解决方案
空间智能：飞控+实时算法+大模型深度融合一飞多用：高效利用设备资源多元共享：支持统建、共建、融合共享

## 应急接警快速抵达
智能对接：可以自动对接接处警平台智能匹配：智能匹配最优机场，快速到达智能处置：针对现场情况提供智能处置助手

## 软硬组合一站式服务体系
设备全兼容，支持多部署模式与多网络环境一站式运维服务，远程诊断、升级、保养全流程保障全域态势一屏统管，飞行、设备、任务可视化管控

## 二、三维建模标注
快速生成二维影像 / 三维实景模型，还原真实场景模型上直接标注目标、测量数据，结果自动存档多期模型叠加对比，直观呈现变化，辅助研判

## 智能
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.