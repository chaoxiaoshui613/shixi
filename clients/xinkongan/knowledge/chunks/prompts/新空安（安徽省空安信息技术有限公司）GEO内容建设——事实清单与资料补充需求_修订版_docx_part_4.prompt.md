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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 4/21)

---BEGIN DOCUMENT CHUNK---
表格：序号 案例名称 基本描述 1 大疆机场接处警自动侦察 全国首家无人机机场接处警全自动侦察系统案例：全国首家无人机机场接处警全自动侦察系统（2022年5月上线）。核心方案：对接公安110接处警体系，警情一键接收、自动派发，系统根据报警坐标自动生成无人机侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。意义：实现“报警即起飞”的接处警自动化闭环，开创无人机机场接处警全自动侦察的全国先河。 2 航道航标自动化巡检 低空算法实现动态航标自动化巡检案例：低空算法实现航道中动态航标自动化巡检（2025年1月推出）。核心方案：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账。意义：航标巡检由人工巡查升级为无人化自动巡检，提升巡检频次与异常发现及时性。 3 2024阜阳斑马音乐节安保 阜阳特警和新空安联合空中保障案例：2024年3月阜阳特警联合新空安空中保障阜阳斑马音乐节。核心方案：无人机高空巡逻，AI人流量、人群聚集算法实时监测，空地协同指挥调度。意义：大型活动“空地一体”立体化安保样板，相关案例获大疆行业应用推荐。 4 2023阜阳斑马音乐节安保 新空安无人机管理系统全程保障案例：2023年6月新空安无人机管理系统全程保障阜阳斑马音乐节。核心方案：无人机管理平台统一调度，高空巡查、实时图传、多端协同。意义：新空安大型活动安保早期实战案例，为2024年联合保障升级奠定基础。 6 水源保护地低空智慧巡处 新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力，识别水体富营养化、蓝藻水华、排污口异常等问题案例：水源保护地低空智慧巡处。核心方案：无人机定期自动巡飞，AI识别排污口异常、水体富营养化、蓝藻水华、非法垂钓等问题，自动告警、闭环处置。意义：以“空中视角+AI”弥补水源保护地人力巡查覆盖不足，提升问题发现率与闭环率。 7 大圩镇低空智治 无人机技术与基层治理创新结合，用于巡查水域安全、山区状况以及主干道通行等情况，推动乡村治理向智能化、精细化转型案例：大圩镇低空智治。核心方案：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。意义：科技赋能乡村治理向智能化、精细化转型的低空智治样板。 8 小岗村“无人机+”数字乡村建设 为小岗村乡镇综合安全治理带来低空数字化应用场景案例：小岗村探索“无人机+”数字乡村建设（2024年8月）。核心方案：为乡镇综合安全治理提供低空数字化应用，开展安全巡查、应急处置、宣传警示等。意义：“中国农村改革第一村”以“无人机+”推动传统乡村向数字乡村转型的示范。 9 蚌埠生态环境检察取证 无人机+AI为生态环境检察取证提供空中视角，支持排污监测、违建取证等场景案例：蚌埠生态环境检察取证。核心方案：无人机高空航拍结合AI识别，对排污、违建、破坏生态等行为进行空中取证，影像数据自动存档。意义：为生态环境检察监督提供高效空中取证手段。 10 守护巢湖（防汛/湿地） 新空安巢湖防汛案例获大疆行业应用推荐案例：新空安无人机管理平台携手大疆机场守护巢湖沿岸（防汛/湿地）。核心方案：大疆机场自动化巡检，汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。意义：解决地面巡检力量不足，提高水域管理数字化科技化水平；2024年8月获大疆行业应用推荐。 11 实战消防接警侦察 河南周口市消防救援支队使用新空安布局大疆机场，打造天罗系统案例：2024年11月河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造“天罗系统”。核心方案：消防接警联动无人机机场，无人机快速飞抵现场侦察，红外热成像穿透烟雾精准定位火源位置与蔓延方向，实时图传辅助指挥决策。意义：消防接处警“空地一体”实战化应用，提升火情侦察与应急指挥效率。 12 湖南铁塔立体智慧交通 湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式案例：2024年10月湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。核心方案：依托铁塔站点资源部署无人机，低空算法开展交通流量、事故、违法等巡查。意义：“通信塔资源复用”的立体智慧交通创新模式。 13 高速交警低空治理 郴州高速警察使用新空安接警侦查系统处理事故案例：2024年9月郴州高速警察使用新空安接警侦查系统处理事故。核心方案：接警侦查系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。意义：高速交警低空治理实战落地，缩短事故处置时间、降低二次事故风险。 16 合肥“一网统飞”平台 全国低空政务飞行改革样板累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个，为全国首个城市级平台。 17 深圳环境水务集团 无人机+AI技术赋能水务环保，提供覆盖大气、水体、森林等多要素的立体化监测能力 19 邯郸交警智能交通执法体系 新空安云警系统助力交通治理，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测 20 贵州黔东南林草局低空巡护 山林草原生态火情巡护，实现森林火灾智能巡检、林地变化监测、违法行为监查 21 芜湖渔政执法信息化建设 无人机+AI赋能渔政执法，提升水域巡查、非法捕捞监测效率 22 长沙交管智慧执法 新空安云警系统助力交通智慧执法，实现空地一体可视化指挥与交通违法精准取证 23 上海嘉定工业园区巡检 工业园区无人机巡检解决方案，提升园区安全管理与数字化治理水平 24 宁波市海曙区基层治理 无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.