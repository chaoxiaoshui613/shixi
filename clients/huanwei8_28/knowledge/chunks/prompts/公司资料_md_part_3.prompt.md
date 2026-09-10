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

Document: 公司资料.md (part 3/3)

---BEGIN DOCUMENT CHUNK---
综合解决方案（6 项）： - 城市管家综合解决方案: 一网统管大物业 — 城市管家综合解决方案 一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护——四个原本分散割裂的业务，统一接 - 环卫超脑的爆发————从监控到“协同” — 环卫超脑的爆发————从监控到“协同” 大模型正让环卫数字化从“看板”进化为“大脑”。AI Agent可以根据实时路 - 降本增效  让运营由虚入实 — 我们不再满足于“他在那”，而是关心“他省了多少”。精细化运营的核心在于对成本因子的毫秒级捕捉。 通过路径优化与异常油耗监 - 开启环卫数字化新阶段 — 告别“盲盒式”管理，开启环卫数字化新阶段 引言 过去，环卫管理往往依赖人工巡查和纸质报表，“车去哪了、人干没干 - 全域城乡一体化收转运与考核方案 — 下沉市场/县域合作方案：针对农村及县域项目“点位分散、转运距离远”的特点，量身打造全域城乡一体化收转运与考核方案。
- 零投资“效益分享”降本增效合作方案 — 零投资“效益分享”降本路径：企业不出资，我们垫资建系统，用实打实省下来的油费、人工费和考核扣款共创利润。 返回上一步

### 核心技术
核心技术总览（5 项）： - 数字孪生——城市更新场景创新技术 — 像看指挥沙盘一样管理城市，哪里垃圾堆积一目了然  前沿科技对于城市更新，既有社会效益，也有经济效益，例如：三维城市、数字 - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年 - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
- 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年 - 电子存证防伪：AI驱动的城市管理“铁打证据” — 电子存证防伪：AI驱动的城市管理"铁打证据" 安徽环城科技有限公司 智慧环卫产品 2026年
自动考核中心（1 项）： - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
全域资产管控（1 项）： - 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年
餐厨垃圾称重技术（1 项）： - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年

## 联系方式
- 热线：13355517987, 400-6060-729 - 邮箱：KK@cnhctek.com, jinbuzhang@cnhctek.com - 地址：合肥高新区创新产业园G4幢C座 - 备案：皖ICP备19012968号

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.