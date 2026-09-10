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

Document: CE报告.pdf (part 7/33)

---BEGIN DOCUMENT CHUNK---
4.2. Disturbance Power Measurement. 14 
4.3. Harmonic Current Emission Measurement. .16 
4.4. Voltage Fluctuation And Flicker Measurement 17 
4.5. Electrostatic Discharge Immunity Test. .18 
4.6. Electrical Fast Transient/Burst Immunity Test. 20 
4.7. Surge Immunity Test.. 22 
4.8. Injected Currents Susceptibility Test. 24 
4.9. Voltage Dips And Interruptions Test. .26 
ANNEX A.. .28 
ANNEX B.. .38

## 1.1. Description of Standards and Results
表格：EMISSION (EN 55014-1: 2017) Description of Test Item Standard Limits Results Conducted disturbanceat mains terminals EN 55014-1: 2017 PASS Disturbance Power EN 55014-1: 2017 PASS Radiated disturbance EN 55014-1: 2017 N/A Harmonic current emissions EN IEC 61000-3-2: 2019 Class A N/A Voltage fluctuations & flicker EN 61000-3-3:2013+A1: 2019 PASS IMMUNITY (EN 55014-2: 2015) Description of Test Item Basic Standard PerformanceCriteria Results Electrostatic discharge (ESD) EN 61000-4-2: 2009 B PASS Radio-frequency,Continuous radiated disturbance EN 61000-4-3: 2006+A2: 2010 A N/A Electrical fast transient (EFT) EN 61000-4-4: 2012 B PASS Surge (Input a.c. power ports) EN 61000-4-5: 2014+A1：2017 B PASS Radio-frequency,Continuous conducted disturbance EN 61000-4-6: 2014 A PASS Power frequency magnetic field EN 61000-4-8: 2010 A N/A Voltage dips, 60% reduction EN 61000-4-11:2004+A1：2017 C PASS Voltage dips, 30% reduction C PASS Voltage interruptions C PASS N/A is an abbreviation for Not Applicable.
表格：Test mode: Mode 1 Working Record
表格1：
列包括：EMISSION (EN 55014-1: 2017)。
EMISSION (EN 55014-1: 2017)为Description of Test Item；第2列为Standard；第3列为Limits；第4列为Results。
EMISSION (EN 55014-1: 2017)为Conducted disturbanceat mains terminals；第2列为EN 55014-1: 2017；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Disturbance Power；第2列为EN 55014-1: 2017；第4列为PASS。
EMISSION (EN 55014-1: 2017)为Radiated disturbance；第2列为EN 55014-1: 2017；第4列为N/A。
EMISSION (EN 55014-1: 2017)为Harmonic current emissions；第2列为EN IEC 61000-3-2: 2019；第3列为Class A；第4列为N/A。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.