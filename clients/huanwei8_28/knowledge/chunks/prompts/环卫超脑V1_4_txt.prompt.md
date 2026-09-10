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

Document: 环卫超脑V1.4.txt

---BEGIN DOCUMENT---
# 环卫超脑V1.4
人工智能将为环卫带来什么？垃圾正在不断侵蚀人类的生存空间。中国年产生活垃圾2.6亿吨，造成损失超500亿，中国环卫产业升级迫在眉睫。随着中国经济不断高速发展，城市消费日益活跃，城市环境压力与日俱增，环卫工作面临巨大挑战。每一个清晨、每一个角落、每一份付出、每一次坚持，都蕴藏着环卫人的信念与执着，中国环卫正向现代化不断迈进，环卫超导走在中国智慧环卫的前端与环卫产业。一同感知人工智能的力量环卫超脑。中国智慧环卫人工智能引领者会同中科院、中科大、安大、上海交大等互联网大数据AI超脑专家，基于城市各种环卫作业场景建立算法模型，运用人工智能尖端技术，极大提升环卫监管的准确性、高效性，大幅降低环卫智慧化成本。让各地环卫监管全面升级成为可能。城市环卫管理更智慧、更简单，环卫超脑及时掌握环卫工人作业情况，实时核查路面清扫、洒水作业质量。居民可以通过环卫超脑提交环卫问题，还可以为环卫工评分点赞。环卫超脑生成5星排名，奖励优秀环卫工人环卫超脑。江浙区生活垃圾分类数据与垃圾运输进行算法同步，实现垃圾转运、分类运输、分类处理，推动落实垃圾减量化、资源化、无害化。环卫超脑运用超级AI算法，垃圾桶不装传感器，人工智能学习3周即可实时掌握全域垃圾桶收运状态。环卫超脑打造人工智能、空间信息、物联网、云存储、图像识别、行为AI等多维技术矩阵，精确识别垃圾混装、跨区作业、偷拉偷盗、低效务工、沿途漏洒等各种违规作业情况。在环卫超脑AI协助下，环卫管理可以做到更多，不用执法，累死累活并行，处理事故更快不用亡羊补牢，事前预警始终快人一步更好不用。人工查轨迹，自动证据链报告更贴心更省，不用高投入，低成本，见效快，政府更省钱，科技赋能，助力环卫产业提速增效，智能高效、精准务实，这就是未来的中国智慧环卫，环卫超脑，中国智慧环卫人工智能引领者。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.