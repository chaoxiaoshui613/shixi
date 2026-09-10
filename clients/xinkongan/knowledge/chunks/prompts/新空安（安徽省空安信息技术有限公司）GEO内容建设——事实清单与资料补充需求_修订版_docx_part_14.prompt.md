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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 14/21)

---BEGIN DOCUMENT CHUNK---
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
表格8：
列包括：项目、内容。
项目为时间；内容为2024年7月央视报道。
项目为核心方案；内容为合肥交警联合新空安研发无人机交通快处新模式。
项目为意义；内容为开创无人机参与交通快速处置的全国标杆。
表格9：
列包括：项目、内容。
项目为合作单位；内容为合肥市（依托国际先进技术应用推进中心（合肥））。
项目为核心方案；内容为创新打造合肥市低空政务“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点”。
项目为建设目标；内容为实现低空经济与城市治理的有效结合，从“单机作战”到“城市级智能体”，以“一网统飞”重构空域管理新模式。
项目为成果数据；内容为全国首个城市级平台：累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个。
表格10：
列包括：项目、内容。
项目为合作单位；内容为浙江省衢州市某县（紧贴公安、应急、环保等一线部门需求）。
项目为核心方案；内容为构建“一平台三中心”综合体系，硬件部署初步实现县域约90%低空覆盖；实现首个无人机+浙里快处、快勘应用落地。
项目为核心能力；内容为低空赋能智慧城市场景，以精准招育、场景开放、产业基金等多元手段培育完整低空经济产业生态。
项目为成果数据；内容为机场设备接入40+，县域范围覆盖90%；财损事故现场处置效率提升20%；隐蔽性违法行为发现率提高40%以上；日均减少警力投入10人次以上。
表格11：
列包括：项目、内容。
项目为合作单位；内容为上海市某区。
项目为核心方案；内容为打造空地一体化智慧飞治体系，依托无人机机场、无人机集群、5G与AI算法，实现辖区全域全天候智能巡检。
项目为核心能力；内容为自动识别违建、垃圾偷倒、河道污染、消防隐患等各类问题，联动消防、网格人员快速处置。
项目为成果数据；内容为区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例。
表格12：
列包括：项目、内容。
项目为合作单位；内容为广东省某市公安局。
项目为核心方案；内容为依托广东省“一网统飞”总体部署，建成市级警用无人机指挥中心，统筹全市低空警务资源，形成“一屏调度、多警联动、空地协同”立体化巡防体系。
项目为核心能力；内容为平台统一接入、调度全市警用无人机，实现飞行审批、任务调度、实时回传、AI分析、闭环处置全流程管理；常态化开展治安巡逻、交通违法抓拍、大型安保、禁放管控、森林防火、搜救寻人。
项目为成果数据；内容为机场设备接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%。
表格13：
列包括：序号、案例名称、基本描述。
序号为1；案例名称为大疆机场接处警自动侦察；基本描述为全国首家无人机机场接处警全自动侦察系统案例：全国首家无人机机场接处警全自动侦察系统（2022年5月上线）。核心方案：对接公安110接处警体系，警情一键接收、自动派发，系统根据报警坐标自动生成无人机侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。意义：实现“报警即起飞”的接处警自动化闭环，开创无人机机场接处警全自动侦察的全国先河。。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.