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

Document: 安全服务一页纸.pdf

---BEGIN DOCUMENT---
## 四大服务类别，十款安全服务产品，覆盖安全服务全生命周期
「应急重保类」
重保服务
事前安全评估
事中检测防御
应急响应服务
潜在风险事前预案
紧急事件响应及处理
「培训类」
安全意识培训
个性化方案输出
沉浸式、互动式培训
✓ 模拟钓鱼检验培训效果
「咨询规划类」
等保一体化服务
✓定级、备案辅导
一体化等保二级、等保三级套餐
协调等保测评
整改加固指导

## 「技术能力强.
白山云“攻防研究室”安全专家团队基于10年+安全服务经验为客户提供丰富的风险预警与检测方案，全力帮助客户深度分析、威胁事件溯源，并提供专业、及时、高效的安全解决方案，实现小时级的安全事件管理

## 「服务范围广」
覆盖安全治理全周期，为客户提供多元化的安全服务策略，帮助客户构建全方位防御体系

## 「服务经验足」
专家+规范化服务流程相结合，已服务1000+客户，覆盖全行业、全场景，可为不同阶段、不同规模的客户提供专业的安全服务解决方案，助力客户构建稳健的网络安全架构

## 渗透测试 － 某部委客户
安全需求：为保障攻防实战演练，需在事前进行官网及政务系统的安全检查，主动发现并修复加固安全问题
服务价值：
挖掘到越权漏洞，有效避免身份敏感信息泄露
挖掘到远程代码执行漏洞，有效避免服务器权限泄露

## 重保服务 － 某国有企业
安全需求：为确保重大会议期间网络及关键平台安全稳定，需要全程始终处于“在线”状态，实时监控并做好各项应急准备

## 服务价值：
白山云专项团队围绕重保进行了一系列的安全服务准备，重大会议期间零安全事故
修复加固主动发现安全问题几十项
有效提升员工安全意识

## 互联网暴露面检测服务 － 某综合性教育上市集团
安全需求：为避免用户遭遇以冒用公司名义的诈骗事件造成的资产损失，且当发生安全事件，可以快速判定攻击来自哪个路径

## 服务价值：
快速帮助客户对互联网暴露情况进行全方位的摸底自查，对安全现状和黑客可能攻击路径更加清晰
输出《互联网暴露面检测服务报告》作为整改指导方案帮助企业进行资产收敛
构建常态化互联网暴露面检测机制，执行月检策略，及时发现并收敛新增暴露点
扫码咨询，获取专属方案

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.