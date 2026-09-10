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

Document: ROHS报告.pdf (part 1/3)

---BEGIN DOCUMENT CHUNK---
# TEST REPORT
Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3, No.2 qingshuiao Road, Wanjiang streen, Address YUT Dongguan City, Guangdong Province H

## Report on the submitted samples said to be:
Sample Name smart pet feeder
Trade Mark petool
Style/ Item No. P9-K-1,P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Manufacturer Dongguan Eursin Pet Electionic Technology Co.,Ltd. Address UT Room 301 building 3,No.2 qingshuiao Road, Wanjiang
Sample Receiving Date：May 22, 2021
Testing Period May 22, 2021 \~ May 22, 2021
Results Please refer to next page(s).
Based on the performed tests on submitted sample(s), the results of Lead, Mercury, Cadmium, Hexavalent chromium, Polybrominated biphenyIs(PBBS), Polybrominated diphenyl ethers(PBDEs) and phthalates Conclusion such as bis(2-ethylhexyl) phthalate(DEHP), Butyl benzyl phthalate(BBP), Dibutyl phthalate(DBP), and diisobutyl phthalate(DIBP) comply with the limits as set by ROHS Directive (EU)2015/863 amending Annex Il to Directive 2011/65/EU.
Written By: oryo n
The Test Report is issued by the Company subject to its General Conditions of Service printed overleaf. Attention is drawn to the limitations of liability, indemnification and jurisdictional issues defined therein. The results shown in this test report refer only to the sample(s) tested unless otherwise stated. This Test Report cannot be reproduced, except in full, without prior written permission of the Company.

## 1. LISTS
表格：No. Part Name Report No. 1 Black plastic shell SGS EH266328 2 white plastic SGS SH8078290-1/CHEM 3 Button SGS CANEC090068801 4 metal spring SGS CANEC091263356 5 IC SGS CANEC0801173702 6 Diode SGS SH7093218/CHEM 7 Chips of resistance SGS SH8078290-1/CHEM 8 Chips of capacitance SGS GZ0901009418/CHEM 9 PCB SGS GZ0903037330/CHEM
表格1：
列包括：No.、Part Name、Report No.。
No.为1；Part Name为Black plastic shell；Report No.为SGS EH266328。
No.为2；Part Name为white plastic；Report No.为SGS SH8078290-1/CHEM。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.