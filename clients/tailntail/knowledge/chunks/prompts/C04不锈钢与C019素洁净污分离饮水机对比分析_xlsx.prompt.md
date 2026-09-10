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

Document: C04不锈钢与C019素洁净污分离饮水机对比分析.xlsx

---BEGIN DOCUMENT---
（文档开头）
表格：C04不锈钢饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
水泵噪音 
30-35dB（主流区间28.5-33.2dB） 
≤25dB 
与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB 
水泵寿命 
标称2000-5000h，实测多3-6个月故障（约2000h） 
≥100000h，良率95% 
行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍 
工艺创新 
不锈钢桶桶身使用外卷边工艺 
不锈钢桶桶身使用内卷边工艺 
为了外观更美观，行业首创内卷边工艺 
滤芯过滤效果 
活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下 
余氯去除率≥90%，3-4周衰减≤10% 
优化滤材配比与流道设计，延长有效过滤周期 
C019素洁净污分离饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
净污分离 
单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环 
污水箱与净水箱物理分离，互不串流 
行业通病是回流水污染净水，我司彻底隔离 
水泵噪音 
30-35dB 
≤26dB 
联合开发水泵 
滤芯依赖 
依赖滤芯耗材，2-4周更换，月均成本50-100元 
0滤芯设计，物理结构过滤 
消除滤芯寿命不可控痛点
表格1：
列包括：C04不锈钢饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB（主流区间28.5-33.2dB）；第3列为≤25dB；第4列为与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB。
C04不锈钢饮水机为水泵寿命；第2列为标称2000-5000h，实测多3-6个月故障（约2000h）；第3列为≥100000h，良率95%；第4列为行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍。
C04不锈钢饮水机为工艺创新；第2列为不锈钢桶桶身使用外卷边工艺；第3列为不锈钢桶桶身使用内卷边工艺；第4列为为了外观更美观，行业首创内卷边工艺。
C04不锈钢饮水机为滤芯过滤效果；第2列为活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下；第3列为余氯去除率≥90%，3-4周衰减≤10%；第4列为优化滤材配比与流道设计，延长有效过滤周期。
C04不锈钢饮水机为C019素洁净污分离饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为净污分离；第2列为单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环；第3列为污水箱与净水箱物理分离，互不串流；第4列为行业通病是回流水污染净水，我司彻底隔离。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB；第3列为≤26dB；第4列为联合开发水泵。
C04不锈钢饮水机为滤芯依赖；第2列为依赖滤芯耗材，2-4周更换，月均成本50-100元；第3列为0滤芯设计，物理结构过滤；第4列为消除滤芯寿命不可控痛点。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.