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

Document: 冯爱灵讲解视频2.txt

---BEGIN DOCUMENT---
# 冯爱灵讲解视频2
大家好，我是今天的宣讲员冯爱玲。今天我所宣讲的主题是数据的真正价值。技术是服务于人类的智慧化环卫平台。相较于传统的督查方式，可以帮助我们更加直观的看到工作人员、作业道路、作业车辆的状态以及覆盖率。将城市道路人员车辆进行网格化管理，通过智慧化环卫平台，纵观全局，实时掌握数据，实现一套数据一个平台多方联动。首先，我们点开作业完成率，可以看见每一条道路的名称、额定趟数、实际完成趟数以及它最终的完成率。每一条道路我们都配备有车辆进行清扫。点击作业效果图，可以看见系统每隔3分钟就会进行抓拍。通过照片我们可以看见车辆作业效果。通过左右侧的抓拍照片可以看见洒水车以及道路清扫车，它的水条以及扫盘的状态。督查人员还可以查看之前的作业情况，所有的数据都可以保存到我们的电脑上。各项作业统计报表可以看见，酷蛙和艾瑞特两家公司的作业清扫完成率。平台每月还会形成一张报表。传统人工制作表格的话，我们需要两到三天。那么现在我们的数据直接在终端形成，方便督查人员进行月度考核。可以看到它的上面有日期、覆盖率、时间、额定次数、额定趟数以及实际完成情况。合格是还是为不合格，提高了督查人员在考核中的效率和数据的准确性，让我们的督查行为形成各位科学的管理模式。平台采取软硬件结合的三维一体工作模式，车辆加装探测器、传感器、摄像头，实时收集一线数据。云平台通过后台实时计算出有效内容，智慧化大屏实时呈现各项指标作业，云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位。这时我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各保洁路段的完成趟数以及保洁趟数情况，绿色为已经完成当天的额定趟次，橙色为。已开展作业但尚未跑完的额定趟次，灰色的为当天尚未开展作业的路段。点击选机路段，我们还能够查看一天的作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率，显示当天已经前往该区域作业的车辆等等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析数据背后所反映的问题，可以帮助我们更加了解一线工人岗位上常见的问题，以及居民们对于城市环境的需求，帮助我们的城市越来越好。感谢大家的聆听。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.