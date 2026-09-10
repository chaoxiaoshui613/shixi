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

Document: CE报告.pdf (part 26/33)

---BEGIN DOCUMENT CHUNK---
23.3℃, 53.7% RH为7；第3列为6.4681；第4列为8.69；第5列为19.56；第6列为28.25；第7列为60.00；第9列为-31.75；第10列为QP。
23.3℃, 53.7% RH为8；第3列为6.5896；第4列为-4.41；第5列为19.56；第6列为15.15；第7列为50.00；第9列为-34.85；第10列为AVG。
23.3℃, 53.7% RH为9；第3列为20.4181；第4列为30.07；第5列为20.30；第6列为50.37；第7列为60.00；第9列为-9.63；第10列为QP。
23.3℃, 53.7% RH为10；第3列为21.1831；第4列为13.61；第5列为20.29；第6列为33.90；第7列为50.00；第9列为-16.10；第10列为AVG。
23.3℃, 53.7% RH为11；第3列为24.5716；第4列为33.82；第5列为20.24；第6列为54.06；第7列为60.00；第8列为-5.94；第9列为QP。
23.3℃, 53.7% RH为12；第3列为25.1926；第4列为19.52；第5列为20.22；第6列为39.74；第7列为50.00；第8列为-10.26；第9列为AVG。
表格3：
列包括：Environmental Conditions:、23.3℃, 53.7% RH。
Environmental Conditions:为Test Voltage:；23.3℃, 53.7% RH为DC。
Environmental Conditions:为Test Model:；23.3℃, 53.7% RH为P9-K-1。
Environmental Conditions:为Test Mode:；23.3℃, 53.7% RH为Mode 1。
Environmental Conditions:为Test Engineer:；23.3℃, 53.7% RH为kelly chen。
Environmental Conditions:为Detailed results are shown below。
第11列为EN5501；第12列为4-1 Clamp(QP)。
第3列为EN55014；第4列为-1 Clamp(AVG)。
第7列为5X。
第3列为NA。
第3列为WN；第5列为ANome；第12列为12。
第3列为57.00 84.00 111.00 138.00 (MHz)。
23.3℃, 53.7% RH为No.；第3列为Frequency；第4列为Reading；第5列为Correct；第6列为Result；第7列为Limit；第8列为Margin；第9列为Remark。
第3列为(MHz)；第4列为(dBpW)；第5列为(dB)；第6列为(dBpW)；第7列为(dBpW)；第8列为(dB)。
23.3℃, 53.7% RH为1；第3列为46.9200；第4列为4.18；第5列为10.84；第6列为15.02；第7列为45.63；第8列为-30.61；第9列为QP。
23.3℃, 53.7% RH为2；第3列为49.2000；第4列为-8.24；第5列为10.88；第6列为2.64；第7列为35.71；第8列为-33.07；第9列为AVG。
23.3℃, 53.7% RH为3；第3列为94.6800；第4列为18.35；第5列为11.45；第6列为29.80；第7列为47.40；第8列为-17.60；第9列为QP。
23.3℃, 53.7% RH为4；第3列为95.8800；第4列为2.13；第5列为11.40；第6列为13.53；第7列为37.44；第8列为-23.91；第9列为AVG。
23.3℃, 53.7% RH为5；第3列为135.7200；第4列为12.59；第5列为11.99；第6列为24.58；第7列为48.92；第8列为-24.34；第9列为QP。
23.3℃, 53.7% RH为6；第3列为139.0800；第4列为-3.31；第5列为11.92；第6列为8.61；第7列为39.04；第8列为-30.43；第9列为AVG。
23.3℃, 53.7% RH为7；第3列为168.1200；第4列为4.55；第5列为11.92；第6列为16.47；第7列为50.12；第8列为-33.65；第9列为QP。
23.3℃, 53.7% RH为8；第3列为169.9800；第4列为-7.27；第5列为11.90；第6列为4.63；第7列为40.18；第8列为-35.55；第9列为AVG。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.