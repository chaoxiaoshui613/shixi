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

Document: 陈丽讲解视频5(1).txt

---BEGIN DOCUMENT---
# 陈丽讲解视频5(1)
大家好，我是今天的讲解员陈丽。今天给大家带来的主题是数字化平台助力最干净城市建设。平台采用软硬件结合的三位一体工作模式。这一幅加水记录折线图呈现的是加水量和洒水作业里程的分析。从这张图表我们可以看见两家企业的整体加水量。下面就是每一辆车每一天的加水明细。我们可以点开任意一台车辆，查看它的洒水明细。从这张图表的浅蓝色水量波峰，我们可以看见洒水集中加水的时间段，深蓝色的里程波峰可以告诉我们洒水作业的高峰。这两条折线相吻合，呈现出正比例趋势，表明当前的洒水工作状态是正常的。那么，右边我们可以看见它只有加水曲线，但没有相对应的里程曲线。这是因为呢，洒水车完成了当日的工作任务，他加完水即返回了停车场。车辆加装探测器、传感器、摄像头实时收集一线数据，云平台实时计算产出有效内容，智慧化大屏实时呈现各项指标作业。云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段划分并及时显示车辆定位。这时，我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁道路的保洁趟数和完成情况。绿色为已完成当天额定套数，橙色为已开展作业但尚未完成额定套数，灰色的为当天尚未开展作业的路段。点击选定道路，还能查看当天作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析。智慧化环卫平台实现了对人员和车辆的调度和精细化管理，从线下转至线上，降低了人力物力和财力的浪费，实现降本增效。智慧化环卫平台在提升城市环卫管理效率的同时，也体现了对环卫工人的人文关怀。通过为环卫工人配备智能工牌等设备，提供一键SOS求救功能，确保在紧急情况下能够迅速获得援助，保障工人的人身安全。感谢大家的聆听。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.