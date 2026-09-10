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

Document: CE报告.pdf (part 27/33)

---BEGIN DOCUMENT CHUNK---
23.3℃, 53.7% RH为9；第3列为194.3400；第4列为4.87；第5列为11.53；第6列为16.40；第7列为51.09；第8列为-34.69；第9列为QP。
23.3℃, 53.7% RH为10；第3列为197.7600；第4列为-10.18；第5列为11.71；第6列为1.53；第7列为41.21；第8列为-39.68；第9列为AVG。
23.3℃, 53.7% RH为11；第3列为221.3400；第4列为2.12；第5列为10.82；第6列为12.94；第7列为52.09；第8列为-39.15；第9列为QP。
23.3℃, 53.7% RH为12；第3列为224.4600；第4列为-9.36；第5列为10.79；第6列为1.43；第7列为42.20；第8列为-40.77；第9列为AVG。

## Pass
Because the power of EUT is less than 75W, according to standard EN 61000-3-2, harmonic current unnecessary to test.

## A.4 Voltage Fluctuation And Flicker Measurement
表格：Test Voltage: DC Test Model: P9-K-1 Test Engineer: kelly chen Detailed results are shown below Overall Result:PASS Notes: COHMeasurement method - VoltageHUTHUTHUTHUTHUTHUTHUT Pst dc (%) dmax (%) Tmax(> 3.3%)(ms) Limit 1.000 3.300 4.000 500 Reading 1 0.096 0.024 0.276 0
表格：Electrostatic Discharge Test Results Standard IEC 61000-4-2 EN 61000-4-2 Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. EUT smart pet feeder Temperature 22.5℃ M/N P9-K-1 Humidity 53.3% Criterion B Pressure 1021mbar Test Mode Mode 1 Test Engineer kelly chen Test Voltage DC Air Discharge Test Points Test Levels Results ±2kV ±4kV ±8kV Passed Fail PerformanceCriterion Front č ė ć ė A B Back ć č ć X □ A B Left ć ė ė ė A B Right X ć ć ć □ A B Top ė ć ć ė □ A B Bottom č ė ė ć □ A B Contact Discharge Test Points Test Levels Results ± 2 kV ±4 kV Passed Fail PerformanceCriterion Front ć ė ė A B Back ć ė č A B Left ć č č □ A B Right ć ć A B Top ć ė A B Bottom ė ć A B Discharge To Horizontal Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė ć □ A B Back X č A B Left ė X □ A B Right ė ć A B Discharge To Vertical Coupling Plane Side of EUT Test Levels Results ±2 kV ±4 kV Passed Fail PerformanceCriterion Front ė X ė A B Back ć X X A B Left ė X X □ A B Right ć č A B
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.