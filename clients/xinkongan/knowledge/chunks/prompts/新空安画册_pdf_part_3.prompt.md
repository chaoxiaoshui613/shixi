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

Document: 新空安画册.pdf (part 3/7)

---BEGIN DOCUMENT CHUNK---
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

## 国标级事故勘察
符合GA/T49-2019 道路交通事故现场绘图标准，自动生成勘察图，比例尺误差＜10cm，证据规范有效。
智能指挥调度
支持航线自主绘制 / 自动生成，警情秒级下发、人机协同处置，数据大屏实时可视化管控全局。

## 全链路数据打通
无缝对接交管集指平台，数据实时同步，支持本地私有化部署，全面适配国产化系统要求。

## AI Agent Assistant
AI Agent 依托大模型自然语言交互能力，面向低空全业务场景打造智能专属助手。无需复杂手动操作，通过对话式指令，即可自主完成航线任务调度、算法匹配分析、数据报表统计、远程飞行操控、操作流程指引等全链路自动化工作，把繁琐操作交给 AI 代理，大幅降低使用门槛，提升低空业务作业效率。

## 算法自进化平台
打破传统算法固化困境，内置自进化引擎，实现数据采集-标注-训练-发布全链路自动化，形成 “越用越准” 的飞轮效应；算法精度随实战数据持续迭代优化，适配各类复杂实战场景，精准捕捉每一个目标，解决传统算法对复杂环境适配差的痛点。

## Algorithm Self-Evolution
传统低空 AI 算法普遍存在 “出厂即固化” 的痛点：部署后无法适配本地复杂场景，准确率随环境变化持续下降，且依赖厂商定期更新模型，迭代周期长、响应慢。新空安创新打造算法自进化平台，内置全流程自动化闭环能力，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，让目标检测算法在实战中持续学习、自主优化，形成越用越准、越飞越稳的长效飞轮效应，彻底打破算法固化瓶颈，全面适配公安、城管、交通、应急等各类复杂低空实战场景。

## 任务与算法智能联动
依托语言交互下达指令，AI Agent 自动理解业务需求，自主规划航线、创建任务、智能排期下发；
同时根据场景自动匹配加载对应 AI 识别算法，无需人工手动选配，实现 “一句话发任务、自动配算法、多场景分析”；
全程自主监控任务进度，异常自动感知、及时提醒，全程无人值守也能稳妥落地。

## 功能操作智能指引
以问答形式，提供全场景操作教学、流程指引、功能答疑；用户有任何操作疑问，直接向 AI Agent 提问，即可获得步骤式精准引导，覆盖任务创建、设备调度、远程操控、数据查看等全部流程；
新手无需学习繁杂菜单，随问随教、即学即用，大幅降低系统上手和培训成本。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.