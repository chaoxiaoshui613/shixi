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

Document: 新空安画册.pdf (part 7/7)

---BEGIN DOCUMENT CHUNK---
在防汛巡查方面，汛期高频次自动飞行可实时监测水位变化、堤坝渗漏、滑坡隐患等风险点，AI算法自动分析影像并推送预警信息。在非法采砂监管方面，无人机可夜间执行红外巡查，有效打击非法采砂行为，保护河道生态。

## 矿山管道·工矿安全空中卫士
聚焦矿山管道人工巡检效率低、数据信息化不足等问题，通过固定机库部署，实现全天候高频巡飞，覆盖管道基础墩沉降、支架倾斜等重点巡检场景。应用流程涵盖选址、航线规划、任务执行、异常识别派单及处置回溯全链条，提升巡检效能与数据治理能力。

## 更多行业应用方案
关注新空安微信公众号

## 伊春森工筑起森林防火长城
伊春森工带岭林业局公司使用大疆机场和新空安智能巡检系统，实现了“人机协同，空地互补”的森林防火数字化巡护模式，有效保护野生动物和森林资源。

## 宁波市海曙区基层治理
鄞江镇将无人机项目与镇域基层治理进行了创新结合，以科技力量赋能乡村治理模式，向智能化、精细化转型升级。用于巡查水域安全，山区状况以及主干道通行等情况。

## 合肥市一网统飞
合肥市依托国际先进技术应用推进中心（合肥），全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点”，实现低空经济与城市治理的有效结合。从“单机作战”到“城市级智能体”，合肥正以“一网统飞”重构空域管理新模式。

## 新空安助力巢湖巡检工作
新空安无人机管理平台携手大疆机场守护巢湖沿岸，自动化巡检，解决地面巡检力量不足，提高水域管理数字化科技化水平。保障江河安澜、助力安全度汛！

## 小岗村智慧乡村建设
小岗村积极探索无人机技术，推动传统乡村向数字乡村的转型，通过“无人机+”为乡镇综合治理提供了强有力的技术支持，展现了数字乡村建设的巨大潜力。
32省级行政区覆盖
320+客户项目落地
1600+SaaS平台用户
4000+合作渠道商
1200+无人机智能化机场
覆盖全国的渠道合作伙伴成熟完善的服务体系帮助客户拓展低空业务
低空数智 服务百业

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.