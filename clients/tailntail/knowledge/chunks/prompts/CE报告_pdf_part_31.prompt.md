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

Document: CE报告.pdf (part 31/33)

---BEGIN DOCUMENT CHUNK---
Electrostatic Discharge Test Results为Front；第3列为ė；第6列为X；第9列为ė；第13列为A B。
Electrostatic Discharge Test Results为Back；第3列为ć；第6列为X；第9列为X；第14列为A B。
Electrostatic Discharge Test Results为Left；第3列为ė；第6列为X；第9列为X；第14列为□；第15列为A B。
Electrostatic Discharge Test Results为Right；第3列为ć；第9列为č；第14列为A B。
表格3：
列包括：Electrical Fast Transient/Burst Test Results。
Electrical Fast Transient/Burst Test Results为Standard；第2列为IEC 61000-4-4 EN 61000-4-4。
Electrical Fast Transient/Burst Test Results为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Electrical Fast Transient/Burst Test Results为EUT；第2列为smart pet feeder；第3列为Temperature；第4列为22.9℃。
Electrical Fast Transient/Burst Test Results为M/N；第2列为P9-K-1；第3列为Humidity；第4列为53.8%。
Electrical Fast Transient/Burst Test Results为Test Mode；第2列为Mode 1；第3列为Criterion；第4列为B。
Electrical Fast Transient/Burst Test Results为Test；第2列为Engineerkelly chen；第3列为Test Voltage；第4列为DC。
Electrical Fast Transient/Burst Test Results为Line；第2列为Test Voltage；第3列为Result (+)；第4列为Result (-)。
Electrical Fast Transient/Burst Test Results为L；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为PE。
Electrical Fast Transient/Burst Test Results为L-N；第2列为1KV；第3列为PASS；第4列为PASS。
Electrical Fast Transient/Burst Test Results为L-PE。
Electrical Fast Transient/Burst Test Results为N-PE。
Electrical Fast Transient/Burst Test Results为L-N-PE。
Electrical Fast Transient/Burst Test Results为Signal Line。
Electrical Fast Transient/Burst Test Results为I/O Cable；第2列为H。
Electrical Fast Transient/Burst Test Results为Note: HUT HUT HUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTIUTHUTHUTHUT。
表格4：
列包括：Surge Immunity Test Result HU。
Surge Immunity Test Result HU为Standard；第2列为IEC 61000-4-5 EN 61000-4-5。
Surge Immunity Test Result HU为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd. M。
Surge Immunity Test Result HU为EUT；第2列为Msmart pet feeder；第3列为Temperature；第4列为I24.5℃。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.