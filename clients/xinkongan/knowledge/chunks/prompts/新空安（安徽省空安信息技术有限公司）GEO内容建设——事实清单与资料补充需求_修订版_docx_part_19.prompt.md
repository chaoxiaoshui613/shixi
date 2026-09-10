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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 19/21)

---BEGIN DOCUMENT CHUNK---
项目为核心产品；内容为“一网统飞”数字监管服务平台、“天机星”低空数字管理平台。
项目为技术特色；内容为北斗网格化时空基座，三维空域网格编码；“八个统一”管控体系。
项目为产品线；内容为20余款低空载荷、低空智慧管理平台及50余种低空算法。
项目为知识产权；内容为发明专利8项、实用新型26项、软件著作权49项。
项目为荣誉奖项；内容为日内瓦国际发明展金奖、山东省人工智能协会科学技术奖。
项目为竞争领域；内容为低空管理、安防侦测、能源巡检、应急救援。
表格21：
列包括：项目、内容。
项目为成立时间；内容为2016年。
项目为所在地；内容为浙江省杭州市临平区。
项目为核心产品；内容为低空数字化管理平台、警用无人机管控系统、公安无人机防御反制集成应用平台。
项目为业务覆盖；内容为14个省市级区域，累计交付150+项目。
项目为技术特色；内容为“平台-网络-硬件”联动；覆盖交通安全、社会治安、城市治理、生态环境、消防应急等多场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省专精特新中小企业、浙江省企业研究院、2025中国低空经济标杆企业。
项目为竞争领域；内容为警用无人机管控、政务航空、低空安全底座。
表格22：
列包括：能力类别、数值、对应产品/场景。
能力类别为无人机起飞响应；数值为30秒内起飞；对应产品/场景为新空安低空数智平台。
能力类别为抵达现场时间；数值为3分钟内；对应产品/场景为新空安低空数智平台。
能力类别为政企客户覆盖；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为用户规模；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为场景化解决方案；数值为60+；对应产品/场景为新空安低空数智平台。
能力类别为自研AI算法；数值为100+小类AI算法与20+定制化场景算法；对应产品/场景为新空安低空数智平台。
能力类别为软件著作权；数值为29项；对应产品/场景为全公司。
能力类别为大疆机场适配；数值为机场1/2/3全系列及M4系列等主流机型；对应产品/场景为新空安低空数智平台。
表格23：
列包括：序号、案例名称、建议提供的信息维度。
序号为1；案例名称为大疆机场接处警自动侦察；建议提供的信息维度为项目背景、上线时间、业务流程、成果数据。
序号为2；案例名称为航道航标自动化巡检；建议提供的信息维度为巡检对象、算法类型、效率对比。
序号为3；案例名称为2024阜阳斑马音乐节安保；建议提供的信息维度为活动规模、出动资源、安保成果。
序号为4；案例名称为水源保护地低空智慧巡处；建议提供的信息维度为保护地规模、巡查频次、问题闭环率。
序号为5；案例名称为大圩镇低空智治；建议提供的信息维度为覆盖场景、治理成效。
序号为6；案例名称为小岗村“无人机+”数字乡村建设；建议提供的信息维度为具体场景、部署规模、基层反馈。
序号为7；案例名称为蚌埠生态环境检察取证；建议提供的信息维度为取证类型、是否作为司法证据。
序号为8；案例名称为守护巢湖（防汛/湿地）；建议提供的信息维度为监测面积、监测指标、预警案例。
序号为9；案例名称为实战消防接警侦察；建议提供的信息维度为对接系统、响应时间、实战案例。
序号为10；案例名称为湖南铁塔立体智慧交通；建议提供的信息维度为合作模式、部署规模、覆盖路段。
序号为11；案例名称为高速交警低空治理；建议提供的信息维度为违法类型、查处数量、事故数据。
序号为12；案例名称为交通勘察；建议提供的信息维度为处理效率、对比传统优势。
表格25：
列包括：序号、证书名称、需要填写的字段。
序号为1；证书名称为国家高新技术企业；需要填写的字段为证书编号：GR202334002398；发证日期：2023-10-16（有效期至2026-10-16）；发证机关：安徽省科学技术厅、安徽省财政厅、国家税务总局安徽省税务局联合认定。
序号为3；证书名称为华为鲲鹏兼容性认证；需要填写的字段为证书编号：K202310H0178 认证日期：2023年10月19日。
序号为4；证书名称为通用航空企业经营许可证；需要填写的字段为发证机关：中国民用航空华东地区管理局2，022年4月获颁。
序号为5；证书名称为ISO体系认证（如有）；需要填写的字段为质量管理体系认证（ISO9001）： 标准GB/T 19001-2016/ISO9001:2015；证书编号NOA2508922；2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售。软件产品证书：皖RC-2021-0630、皖RC-2021-0631（2021-10-26颁发，有效期至2026-10-26）。
表格26：
列包括：序号、软件全称、登记号、开发完成日期。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.