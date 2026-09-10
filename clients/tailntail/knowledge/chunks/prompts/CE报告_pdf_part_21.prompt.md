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

Document: CE报告.pdf (part 21/33)

---BEGIN DOCUMENT CHUNK---
4.7.6.2.For line to line coupling mode, provide a 1.0 KV 1.2/50us voltage surge (at open-circuit condition) and 8/20us current surge to EUT selected points. 4.7.6.3. At least 5 positive and 5 negative (polarity) tests with a maximum 1/min repetition rate are conducted during test HUT H 4.7.6.4.Different phase angles are done individually. 
4.7.6.5.Record the EUT operating situation during compliance test and decide the EUT immunity criterion for above each test.

## 4.7.7. Test Results
PASS.
Refer to attached Annex A.7

# 4.8. Injected Currents Susceptibility Test
4.8.1. Block Diagram of Test Setup

## 4.8.2. Test Standard
EN 55014-2: 2015(EN 61000-4-6: 2014, Severity Level: 3V (rms), (0.15MHz \~ 230MHz))

## 4.8.3. Severity Levels and Performance Criterion
表格：Level Field Strength (V) 1 1 2 3 3 10 X Special
表格1：
列包括：Level、Field Strength (V)。
Level为1；Field Strength (V)为1。
Level为2；Field Strength (V)为3。
Level为3；Field Strength (V)为10。
Level为X；Field Strength (V)为Special。

## 4.8.4. EUT Configuration on Test
The configuration of EUT are listed in Section 4.8.1.

## 4.8.5. Operating Condition of EUT
4.8.5.1. Setup the EUT as shown in Section 4.8.1.
4.8.5.2.Turn on the power of all equipments.
4.8.5.3.Let the EUT work in test Mode 1 and measure it.

## 4.8.6. Test Procedure
4.8.6.1. Set up the EUT, CDN and test generators as shown on Section 4.8.1.
4.8.6.2.Let the EUT work in test mode and measure it.
4.8.6.3. The EUT are placed on an insulating support 0.1m high above a ground reference plane. CDN (coupling and decoupling device) is placed on the ground plane about 0.3m from EUT. Cables between CDN and EUT are as short as possible, and their height above the ground reference plane shall be between 30 and 50 mm (where possible).
4.8.6.4. The disturbance signal described below is injected to EUT through CDN. 4.8.6.5. The EUT operates within its operational mode(s) under intended climatic conditions after power on.
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.