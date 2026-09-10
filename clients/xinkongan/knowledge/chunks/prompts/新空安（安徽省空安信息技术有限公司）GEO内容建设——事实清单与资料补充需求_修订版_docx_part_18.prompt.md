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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 18/21)

---BEGIN DOCUMENT CHUNK---
序号为9；证书/资质名称为安徽创新馆参展证书；备注为2024年11月获得。
序号为11；证书/资质名称为产品方案在2024安全应急解决方案TOP50中排行第6名；备注为2024年德本智库评选安全应急解决方案TOP50，行业级荣誉。
序号为12；证书/资质名称为产品应用场景获公安部与工信部联合颁发的公安领域机器人典型应用前10名；备注为国家级荣誉；公安部、工信部2024年4月联合开展公安领域机器人典型应用场景遴选。
序号为13；证书/资质名称为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）；备注为2026年4月入选，省级荣誉；“新空安低空数智平台+交管垂直方案”为交警行业应用唯一入选。
序号为14；证书/资质名称为质量管理体系认证（ISO9001）；备注为证书编号NOA2508922，依据GB/T 19001-2016/ISO9001:2015，2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售；。
序号为15；证书/资质名称为软件产品证书（2项）；备注为皖RC-2021-0630、皖RC-2021-0631，2021-10-26颁发。
序号为16；证书/资质名称为3A级信用企业认证、华为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证。
表格16：
列包括：序号、算法名称、类别。
序号为1；算法名称为车辆检测；类别为交通道路类。
序号为2；算法名称为红外车辆检测。
序号为3；算法名称为车流量检测。
序号为4；算法名称为工程车辆检测。
序号为5；算法名称为车速异常检测。
序号为6；算法名称为高速应急车道占用检测。
序号为7；算法名称为高速抛洒物检测。
序号为8；算法名称为高速路面缺陷检测。
序号为9；算法名称为高速非机动车检测。
序号为10；算法名称为电瓶车安全检测。
序号为11；算法名称为车牌识别检测。
序号为12；算法名称为车辆压线检测。
序号为13；算法名称为车辆违停检测。
序号为14；算法名称为高速施工安全检测。
序号为15；算法名称为流动摊位检测。
序号为16；算法名称为事故监测。
序号为17；算法名称为红外事故监测。
序号为18；算法名称为人员检测；类别为公共安全类。
序号为19；算法名称为红外人员检测。
序号为20；算法名称为游泳检测。
序号为21；算法名称为钓鱼检测。
序号为22；算法名称为人流量检测。
序号为23；算法名称为人群聚集检测。
序号为24；算法名称为人脸检测。
序号为25；算法名称为烟火检测；类别为综合治理类。
序号为26；算法名称为河道漂浮物检测。
序号为27；算法名称为垃圾检测。
序号为28；算法名称为工地安全帽检测。
序号为29；算法名称为违建检测。
序号为30；算法名称为船只检测。
序号为31；算法名称为牛羊检测。
表格17：
列包括：项目、内容。
项目为成立时间；内容为2020年8月4日。
项目为所在地；内容为浙江省衢州市。
项目为核心产品；内容为“综合飞一次”应用。
项目为技术特色；内容为无人机影像智能分析、智能飞行。
项目为落地规模；内容为浙江地区54台无人机机巢；79个应用场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业。
项目为竞争领域；内容为城市管理、基层治理无人机巡检。
表格18：
列包括：项目、内容。
项目为产品起步；内容为2016年。
项目为所在地；内容为南京。
项目为核心产品；内容为大翼风筝线无人机管理系统、大翼飞驳空地协同系统、KiteAware无人机感知系统。
项目为技术特色；内容为低空监视、无人机管理、侦测设备；融合无线电探测、频谱感知、雷达与光电多源技术。
项目为研发实力；内容为超60名技术人员，19项软著、3项国内发明专利、1项美国发明专利、18项实用新型。
项目为资质荣誉；内容为南京市低空智联网工程研究中心、高新技术企业、双软企业。
项目为竞争领域；内容为低空安防、无人机管控、侦测反制。
表格19：
列包括：项目、内容。
项目为所在地；内容为浙江省杭州市余杭区。
项目为法定代表人；内容为石乔木。
项目为核心产品；内容为“旌旗”全球态势感知系统、“牍术”无人装备指控引擎、“望楼”智能哨兵防御系统、“谛听”智能情报研判工具。
项目为技术特色；内容为全域异构无人装备接入与统一调度；基于大模型与智能体技术。
项目为融资情况；内容为累计融资额超过两亿元。
项目为资质荣誉；内容为浙江省“种子独角兽”企业。
项目为合作伙伴；内容为与景嘉微合作共建“人工智能+国防”能力体系。
项目为竞争领域；内容为低空安防、无人机管控、态势感知、智能指控。
表格20：
列包括：项目、内容。
项目为所在地；内容为山东济南。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.