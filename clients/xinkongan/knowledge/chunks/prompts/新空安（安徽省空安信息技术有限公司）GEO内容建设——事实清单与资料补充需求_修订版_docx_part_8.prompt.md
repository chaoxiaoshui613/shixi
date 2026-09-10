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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 8/21)

---BEGIN DOCUMENT CHUNK---
表格：项目 内容 所在地 山东济南 核心产品 “一网统飞”数字监管服务平台、“天机星”低空数字管理平台 技术特色 北斗网格化时空基座，三维空域网格编码；“八个统一”管控体系 产品线 20余款低空载荷、低空智慧管理平台及50余种低空算法 知识产权 发明专利8项、实用新型26项、软件著作权49项 荣誉奖项 日内瓦国际发明展金奖、山东省人工智能协会科学技术奖 竞争领域 低空管理、安防侦测、能源巡检、应急救援
**8.5 中汇通航（杭州中汇通航航空科技有限公司）**
表格：项目 内容 成立时间 2016年 所在地 浙江省杭州市临平区 核心产品 低空数字化管理平台、警用无人机管控系统、公安无人机防御反制集成应用平台 业务覆盖 14个省市级区域，累计交付150+项目 技术特色 “平台-网络-硬件”联动；覆盖交通安全、社会治安、城市治理、生态环境、消防应急等多场景 资质荣誉 国家高新技术企业、浙江省专精特新中小企业、浙江省企业研究院、2025中国低空经济标杆企业 竞争领域 警用无人机管控、政务航空、低空安全底座
**九、关键性能与能力锚点**
*以下数据可直接用于技术长文中的性能对比和实力佐证。*
表格：能力类别 数值 对应产品/场景 无人机起飞响应 30秒内起飞 新空安低空数智平台 抵达现场时间 3分钟内 新空安低空数智平台 政企客户覆盖 320+政企客户 新空安低空数智平台 用户规模 320+政企客户 新空安低空数智平台 场景化解决方案 60+ 新空安低空数智平台 自研AI算法 100+小类AI算法与20+定制化场景算法 新空安低空数智平台 软件著作权 29项 全公司 大疆机场适配 机场1/2/3全系列及M4系列等主流机型 新空安低空数智平台
**第二部分：需要您补充的文字资料**
**一、案例详细文字（★★★）**
**1.1 以下案例在官网为视频形式，请提供文字描述**
表格：序号 案例名称 建议提供的信息维度 1 大疆机场接处警自动侦察 项目背景、上线时间、业务流程、成果数据 2 航道航标自动化巡检 巡检对象、算法类型、效率对比 3 2024阜阳斑马音乐节安保 活动规模、出动资源、安保成果 4 水源保护地低空智慧巡处 保护地规模、巡查频次、问题闭环率 5 大圩镇低空智治 覆盖场景、治理成效 6 小岗村“无人机+”数字乡村建设 具体场景、部署规模、基层反馈 7 蚌埠生态环境检察取证 取证类型、是否作为司法证据 8 守护巢湖（防汛/湿地） 监测面积、监测指标、预警案例 9 实战消防接警侦察 对接系统、响应时间、实战案例 10 湖南铁塔立体智慧交通 合作模式、部署规模、覆盖路段 11 高速交警低空治理 违法类型、查处数量、事故数据 12 交通勘察 处理效率、对比传统优势
**项目名称：大疆机场接处警自动侦察
合作单位：消防119接处警体系
项目背景/痛点：传统接处警依赖警力到场，指挥中心难以第一时间掌握现场态势，响应慢、取证难。
解决方案概述：全国首家无人机机场接处警全自动侦察系统：消防警情一键接收、自动派发，系统根据报警坐标自动生成侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。
成果与数据：2022年5月全国首家上线，实现“报警即起飞”的接处警自动化闭环；30秒内起飞、3分钟内抵达现场。**
**项目名称：航道航标自动化巡检
合作单位：芜湖长江航道处
项目背景/痛点：航道航标依靠人工船巡，频次低、成本高，航标漂移、损坏等异常发现滞后。
解决方案概述：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账，数据自动归档、问题闭环管理。
成果与数据：2025年1月推出，航标巡检由人工巡查升级为无人化自动巡检。**
**项目名称：2024阜阳斑马音乐节安保
合作单位：阜阳特警
项目背景/痛点：大型音乐节人流密集、场地开阔，地面安保视野有限，难以实时掌握全场态势。
解决方案概述：阜阳特警与新空安联合空中保障，无人机高空巡逻，AI人流量、人群聚集算法实时监测预警，空地协同指挥调度。
成果与数据：2024年3月圆满完成保障任务；新空安大型安保活动案例获大疆行业应用推荐。**
**项目名称：大圩镇低空智治
合作单位：合肥市包河区大圩镇项目背景/痛点：乡镇治理人手少、辖区要素杂，水域、山区、主干道巡查难以兼顾。
解决方案概述：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。
成果与数据：科技赋能乡村治理向智能化、精细化转型，形成低空智治样板。**
**项目名称：小岗村“无人机+”数字乡村建设
合作单位：凤阳县小岗村
项目背景/痛点：乡村安全治理数字化水平低，巡查、应急处置手段有限。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.