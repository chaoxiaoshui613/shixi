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

Document: Web安全加速操作手册.pdf (part 2/11)

---BEGIN DOCUMENT CHUNK---
➢ Web安全加速付费版套餐默认仅能添加 10个域名（1 个主域名、9 个子域名），但支持更多功能配置；

## 4.2.1. 配置源站信息
点击【控制台】进入网站源站配置页面，在【回源配置】点击【新增】，填写源站配置。

## ➢ 协议类型说明
表格：协议类型 说明 HTTP 以HTTP方式进行网站加速 HTTPS 以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书
➢ 监听端口说明：
监听端口为 Web 安全加速节点上开启的端口，默认支持 80、443，若有其他特殊端口需求，可通过购买 Web 安全加速商业版及以上套餐或 TCP安全加速-高防IP支持；
➢ 取源协议说明：
客户端请求网站资源时，当 Web安全加速节点上未缓存该资源，会使用指定的协议与源建立连接获取资源。
表格：取源协议 说明 HTTP Web 安全加速节点取源获取资源时使用HTTP协议 HTTPS Web 安全加速节点取源获取资源时使用 HTTPS 协议 协议跟随 Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。
表格1：
列包括：协议类型、说明。
协议类型为HTTP；说明为以HTTP方式进行网站加速。
协议类型为HTTPS；说明为以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书。
表格2：
列包括：取源协议、说明。
取源协议为HTTP；说明为Web 安全加速节点取源获取资源时使用HTTP协议。
取源协议为HTTPS；说明为Web 安全加速节点取源获取资源时使用 HTTPS 协议。
取源协议为协议跟随；说明为Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。。

## ➢ 负载均衡方式说明：
添加多源站地址时，支持以下三种方式取源。
表格：负载均衡方式 说明 轮询 选择该模式时，将根据源站设置的优先级进行取源，设 置的权重和访问该源站的比例成正比。 IP哈希 客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。 COOKIE 粘住 类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。
表格1：
列包括：负载均衡方式、说明。
负载均衡方式为轮询；说明为选择该模式时，将根据源站设置的优先级进行取源，设。
说明为置的权重和访问该源站的比例成正比。。
负载均衡方式为IP哈希；说明为客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。。
负载均衡方式为COOKIE 粘住；说明为类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。。

## ➢ 回源设置：
网站回源支持 IP和域名类型。
表格：源站类型 说明 IP 支持多个外网IP 域名 支持单个源站域名
源站线路类型分主备线路，节点取源根据负载均衡方式取主线路源，当取主线路源站均失败时，才会取备用线路源；
⚫ 节点取源时将智能检测链路速度，配合负载均衡方式保障最优取源链路。
表格1：
列包括：源站类型、说明。
源站类型为IP；说明为支持多个外网IP。
源站类型为域名；说明为支持单个源站域名。

## 4.3.1. 域名审核
添加完域名和回源设置后，需待网站人工审核通过，最长时间需要 1 天。

## 4.3.2. 接入方式
➢ CNAME 模式
该模式下，网站审核通过后，您将被分配一个 CNAME 域名，通过在您
的DNS服务商添加该CNAME记录，则可实现网站加速。具体步骤如下：
a) 域名审核通过后，在网站列表开启功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）；
b) 点击复制分配给您的 CNAME 别名，至您的域名 DNS 服务商处，如万网、阿里云解析、DNSPod、新网），添加该 CNAME 记录。

## ➢ NS 模式
该模式的使用前提是，须将网站托管到 YUNDUN DNS 安全加速，且已添加 A 记录或 CNAME 记录。开启功能开关（域名节点调度处，回源状态设置为 Web 安全加速网络），则控制域名解析到 Web 安全加速节点；关闭功能开关（域名节点调度处，状态设置回源），域名解析恢复到您在YUNDUN -云安全加速-DNS安全加速处添加的设置。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.