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

Document: 许倩讲解视频3.txt

---BEGIN DOCUMENT---
# 许倩讲解视频3
大家好，我是讲解员许倩，今天我为大家带来的主题是数字化平台助力最干净城市建设。我区结合数字技术打造智慧平台，助力环卫监管，为最干净城市赋能。接下来由我具体介绍该平台，平台采用软硬件结合的三位一体工作模式，车辆加装探测器，传感器，摄像头实时收集一线数据，云平台后台实时计算产出有效内容，智慧化大屏实时呈现各项指标，作业云图模块就是这种工作模式的集中体现。点击车辆围栏，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位，这时我去南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁路段保洁趟数和完成情况。绿色为已完成当天额定趟次，橙色为已开展作业但未跑完额定趟次。灰色的为当天尚未开展作业的路段，点击选定道路还能查看当天作业详情。通过道路具体情况具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能对症下药，通过各项细分模块进行分析。我们可以通过实时分析了解人、车等环卫资源的投入情况，可以看到繁昌共46辆车，目前已出动了41辆。下面的卡片可以明确的看到各家公司的车型及他们的出勤数量、出勤率可以选择同一企业各类型车辆进行出车分析，也可以选择同一车型对南北片。进行出车对比，在详情里可以筛选某一公司，可以看到上班时间和工作里程，同时下载留存。点击车辆卡片，可以看到单个车辆出勤天数、闲置天数及作业总里程。下面两个报表可以看到车辆在不同时间段的行驶里程，以及洒水车加水量与作业里程的对比。智慧化平台通过自动化和智能化的方式可以大大提高我们的工作效率。通过数据分析，平台可以精准掌握各区域的垃圾产生量、清扫频次等，为管理部门提供科学依据，实现环卫工作的精细化管理。这有助于提升环卫的服务质量，感谢大家的聆听。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.