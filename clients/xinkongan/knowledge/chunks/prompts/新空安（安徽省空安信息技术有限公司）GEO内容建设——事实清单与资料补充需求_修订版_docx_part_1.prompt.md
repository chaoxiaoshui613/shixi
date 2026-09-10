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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 1/21)

---BEGIN DOCUMENT CHUNK---
（文档开头）
**新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求**
• **第一部分**：基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）。
• **第二部分**：为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。
**第一部分：已整理事实清单（您核对后，我方可直接用于内容生产）**
**一、企业基础信息**
表格：项目 内容 公司全称 安徽省空安信息技术有限公司 品牌简称 新空安 / NEW AIRSAFETY 法定代表人 李磊 成立时间 2021年2月25日 注册资本 500万元人民币 实缴资本 243万元人民币 公司类型 其他有限责任公司 股东构成 安徽福海电子（60%）、安徽万物数联（40%） 注册地址 合肥市高新区望江西路535号云掌大厦8楼8005室 运营地址 安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼 品牌创立时间 2021年10月 品牌口号 善用空中科技，共筑公共安全 品牌愿景 低空数智，服务百业 企业使命 善用空中科技，共筑公共安全 核心理念 智能·共享·安全 核心架构 警政融合，一网统飞 官方电话 技术咨询：19155120970；商务合作：19965413893 官网 www.xinkongan.cn
**企业描述**（可用于品牌介绍）：
安徽省空安信息技术有限公司于2021年2月创立于科创名城合肥。作为大疆官方生态合作伙伴、合肥空天产业链核心企业，公司聚焦无人机行业应用的信息化、智能化赛道，是一家专注于无人机平台大数据采集、信息提取及智能决策的国家高新技术企业。公司以“低空数智，服务百业”为愿景，秉承“善用空中科技，共筑公共安全”的企业使命。依托服务全国320+政企客户的实战经验，公司构建了从硬件适配、平台搭建到实战培训的全周期服务体系，在视频结构化分析、全栈自研AI目标识别等关键技术上稳居行业领先水平，深耕大安防、大交通核心赛道。
**二、核心产品体系**
**2.1 GEO核心产品索引**
表格：产品类别 GEO核心产品 内容定位关键词 低空数智平台 新空安低空数智平台 警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享 交管垂直系统 新空安云警系统 交通违法稽查、事故处置、隐患排查、拥堵监测、高速与城区交管 AI算法能力 算法自进化平台 内网运行、数据不出域、自动训练、越用越准、适配公安/城管/交通/应急等复杂场景 智能助手 AI Agent低空智能助手 自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成
**2.2 新空安低空数智平台（旗舰产品）**
作为全新第三代低空数智系统，新空安低空数智平台以“警政融合，一网统飞”为核心架构，全面覆盖公安、交通、消防、应急、林业、水利、环保、城管等多行业无人机应用场景，实现“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式。平台构建AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖。
**核心能力**：
• 空间智能飞控+实时算法+大模型深度融合
• 支持统建、共建、融合共享，实现真正的多元共享
• 全栈自主研发，数据安全可控，权限隔离机制完善
• 自研多种AI算法，小目标准确识别，自动告警、自动统计
• 超低延时视频回传、一张图指挥调度、信息实时分享、全流程数据治理
• 支持SaaS即开即用与私有化部署两种模式
平台同时支持SaaS即开即用与私有化部署两种模式，具备设备全兼容能力，适配政务网、视频专网、互联网等多网络环境；提供空间智能（飞控+实时算法+大模型深度融合）、智能对接接处警平台、智能匹配最优机场、智能处置助手等能力；构建起感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合。
覆盖规模：60+场景化解决方案，服务全国320+政企客户，100+小类AI算法与20+定制化场景算法，支持SaaS即开即用与私有化部署两种模式。
**2.3 三大核心产品系统**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.