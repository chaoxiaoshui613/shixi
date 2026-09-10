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

Document: 客户成功故事素材.xlsx

---BEGIN DOCUMENT---
（文档开头）
表格：序号 
客户痛点 
解决方案 
量化成果 
客户1 
1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标
1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵 
1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上 
客户2 
1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际 
1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观 
1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5） 
客户3 
1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作 
1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作 
1、一键开盖
2、合盖自动抽真空
表格1：
列包括：序号、客户痛点、解决方案、量化成果。
序号为客户1；客户痛点为1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标；解决方案为1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵；量化成果为1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上。
序号为客户2；客户痛点为1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际；解决方案为1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观；量化成果为1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5）。
序号为客户3；客户痛点为1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作；解决方案为1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作；量化成果为1、一键开盖
2、合盖自动抽真空。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.