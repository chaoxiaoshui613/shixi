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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 16/21)

---BEGIN DOCUMENT CHUNK---
序号为17；案例名称为深圳环境水务集团；基本描述为无人机+AI技术赋能水务环保，提供覆盖大气、水体、森林等多要素的立体化监测能力。
序号为19；案例名称为邯郸交警智能交通执法体系；基本描述为新空安云警系统助力交通治理，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测。
序号为20；案例名称为贵州黔东南林草局低空巡护；基本描述为山林草原生态火情巡护，实现森林火灾智能巡检、林地变化监测、违法行为监查。
序号为21；案例名称为芜湖渔政执法信息化建设；基本描述为无人机+AI赋能渔政执法，提升水域巡查、非法捕捞监测效率。
序号为22；案例名称为长沙交管智慧执法；基本描述为新空安云警系统助力交通智慧执法，实现空地一体可视化指挥与交通违法精准取证。
序号为23；案例名称为上海嘉定工业园区巡检；基本描述为工业园区无人机巡检解决方案，提升园区安全管理与数字化治理水平。
序号为24；案例名称为宁波市海曙区基层治理；基本描述为无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行。
表格14：
列包括：时间、事件。
时间为2021年。
时间为2021年2月；事件为安徽省空安信息技术有限公司正式成立。
时间为2021年3月；事件为新空安平台「风云」、「雷电」、「磐石」三大系统发布。
时间为2021年9月；事件为加入大疆生态企业，成为首批测试平台。
时间为2022年。
时间为2022年3月；事件为《智能巡查取证系统》全国上线。
时间为2022年4月；事件为获民航局颁发《通用航空企业经营许可证》。
时间为2022年5月；事件为全国首家无人机机场接处警全自动侦察系统上线。
时间为2022年9月；事件为新空安风云系统全新升级——多部门多设备跨区域“联合行动系统”。
时间为2022年11月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年。
时间为2023年1月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年4月；事件为全网首发大疆机场远程控制功能。
时间为2023年4月；事件为获得华为鲲鹏920互相兼容认证。
时间为2023年5月；事件为获得网络安全等级保护三级认证。
时间为2023年6月；事件为伊春森工带岭林业局启用9台大疆机场及新空安智能巡检平台。
时间为2023年6月；事件为斑马音乐节保障。
时间为2023年9月；事件为新空安无人机管理系统全新改版，三大模块融合无人机应用场景。
时间为2023年9月；事件为融合系统上线。
时间为2023年10月；事件为公司乔迁至高新区天智路27号独栋小楼。
时间为2023年10月；事件为新空安成为国家级高新技术企业。
时间为2023年10月；事件为大疆机场2发布，新空安系统已适配。
时间为2023年11月；事件为参加“警校无人机教科研建设与发展论坛”，展示多场景解决方案。
时间为2023年12月；事件为深圳市无人机协会会长杨金才到访新空安。
时间为2023年12月；事件为获得民用无人驾驶航空器运营合格证。
时间为2024年。
时间为2024年1月；事件为合肥市发改委一行领导调研新空安，将新空安作为重点服务对象。
时间为2024年1月；事件为全网首发大疆运载机FC30吊载大疆机场2执飞教程。
时间为2024年2月；事件为新增人流量算法。
时间为2024年3月；事件为太和县联合新空安开辟智慧城市管理新模式。
时间为2024年3月；事件为阜阳启用首台无人机机场，以智慧化建设赋能城市管理。
时间为2024年3月；事件为阜阳特警和新空安联合空中保障2024阜阳斑马音乐节。
时间为2024年3月；事件为汉中油菜花节保障。
时间为2024年4月；事件为新增低空车流量算法。
时间为2024年5月；事件为入选合肥市低空经济产业重点企业。
时间为2024年5月；事件为参展2024第八届世界无人机大会暨国际低空经济与无人系统博览会。
时间为2024年5月；事件为新增低空牛羊识别算法。
时间为2024年6月；事件为长春市各部局调研团考察新空安。
时间为2024年6月；事件为新增低空算法：车速检测。
时间为2024年6月；事件为新空安在政务综合飞行中的案例获得大疆行业应用推荐。
时间为2024年7月；事件为央视报道合肥交警和新空安研发的无人机交通快处新模式。
时间为2024年7月；事件为吴江经济技术开发区调研新空安低空应用场景。
时间为2024年7月；事件为新增交通事故检测算法。
时间为2024年7月；事件为合肥市应急协会“道路桥梁灾害预警研讨”在新空安成功举行。
时间为2024年8月；事件为新增低空人群聚集算法。
时间为2024年8月；事件为新增低空船舶识别算法。
时间为2024年8月；事件为新空安的巢湖防汛案例获得大疆行业应用推荐。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.