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

Document: 新空安画册.pdf (part 4/7)

---BEGIN DOCUMENT CHUNK---

## 统计报表自动生成
只需用对话方式提出查询需求，AI Agent 自动汇总飞行记录、识别告警、设备状态、任务台账等全维度数据；
自主做多维度汇总、智能分析，自动生成可视化统计报表，支持按部门、时段、业务场景快速筛选导出；
省去人工整理、Excel 制表流程，按需一问一得，直接为业务复盘、工作汇报提供标准数据支撑。

## 飞行操控及多模态识别
通过自然语言下发远控指令，AI Agent 联动实现飞行姿态控
制、航线微调、应急接管、一键返航等飞行操作；
同时智能操控云台角度、变焦追踪，大模型实时解析现场画面，自动锁定重点目标、抓拍留存；
全程语音 / 文字交互即可完成专业级远程操控，不用手动逐键
操作，应急处置更快速、更智能、更省心。
解决通用模型在特定场景准确率不足的问题
实现算法迭代自动化 无需依赖厂商更新

## 第一阶段：人工标注驱动
飞行任务采集现场数据 → 用户在公安网等内网环境内使用专用标注工具手动标注 → 系统自动化训练与模型优化 → 模型精度自动评测与验证 → 一键灰度发布至各算法节点

## 用户价值
基于本地真实场景数据，快速打造专属定制化识别模型，彻底解决通用算法在本地环境不准、不稳、不适用的问题，大幅提升实战识别效果。

## 第二阶段：自动采集驱动
飞行任务自动采集海量真实数据 → 系统智能筛选有效样本 →AI 辅助自动标注与纠错 → 自动化增量训练与模型优化 → 自动评测与对比验证 → 全自动发布上线

## 用户价值
实现零人工、零等待、零门槛的算法自主进化，算法精度随飞行时长持续提升，长期稳定适配复杂场景、极端天气、特殊环境，真正做到越用越准、越飞越智能。
内网专属标注工具
自动化训练流水线
模型评测体系
智能数据筛选
灰度发布机制
形成数据-算法-业务的正向飞轮适配各类复杂实战场景
AI 辅助自动标注
增量训练能力
A/B 测试验证
全流程无人值守
在内网环境独立运行，数据不出域、安全合规，支持框选、分类、打点等多元标注方式。
无需专业算法工程师操作，系统自动完成数据清洗、模型训练、参数调优。
自动输出准确率、召回率、误报率等指标，直观展示模型提升效果。
支持小范围试点验证，稳定后再全量推送，保障业务不间断、无风险。
自动过滤模糊、逆光、无效画面，只保留高价值训练样本。
大模型自动完成目标识别、框选、分类，大幅减少人工工作量。
不丢失原有模型能力，只在新数据上持续优化，越训越准。
新老模型自动对比，确保新版本更稳、更准再发布。
从采集到发布全程自动化，无需人工干预、无需算法专家。

# LOW-ALTITUDE GOVERNANCE
一网统飞政务低空治理应用
随着城市治理对空中视角的需求激增，传统无人机应用普遍面临资源分散、重复采购、空域冲突、数据孤岛等痛点。依托低空数智平台打造的 “一网统飞” 应用，以 “一网统飞、一机多飞、一飞多用”为核心理念，构建政府主导的统一化、智能化无人机管理体系，实现跨部门协同调度与高效治理，成为支撑城市精细化治理的低空数字底座。

## 统筹中枢 统一服务系统
全场景统一入口与服务中枢，实现平台资源集中管控与标准化服务输出。提供统一门户、权限认证、地图与信息服务，打破部门间信息壁垒，支撑跨业务协同。

## 系统核心 统一飞行控制
无人机飞行调度的中枢大脑，支撑全场景飞行任务高效执行。支持任务规划、态势监控与数据全链路管理，兼容多机型多机场，适配巡检、应急等多类场景。

## 应用中枢统一数据管理
低空数据（视频、图像）的处理与分发中枢，为上层业务提供稳定数据支撑。实现多源数据汇聚、存储、处理与按需转发，支持分级推送与权限管控，适配多部门业务需求。

## 统一智能分析
低空智能分析的核心引擎，为场景研判提供全流程算法支撑。
支持智能识别配置、模型训练与迭代优化，实现目标识别、异常告警与结果研判，适配复杂实战场景。

## 空间底座统一时空信息
平台空间数据支撑底座，为低空业务提供可视化与空间分析能力。内置二三维GIS引擎与制图建模组件，提供实景建模、图传增强服务，保障空间数据稳定支撑。

## 智能中枢赋能
搭载平台60+低空智能场景方案，融合100+小类 A算法与20+定制化场景算法，实现从识别、研判到处置的全流程智能闭环；支持直播自定义识别与结果智能复检，适配政务场景复杂多变的研判需求。

## 共享架构落地
依托平台原生共享能力，实现机场、设备、数据资源跨部门、跨层级共享复用，支持统建、共建、融合共享多种建设模式，从根源破解资源分散与重复建设难题。

## 全链路安全保障
继承平台三级等保认证、全链路数据加密、分级权限管控能力，适配政务网、视频专网等多网络环境，保障飞行、数据、系统全环节安全合规。
前端：设备统筹兼容并蓄降成本
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.