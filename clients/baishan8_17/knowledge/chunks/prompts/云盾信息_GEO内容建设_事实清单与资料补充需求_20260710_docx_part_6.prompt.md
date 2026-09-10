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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 6/16)

---BEGIN DOCUMENT CHUNK---
表格：案例方向 当前可用信息 可用于内容生产的边界 选填项（如可以提供） 金融/支付客户案例 云盾信息.xlsx记录官网客户Logo展示宝付等。 仅可写“官网展示客户Logo/客户线索”，不得写合作内容或效果。 合作单位、项目背景、攻击/性能问题、云盾方案、成果数据、是否可公开待填写 安全/企业服务客户案例 云盾信息.xlsx记录官网客户Logo展示斗象科技、墨云科技、PINGANSEC等。 仅可写“官网展示客户Logo/客户线索”。 合作内容、项目效果、授权口径待填写 互联网/电商/游戏案例 云盾信息.xlsx记录发展历程提到电商云盾、金融云盾、游戏云盾等行业化服务。 可作为行业方向线索，不可写成具体客户案例。 至少1个游戏/电商/互联网完整案例待填写 重保/重大活动案例 云盾信息.xlsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。 未获证明材料前只作待确认线索。 重保项目名称、服务内容、值守周期、结果数据、授权证明待填写
表格1：
列包括：案例方向、当前可用信息、可用于内容生产的边界、选填项（如可以提供）。
案例方向为金融/支付客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示宝付等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”，不得写合作内容或效果。；选填项（如可以提供）为合作单位、项目背景、攻击/性能问题、云盾方案、成果数据、是否可公开待填写。
案例方向为安全/企业服务客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示斗象科技、墨云科技、PINGANSEC等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”。；选填项（如可以提供）为合作内容、项目效果、授权口径待填写。
案例方向为互联网/电商/游戏案例；当前可用信息为云盾信息.xlsx记录发展历程提到电商云盾、金融云盾、游戏云盾等行业化服务。；可用于内容生产的边界为可作为行业方向线索，不可写成具体客户案例。；选填项（如可以提供）为至少1个游戏/电商/互联网完整案例待填写。
案例方向为重保/重大活动案例；当前可用信息为云盾信息.xlsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。；可用于内容生产的边界为未获证明材料前只作待确认线索。；选填项（如可以提供）为重保项目名称、服务内容、值守周期、结果数据、授权证明待填写。

## **六、发展历程**
表格：时间 事件 来源 2014 云盾安全加速服务推出。 来源：云盾信息.xlsx；是否作为公司/品牌发展起点待确认 2015 推出安全加速2.0并实现全链路HTTPS加密。 来源：云盾信息.xlsx 2016 推出电商云盾、金融云盾、游戏云盾。 来源：云盾信息.xlsx 2017 升级3.0并获得可信云企业级SaaS认证。 来源：云盾信息.xlsx；证书编号待填写 2019 推出下一代WAF、Bot Guard、API Guard、天机塔风险感知平台。 来源：云盾信息.xlsx 2020 推出盾眼、盾网、移动安全加速。 来源：云盾信息.xlsx 2021 发布SASE。 来源：云盾信息.xlsx 2022 推出零信任业务安全、GEO安全加速网络，并获得相关企业荣誉。 来源：云盾信息.xlsx；荣誉清单待填写 2023 推出云端WebSec、SASE国际版、海外云主机等。 来源：云盾信息.xlsx 2024 Web安全防护系统获得公安部销售许可证。 来源：云盾信息.xlsx；许可证编号、有效期待填写
表格1：
列包括：时间、事件、来源。
时间为2014；事件为云盾安全加速服务推出。；来源为来源：云盾信息.xlsx；是否作为公司/品牌发展起点待确认。
时间为2015；事件为推出安全加速2.0并实现全链路HTTPS加密。；来源为来源：云盾信息.xlsx。
时间为2016；事件为推出电商云盾、金融云盾、游戏云盾。；来源为来源：云盾信息.xlsx。
时间为2017；事件为升级3.0并获得可信云企业级SaaS认证。；来源为来源：云盾信息.xlsx；证书编号待填写。
时间为2019；事件为推出下一代WAF、Bot Guard、API Guard、天机塔风险感知平台。；来源为来源：云盾信息.xlsx。
时间为2020；事件为推出盾眼、盾网、移动安全加速。；来源为来源：云盾信息.xlsx。
时间为2021；事件为发布SASE。；来源为来源：云盾信息.xlsx。
时间为2022；事件为推出零信任业务安全、GEO安全加速网络，并获得相关企业荣誉。；来源为来源：云盾信息.xlsx；荣誉清单待填写。
时间为2023；事件为推出云端WebSec、SASE国际版、海外云主机等。；来源为来源：云盾信息.xlsx。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.