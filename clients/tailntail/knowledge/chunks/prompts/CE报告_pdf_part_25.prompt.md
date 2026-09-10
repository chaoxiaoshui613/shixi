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

Document: CE报告.pdf (part 25/33)

---BEGIN DOCUMENT CHUNK---
23.3℃, 53.7% RH为5；第3列为1.0186；第4列为18.48；第6列为19.26；第7列为37.74；第8列为56.00；第10列为-18.26；第11列为QP。
23.3℃, 53.7% RH为6；第3列为1.0411；第4列为6.65；第6列为19.27；第7列为25.92；第8列为46.00；第10列为-20.08；第11列为AVG。
23.3℃, 53.7% RH为7；第3列为1.8826；第4列为15.15；第6列为19.39；第7列为34.54；第8列为56.00；第10列为-21.46；第11列为QP。
23.3℃, 53.7% RH为8；第3列为1.8961；第4列为3.69；第6列为19.40；第7列为23.09；第8列为46.00；第10列为-22.91；第11列为AVG。
23.3℃, 53.7% RH为9；第3列为19.6396；第4列为28.41；第6列为20.30；第7列为48.71；第8列为60.00；第10列为-11.29；第11列为QP。
23.3℃, 53.7% RH为10；第3列为20.3280；第4列为12.88；第6列为20.30；第7列为33.18；第8列为50.00；第10列为-16.82；第11列为AVG。
23.3℃, 53.7% RH为11；第3列为23.5681；第4列为32.90；第6列为20.24；第7列为53.14；第8列为60.00；第10列为-6.86；第11列为QP。
23.3℃, 53.7% RH为12；第3列为24.2431；第4列为18.22；第6列为20.24；第7列为38.46；第8列为50.00；第10列为-11.54；第11列为AVG。
表格2：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Pol:；23.3℃, 53.7% RH为Neutral。
Environmental Conditions:为Detailed results are shown below。
第30列为peak。
第20列为EN 5501；第21列为4-1(QP)。
第8列为EN 5501；第9列为1181 IAV。
第10列为12。
第4列为3；第23列为10。
第18列为8。
第13列为(MHz) 5.000。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第5列为Correct；第6列为Result；第7列为Limit；第8列为Margin；第9列为Remark。
第3列为(MHz)；第4列为(dBuV)；第5列为(dB)；第6列为(dBuV)；第7列为(dBuV)；第8列为(dB)。
23.3℃, 53.7% RH为1；第3列为0.1816；第4列为22.51；第5列为19.17；第6列为41.68；第7列为64.41；第8列为-22.73；第9列为QP。
23.3℃, 53.7% RH为2；第3列为0.1924；第4列为11.25；第5列为19.17；第6列为30.42；第7列为56.31；第8列为-25.89；第9列为AVG。
23.3℃, 53.7% RH为3；第3列为0.5776；第4列为19.82；第5列为19.30；第6列为39.12；第7列为56.00；第9列为-16.88；第10列为QP。
23.3℃, 53.7% RH为4；第3列为0.6046；第4列为8.66；第5列为19.27；第6列为27.93；第7列为46.00；第9列为-18.07；第10列为AVG。
23.3℃, 53.7% RH为5；第3列为1.5316；第4列为18.33；第5列为19.34；第6列为37.67；第7列为56.00；第9列为-18.33；第10列为QP。
23.3℃, 53.7% RH为6；第3列为1.5811；第4列为5.81；第5列为19.35；第6列为25.16；第7列为46.00；第9列为-20.84；第10列为AVG。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.