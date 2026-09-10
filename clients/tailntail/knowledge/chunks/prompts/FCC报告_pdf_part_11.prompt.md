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

Document: FCC报告.pdf (part 11/14)

---BEGIN DOCUMENT CHUNK---
Item为4；Equipment为By-log Antenna；Manufacturer为SCHWARZBECK；Model No.为VULB9163；Serial No.为9163-470；Cal Date为2020-07-26；Due Date为2021-07-25。
Item为5；Equipment为Horn Antenna；Manufacturer为SCHWARZBECK；Model No.为BBHA 9120D；Serial No.为9120D-1925；Cal Date为2020-07-02；Due Date为2021-07-01。
Item为6；Equipment为EMI Test Receiver；Manufacturer为R&S；Model No.为ESR 7；Serial No.为101181；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为7；Equipment为RS SPECTRUM ANALYZER；Manufacturer为R&S；Model No.为FSP40；Serial No.为100503；Cal Date为2020-11-22；Due Date为2021-11-21。
Item为8；Equipment为Broadband Preamplifier；Manufacturer为1；Model No.为BP-01M18G；Serial No.为P190501；Cal Date为2020-07-01；Due Date为2021-06-30。
Item为9；Equipment为RF Cable-R03m；Manufacturer为Jye Bao；Model No.为RG142；Serial No.为CB021；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为10；Equipment为RF Cable-HIGH；Manufacturer为SUHNER；Model No.为SUCOFLEX 106；Serial No.为03CH03-HY；Cal Date为2020-06-12；Due Date为2021-06-11。

## 3.2.2. Block Diagram of Test Setup
Below 1GHz
Above 1GHz

## 3.2.3. Radiated Emission Limit (Class B)
表格：FREQUENCYMHz DISTANCEMeters FIELD STRENGTHS LIMIT μV/m dB(μV)/m 30~88 3 100 40 88~216 3 150 43.5 216~960 3 200 46 960~1000 3 500 54 Remark: (1) Emission level (dB)μV = 20 log Emission level μV/m(2) The smaller limit shall apply at the cross point between twofrequency bands.(3) Distance is the distance in meters between the measuringinstrument, antenna and the closest point of any part of thedevice or system. Limits for Radiated Emission Above 1GHz Frequency(MHz) Distance(Meters) Peak Limit(dBμV/m) Average Limit(dBμV/m) 1000~3000 3 70 42~35 3000~6000 3 74 42 ***Note: The lower limit applies at the transition frequency.
表格1：
列包括：FREQUENCYMHz、DISTANCEMeters、FIELD STRENGTHS LIMIT。
FREQUENCYMHz为μV/m；DISTANCEMeters为dB(μV)/m。
FREQUENCYMHz为30~88；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为100；第4列为40。
FREQUENCYMHz为88~216；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为150；第4列为43.5。
FREQUENCYMHz为216~960；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为200；第4列为46。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.