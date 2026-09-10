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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 17/21)

---BEGIN DOCUMENT CHUNK---
时间为2024年8月；事件为新空安为小岗村乡镇综合安全治理带来低空数字化应用场景。
时间为2024年9月；事件为惠州市发展和改革局调研新空安。
时间为2024年9月；事件为新空安无人机管理平台融合反制设备，一套系统融合“矛”与“盾”。
时间为2024年9月；事件为铜川市耀州区林业局使用新空安无人机管理系统实现林场全覆盖常态化巡查。
时间为2024年9月；事件为新增低空安全帽巡查算法。
时间为2024年9月；事件为新空安无人机管理平台在大型安保活动的案例获得大疆行业应用推荐。
时间为2024年9月；事件为新增航点喊话功能。
时间为2024年9月；事件为郴州高速警察使用新空安接警侦查系统处理事故。
时间为2024年10月；事件为新增低空水体物检测算法。
时间为2024年10月；事件为新增低空违建对比检测算法。
时间为2024年10月；事件为新增地面垃圾检测算法。
时间为2024年10月；事件为湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。
时间为2024年11月；事件为河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造天罗系统。
时间为2024年11月；事件为新空安创新成果亮相安徽创新馆，荣获2024参展证书。
时间为2024年12月；事件为平度市城市开发集团有限公司调研新空安。
时间为2024年12月；事件为联合创始人 黄超超、顾正海 荣任长三角低空经济专家智库专业领域专家。
时间为2025年。
时间为2025年1月；事件为适配大疆首台具有机载算力无人机M4系列，发布自研算法。
时间为2025年1月；事件为增加挖掘机算法。
时间为2025年1月；事件为推出航道航标自动化巡检。
时间为2025年2月；事件为新空安适配大疆机场3。
时间为2025年3月；事件为推出交通执法、事故绘制应用场景功能。
时间为2025年3月；事件为参加大疆新品推介会，并发布行业应用解决方案主题演讲。
时间为2025年3月；事件为新增河道漂浮物检测算法、流动摊贩检测算法、垃圾检测算法、落水人员检测算法。
时间为2025年4月；事件为合肥交警联合新空安打造“空中之翼”。
时间为2025年4月；事件为新增低空算法：高速应急车道、抛洒物、锥桶等检测。
时间为2025年5月；事件为全国首家创新高速公路巡处分离的机群协同应用方案。
时间为2025年5月；事件为新增机载算法：水体异常、烟火。
时间为2025年5月；事件为新空安受邀参展2025警博会，并在大疆展台上发表主题演讲。
时间为2025年5月；事件为参展2025世界无人机大会，在警用创新、县域低空应用的专项论坛上获得嘉宾肯定。
时间为2025年6月；事件为推出第三代低空数智平台。
时间为2025年7月；事件为北京航空航天大学济南干部班一行考察公司。
时间为2025年8月；事件为湖南交管总队一行探访新空安。
时间为2025年8月；事件为合肥上线“一网统飞”平台，打造全国低空政务飞行改革样板。
时间为2025年9月；事件为进行中国电信低空经济生态合作伙伴战略签约。
时间为2025年10月；事件为新空安亮相道路交通安全论坛。
时间为2025年11月；事件为推出交通警务无人机应用“新空安云警系统”。
时间为2025年11月；事件为国家发改委中宏创新研究部考察。
时间为2025年12月；事件为继4月“空中之翼”探索后，与合肥交警在全国率先打造“无人机+高速管理”示范场景。
时间为2026年。
时间为2026年2月；事件为两项发明专利：基于无人机的高速公路智能巡检及异常状态处理方法、一种基于无人机协同交通安全智能化引导方法。
时间为2026年4月；事件为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）。
时间为2026年4月；事件为携“云警系统+大疆机场”空地一体化交管执法方案亮相南京第十六届交博会。
时间为2026年5月；事件为“新空安云警系统”软件著作权。
表格15：
列包括：序号、证书/资质名称、备注。
序号为1；证书/资质名称为国家级高新技术企业；备注为2023年10月获得。
序号为2；证书/资质名称为网络安全等级保护三级认证；备注为2023年5月获得。
序号为3；证书/资质名称为华为鲲鹏920互相兼容认证；备注为2023年4月获得。
序号为4；证书/资质名称为民用无人驾驶航空器运营合格证；备注为2023年12月获得。
序号为5；证书/资质名称为通用航空企业经营许可证；备注为2022年4月获得。
序号为6；证书/资质名称为合肥市低空经济产业重点企业；备注为2024年5月入选。
序号为7；证书/资质名称为大疆官方生态合作伙伴；备注为2021年9月加入。
序号为8；证书/资质名称为软件著作权；备注为累计29项。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.