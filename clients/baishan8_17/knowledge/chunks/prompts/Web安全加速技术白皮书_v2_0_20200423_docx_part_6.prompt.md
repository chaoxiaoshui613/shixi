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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 6/11)

---BEGIN DOCUMENT CHUNK---
随着互联网的高速发展以及信息的爆炸式增长，网页技术日新月异，一直被广泛使用爬虫技术逐渐难以适应新的需求，解析出链接的覆盖率通常很不理想。这些被广泛使用的爬虫技术是一种主动式的爬取技术，即根据主动爬取到的超文本标记语言页面（html页面）进行标签解析。这种技术往往只能获取到标签中的链接，对隐藏在js代码中，或则标签有所特殊写法的情况下，是难以解析到的。近些年，基于无头浏览器（Hearderless）的应用也越来越频繁，但此种方法需要通过浏览器加载和动态渲染页面，效率低下，无法满足海量URL的快速解析与爬取。针对这些情况，目前采用的爬虫方法，爬取过程完全依赖对HTML内容的解析，当具有链接性质的标签存在页面中js代码中或则其他类型的文件(如js文件中)，则显然会导致部分链接解析不到，覆盖率降低；通常解析代码是固定的，针对不同的业务系统，无法保证解析链接代码的普遍适用性，最后导致抓取出来的页面结果不完整；开发维护成本较高，针对不同的业务系统，为了解决解析不到的问题，开发人员需要对每个业务系统进行特定的解析代码开发；效率低下，需要对大量的网页进行解析，无法满足海量网页的快速爬取。
主被动数据抓取技术可以解决现有技术中爬虫程序对业务系统链接解析覆盖率低、获取业务系统内容数据的完整度和效率低下、开发成本高的问题。
主被动数据抓取过程如下：
• 1. 根据目标任务获取访问流量以及访问日志，对所述访问流量以及所述访问日志进行解析以确定所有的统一资源定位符；
• 2. 从所有的统一资源定位符中筛选出目标访问链接；
• 3. 将筛选后的统一资源定位符加入与所述目标任务相关的配置项，整合成与主动抓取数据格式相同的源数据；
• 4. 将所述源数据加入主动抓取消息队列进行任务消费以确定目标访问链接。

### **2.4.1 模块说明**
精准访问控制模块支持对接入防护的业务系统进行访问请求的精准控制。用户可以通过对HTTP报文中的字段进行自定义匹配，设置访问条件，以此筛选访问请求，以此实现为不同的应用场景制定粒度和维度都不同的定制化访问策略。
同时，精准访问控制模块可对筛选好的请求进行不同的处置动作，以此更符合业务访问特性。
该模块的应用场景与业务强相关，是业务安全模块的驱动引擎。目前主要支持的业务场景包括防盗链、区域屏蔽、源站保护、防CC攻击、访客鉴权和Bot行为管理。其中，Bot行为管理和CC攻击还可另外配置YUNDUN的威胁情报库，通过二者的结合，可精准甄别CC攻击、友好与恶意机器人程序、Bot类型等。

### 2.**4.2 原理和技术实现**
精准访问控制模块的核心是精准访问控制规则设计。精准访问控制规则的构成分为匹配条件和处置方式。用户可通过设置匹配类型、匹配逻辑/目标建立匹配条件，并通过设置处置方式建立一条完整的访问规则。
规则的优先级默认设定为新旧覆盖，新设置的访问规则优先级会比旧的规则优先级高。用户也可以通过手动调整优先级的方式将访问规则优先级升高或降低，置顶或置底，以获得最优的防护效果。
匹配条件的可配字段和逻辑包括：
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.