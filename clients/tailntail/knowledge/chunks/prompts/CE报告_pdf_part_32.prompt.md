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

Document: CE报告.pdf (part 32/33)

---BEGIN DOCUMENT CHUNK---
Surge Immunity Test Result HU为M/N；第2列为三P9-K-1；第3列为Humidity；第4列为53.6%。
Surge Immunity Test Result HU为Test Mode；第2列为Mode 1 HUT；第3列为Criterion；第4列为B。
Surge Immunity Test Result HU为Test Engineer；第2列为kelly chen；第3列为Test Voltage；第4列为DC。
Surge Immunity Test Result HU为Location；第2列为Polarity；第3列为PhaseAngle；第4列为Numberof Pulse；第5列为Pulse Voltage(KV)；第6列为Result。
Surge Immunity Test Result HU为HUHUTHUT；第2列为+；第3列为90°；第4列为5；第5列为1.0；第6列为PASS；第7列为」。
Surge Immunity Test Result HU为A；第2列为270°；第3列为5；第4列为1.0；第5列为PASS。
Surge Immunity Test Result HU为HUTL-PEHUT。
第3列为Y。
Surge Immunity Test Result HU为三HUT。
第2列为V；第5列为T。
第3列为会。
Surge Immunity Test Result HU为Signal Line。
Surge Immunity Test Result HU为INote；第2列为HUT HUT HUT HU。
表格5：
列包括：Injected Currents Susceptibility Test Results。
Injected Currents Susceptibility Test Results为Standard；第2列为IEC 61000-4-6 EN 61000-4-6。
Injected Currents Susceptibility Test Results为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Injected Currents Susceptibility Test Results为EUT；第2列为smart pet feeder；第3列为Temperature；第4列为23.9℃ m。
Injected Currents Susceptibility Test Results为M/N；第2列为P9-K-1；第3列为Humidity；第4列为52.3%。
Injected Currents Susceptibility Test Results为Test Mode；第2列为Mode 1；第3列为Criterion；第4列为A。
Injected Currents Susceptibility Test Results为Test Engineer；第2列为kelly chen；第3列为Test Voltage；第4列为DC。
Injected Currents Susceptibility Test Results为FrequencyRange (MHz)；第2列为InjectedPosition；第3列为Strength(Unmodulated)；第4列为Criterion；第5列为Result。
Injected Currents Susceptibility Test Results为0.15~230；第2列为AC Mains；第3列为3V；第4列为A；第5列为PASS。
Injected Currents Susceptibility Test Results为Remark: HUT HUHUT H HUT HU1. Modulation Signal:1kHz 80% AM2. Measurement Equipment :Simulator: CIT-10 (FRANKONIA)CDN : CDN-M2 (SWITZERLAND EMTEST)CDN-M3 (SWITZERLAND EMTEST)。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.