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

Document: 部分专利与产品对应表（可对外展示）.xlsx (part 2/2)

---BEGIN DOCUMENT CHUNK---
专利号为13845064；专利类型为实用新型专利证书；专利名称为一种宠物脚踏智能饮水机。
专利号为14031734；专利类型为实用新型专利证书；专利名称为一种宠物投食器用倾倒警报装置。
专利号为13242540；专利类型为实用新型专利证书；专利名称为一种打翻后不溢水的宠物喂水装置。
专利号为13841916；专利类型为实用新型专利证书；专利名称为一种逗猫棒。
专利号为13858138；专利类型为实用新型专利证书；专利名称为一种感应式宠物饮水机。
专利号为16109304；专利类型为实用新型专利证书；专利名称为一种可伸缩调节的夹取器。
专利号为16796353；专利类型为实用新型专利证书；专利名称为一种可旋转排污的宠物饮水器。
专利号为17002145；专利类型为实用新型专利证书；专利名称为一种拾取器的夹头装置。
专利号为16557784；专利类型为实用新型专利证书；专利名称为一种新型宠物喂食器。
专利号为7319848；专利类型为外观设计专利证书；专利名称为饮水机（漩涡式）。
专利号为17004791；专利类型为实用新型专利证书；专利名称为用于拾取器的伸缩管。
专利号为18898950；专利类型为实用新型专利证书；专利名称为一种软胶气密性密封贴合机构。
专利号为17129656；专利类型为实用新型专利证书；专利名称为一种伸缩式拾便器。
专利号为17507722；专利类型为实用新型专利证书；专利名称为伸缩杆的按压式手柄。
专利号为18021753；专利类型为实用新型专利证书；专利名称为集成式宠物饮水机。
专利号为18067021；专利类型为实用新型专利证书；专利名称为宠物饮水机的水位视窗结构。
专利号为18291617；专利类型为实用新型专利证书；专利名称为易于开启的真空储粮桶。
专利号为7620520；专利类型为外观设计专利证书；专利名称为智能抽真空储粮器。
专利号为7678619；专利类型为外观设计专利证书；专利名称为智能真空储粮桶。
专利号为7747753；专利类型为外观设计专利证书；专利名称为智能宠物饮水机（2）。
专利号为7777274；专利类型为外观设计专利证书；专利名称为宠物饮水机（4L）。
专利号为20662656；专利类型为实用新型专利证书；专利名称为线控宠物饮水机。
专利号为20714728；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构。
专利号为21839224；专利类型为实用新型专利证书；专利名称为监控水温的宠物饮水机。
专利号为8590472；专利类型为外观设计专利证书；专利名称为宠物饮水机（6L）。
专利号为8675126；专利类型为外观设计专利证书；专利名称为电源盒（1.5S）。
专利号为8757000；专利类型为外观设计专利证书；专利名称为宠物饮水机（1.5S）。
专利号为22774835；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为22534431；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为23173622；专利类型为实用新型专利证书；专利名称为双层桶体的排气结构及其真空储粮桶。
专利号为23329210；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构及其真空储粮桶。
专利号为23069271；专利类型为实用新型专利证书；专利名称为储粮桶的桶盖开启结构及其真空储粮桶。
专利号为9065107；专利类型为外观设计专利证书；专利名称为宠物饮水器（带口腔清洁功能）。
专利号为9218834；专利类型为外观设计专利证书；专利名称为宠物饮水机（C011A）。
专利号为23768990；专利类型为实用新型专利证书；专利名称为真空储粮桶。
专利号为9588514；专利类型为外观设计专利证书；专利名称为宠物饮水机（素洁）。
专利号为9873709；专利类型为外观设计专利证书；专利名称为宠物饮水机控制模组（C015）。
专利号为9282253；专利类型为外观设计专利证书；专利名称为宠物饮水机（016）。
专利号为23946890；专利类型为实用新型专利证书；专利名称为用于宠物饮水机的水泵。
专利号为9585466；专利类型为外观设计专利证书；专利名称为喂食器（冰封）。

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.