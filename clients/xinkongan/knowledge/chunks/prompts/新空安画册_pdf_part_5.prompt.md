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

Document: 新空安画册.pdf (part 5/7)

---BEGIN DOCUMENT CHUNK---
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

## LOW-ALTITUDE POLICING
低空警务应用
空地一体立体化巡逻

## 应用场景
侦查
·接警侦查 ·刑事侦查
联合行动
巡逻 监控
·重点区域和边界巡逻·禁渔执法
·立体化安保 ·应急处突
·防溺水管控 ·防偷钓
多无人机与多部门人员跨区协同行动

## 可视化接处警
接警后，无人机机场0时差响应，自动起飞前往侦察，快速定位。不惧路面拥堵，第一时间快速抵达：实时画面回传，可分享给指挥中心平台、合侦快破中心、交警指挥中心和现场侦办民警，现场无人机可打开爆闪灯以及空中喊话，震慑现场。

## 交通巡逻
搭载车流量、应急车道占用、违法停车、违规驾驶等算法，实现 事故快处快撤，违法违停取证，事故现场报告，缓解路面拥堵等 功能。
搜救 搜捕
交通管理
应急搜救 搜捕罪犯
高速巡查移动卡口
执法 取证
踏查罂粟 抓赌
·事故处理 ·路政巡查
·人/车流量统计·交通疏导

## 重点区域布控
常态化巡逻防控：通过规划好的航线，对辖区内重点区域开展巡逻，重点目标定期拍照，进行日检，时检. 
对地面巡逻车辆及人员进行巡航，实现巡逻防控全方位，构建立体巡查模式。

## 专题宣传
利用无人机移动速度快、覆盖区域广等优势，在各居民区、集市等人流较密集的区域开展反诈等专题宣传。可导入航线，实现无人机重复复飞，周期性覆盖宣传。

## 组织行动人员
灵活选配：跨区域、多小组联合行动
制定预案责任分割、划区域联合行动

## 预案制定、信息分发
快速制定行动预案/区域划分，资源布置/行动制定，人员关联
行动部署选择行动人员选择行动区域关联预案

## 态势感知
视频直播现场状况 
无人机状态 
飞机、设备、人员分布
行动指挥实时调整方案远程控制电子沙盘策略

## 信息共享、空地协同
实时同步/现场态势全员共享多通路、多终端、低延时
飞手飞行控制特勤执行行动

## 多端设备一体化接入
平台打破设备壁垒，实现无人机、机场设备、无人车、机器狗、反制设备的统一接入与协同调度，构建“空-地-网”立体化感知网络，实现全域态势的无缝覆盖。

## 统一指挥调度一键联合行动
指挥中心可一键发起空地协同任务，自动调度多类设备联动作业，实现从空中侦察到地面处置的全流程闭环，大幅提升应急响应与处置效率。

## 空地态势一张图指挥可视化
所有设备的实时画面、位置、状态统一汇聚至指挥大屏，叠加 AI 分析结果，实现 “一屏统管、一键指挥”，辅助快速研判与决策。

## 设备联动互补处置效能倍增
无人机负责高空大范围侦察，无人车、机器狗负责近距离抵近取证，反制设备按需启动处置，形成“发现-研判-处置”的完整作战链条。

## 飞行作业+反制监测一体化解决方案
构建探测 - 识别 - 评估 - 处置 - 存证全链路可视化防控体系，实现从目标发现到闭环处置的全流程管控，形成可追溯、可审计的低空安全能力底座。不只是反制设备，而是嵌入指挥体系的低空安全闭环能力。

## 设备列表与地图可视化
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。

## 警情一键创建
侦测到飞手即可一键创建警情，快速联动处置流程，实现从发现到响应的无缝衔接。

## 全流程证据固化
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.