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

Document: 简述&里程碑&故事.xlsx

---BEGIN DOCUMENT---
（文档开头）
表格：创始人背景简述 
创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。 
团队里程碑事件 
2018.9.19 起点标记（公司成立/首款产品启动）
— 首款产品：称重喂食碗
2019.8.8 1.0代饮水机
2020.4.12 GMV破50万
2021.9.1 第2条产线投产
2022.1.12 海外大客户首单签约
2022.8.10 全球爆款储粮桶研发成功
2023.1 取得高新技术企业认定至今
2023.10.30 月产能破10万 
研发团队故事 
为了解决噪音、操作简化等需求，三个部件打手板次数多达40次 
素洁饮水机初期用户体验并非最佳，交期在即，为了将产品完善好，创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。
表格1：
列包括：创始人背景简述、创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。。
创始人背景简述为团队里程碑事件；创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。为2018.9.19 起点标记（公司成立/首款产品启动）
— 首款产品：称重喂食碗
2019.8.8 1.0代饮水机
2020.4.12 GMV破50万
2021.9.1 第2条产线投产
2022.1.12 海外大客户首单签约
2022.8.10 全球爆款储粮桶研发成功
2023.1 取得高新技术企业认定至今
2023.10.30 月产能破10万。
创始人背景简述为研发团队故事；创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。为为了解决噪音、操作简化等需求，三个部件打手板次数多达40次。
创始人背景简述为素洁饮水机初期用户体验并非最佳，交期在即，为了将产品完善好，创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.