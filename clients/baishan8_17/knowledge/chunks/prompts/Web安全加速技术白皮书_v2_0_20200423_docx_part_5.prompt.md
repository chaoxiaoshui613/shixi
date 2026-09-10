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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 5/11)

---BEGIN DOCUMENT CHUNK---
网页快照针对源服务器内容被篡改、破坏、甚至宕机的情况，代替源服务器向方可提供业务系统备份数据，防止被篡改页面流出，保证业务系统永远在线。
内容安全模块提供分时分区的替身镜像服务，保障业务系统的安全。网页遭受破坏和篡改后，自动调用备份内容对外提供服务，避免篡改页面流出，以免对业务系统信誉造成不良影响。当业务系统宕机或服务不可用时可以自动调用镜像内容对外提供服务，保证业务系统永远在线。
内容替换可保证源站服务器中内容的持续一致性。可利用内容抓取定时抓取源站内容进行敏感内容分析，并利用边缘防护节点修复敏感内容，达到保障业务系统信誉的效果。

### **2.3.2.1 工作原理与核心功能**
(1) 网页快照
整个模块由5个部分组成：防护节点、替身服务器、动态配置数据库、存储数据库、抓取引擎：
表格：组件 功能 运行模式 防护节点 缓存配置域名的数据和替身服务器数据； 将需要回源的请求回源； 根据业务系统配置判断是否开启了替身访问； 开启了替身访问，是否配置了替身URL黑名单，配置了黑名单的不能访问替身服务器； 开启了替身访问，是否配置了替身的不访问规则，该规则是按照IP归属地和时间段进行控制访问； 将需要访问替身服务器的请求转发到替身服务器； 接收替身服务器返回的数据，并返回给客户端； 长期运行 替身服务器 替身功能的核心服务器，主要具有取源缓存业务系统数据功能，和处理访问缓存数据功能； 接收来自客户端的访问请求（防护节点），根据访问请求，查询动态配置数据，进一步处理请求； 接收来自爬虫抓包引擎的数据包，查询动态配置数据库中的配置信息，与源业务系统进行数据交互； 与存储数据库交互，将从源业务系统获得的数据存储到存储数据库中，更新替身情况； 长期运行 动态配置数据库 存储业务系统配置信息； 为替身服务器提供查询功能； 存储业务系统的替身相关信息； 长期运行 存储数据库 存储业务系统的数据镜像，提供缓存数据的访问 长期运行 抓取引擎 对开启替身功能的业务系统，适时进行业务系统数据的更新任务 适时运行
(2) 内容替换
该部分由防护节点、抓取引擎和敏感词数据库三部分组成：
表格：组件 功能 运行模式 防护节点 缓存配置域名内容； 将需要回源的请求转发回源； 长期运行 抓取引擎 通过匹配响应内容与敏感词数据库检测敏感词； 长期运行 敏感词数据库 存储和更新敏感词，提供敏感词查询 长期运行
表格1：
列包括：组件、功能、运行模式。
组件为防护节点；功能为缓存配置域名的数据和替身服务器数据； 将需要回源的请求回源； 根据业务系统配置判断是否开启了替身访问； 开启了替身访问，是否配置了替身URL黑名单，配置了黑名单的不能访问替身服务器； 开启了替身访问，是否配置了替身的不访问规则，该规则是按照IP归属地和时间段进行控制访问； 将需要访问替身服务器的请求转发到替身服务器； 接收替身服务器返回的数据，并返回给客户端；；运行模式为长期运行。
组件为替身服务器；功能为替身功能的核心服务器，主要具有取源缓存业务系统数据功能，和处理访问缓存数据功能； 接收来自客户端的访问请求（防护节点），根据访问请求，查询动态配置数据，进一步处理请求； 接收来自爬虫抓包引擎的数据包，查询动态配置数据库中的配置信息，与源业务系统进行数据交互； 与存储数据库交互，将从源业务系统获得的数据存储到存储数据库中，更新替身情况；；运行模式为长期运行。
组件为动态配置数据库；功能为存储业务系统配置信息； 为替身服务器提供查询功能； 存储业务系统的替身相关信息；；运行模式为长期运行。
组件为存储数据库；功能为存储业务系统的数据镜像，提供缓存数据的访问；运行模式为长期运行。
组件为抓取引擎；功能为对开启替身功能的业务系统，适时进行业务系统数据的更新任务；运行模式为适时运行。
表格2：
列包括：组件、功能、运行模式。
组件为防护节点；功能为缓存配置域名内容； 将需要回源的请求转发回源；；运行模式为长期运行。
组件为抓取引擎；功能为通过匹配响应内容与敏感词数据库检测敏感词；；运行模式为长期运行。
组件为敏感词数据库；功能为存储和更新敏感词，提供敏感词查询；运行模式为长期运行。

### **2.3.2.2 核心功能技术实现**
• - **主被动数据抓取技术**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.