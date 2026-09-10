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

Document: Web安全加速操作手册.pdf (part 7/11)

---BEGIN DOCUMENT CHUNK---
表格：匹配字段 字段描述 匹配逻辑 URL 访问请求的 URL 地址 包含不包含等于不等于 IP 访问请求的来源IP，支持填写IP或IP段 等于不等于 Referer 访问请求的来源网址，即该访问请求是从哪个页面跳转产生的 包含不包含不存在长度大于长度等于长度小于 来路域名 访客通过该域名搜索或浏览目标域名 等于不等于 访客区域 访客所在区域 属于不属于 User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息 包含不包含等于不等于不存在长度大于长度等于长度小于 请求类型 访问请求的类型，常用的包括 POST、GET 等 属于不属于 URL 请求参数 URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等 包含不包含等于不等于不存在长度大于长度等于长度小于 POST 请求参数 请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对 包含不包含等于不等于不存在长度大于长度等于长度小于 URL 查询字符串 URL 查询字符串：请求URL“？”之后的部分，如a=1&b=2 包含不包含等于不等于不存在长度大于长度等于长度小于 请求头 HTTP 请求头部字段，可指定某一个字段设置策略 包含不包含等于不等于不存在长度大于 请求时间 访问云安全节点的请求 长度等于 长度小于 属于 不属于 请求方法 发起时间 访问云安全节点的请求 方法，如 HEAD、GET、 等于 不等于 请求协议 POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等 属于 不属于 设备类型 访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等 等于 不等于 IP类型 访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵 等于 不等于 后缀 尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等 等于 不等于 服务端口 请求的云安全节点的服 务器端口，如 80，443 等于 不等于 IP请求频率 单IP 单 URL 请求频率 客户端发出请求的频率 客户端发出单个 URL 的 • 大于 X秒Y次 • 大于 X秒Y次 源响应状态码 源服务器响应的请求状 态码，如403，404，405 等 状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次
表格1：
列包括：匹配字段、字段描述、匹配逻辑。
匹配字段为URL；字段描述为访问请求的 URL 地址；匹配逻辑为包含不包含等于不等于。
匹配字段为IP；字段描述为访问请求的来源IP，支持填写IP或IP段；匹配逻辑为等于不等于。
匹配字段为Referer；字段描述为访问请求的来源网址，即该访问请求是从哪个页面跳转产生的；匹配逻辑为包含不包含不存在长度大于长度等于长度小于。
匹配字段为来路域名；字段描述为访客通过该域名搜索或浏览目标域名；匹配逻辑为等于不等于。
匹配字段为访客区域；字段描述为访客所在区域；匹配逻辑为属于不属于。
匹配字段为User-Agent；字段描述为发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求类型；字段描述为访问请求的类型，常用的包括 POST、GET 等；匹配逻辑为属于不属于。
匹配字段为URL 请求参数；字段描述为URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为POST 请求参数；字段描述为请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为URL 查询字符串；字段描述为URL 查询字符串：请求URL“？”之后的部分，如a=1&b=2；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求头；字段描述为HTTP 请求头部字段，可指定某一个字段设置策略；匹配逻辑为包含不包含等于不等于不存在长度大于。
匹配字段为请求时间；字段描述为访问云安全节点的请求；匹配逻辑为长度等于 长度小于 属于 不属于。
匹配字段为请求方法；字段描述为发起时间 访问云安全节点的请求 方法，如 HEAD、GET、；匹配逻辑为等于 不等于。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.