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

Document: Web安全加速操作手册.pdf (part 4/11)

---BEGIN DOCUMENT CHUNK---
⚫ 通过上下按钮调整顺序设置缓存优先级，从上往下优先级由高到低。不缓存优先级>缓存优先级(由上往下)
⚫ 忽略请求头中 Cache-Control 和 Pragma：默认开启，忽略本请求头在有缓存的情况下使用缓存响应，而不向源服务器请求
⚫ HTTP / HTTPS 缓存共用：同一份资源文件，HTTP 和 HTTPS 下共用缓存，可提升缓存命中率
⚫ 缓存时忽略 URL 中的参数：控制缓存时是否忽略用户请求 URL 中问号之后的参数，默认情况下不会忽略“？”之后的参数
⚫ 参数顺序识别：可将URL中参数相同，但是顺序不同的资源内容，忽略参数的排序，只缓存一份，可有效提高缓存命中率
⚫ 遵循源站响应头部缓存规则：客户端缓存时间遵循源站设置的生效时长；

## 5.1.3.2.页面压缩
支持对静态文件进行压缩，有效减小用户传输内容大小，优化内容分发效率，目前支持缓存JS、CSS、HTML文件类型。
页面压缩 Gzip压缩网页资源，节约传输内容，提高访问速度，有效改善动态页面的加速支持
à JS css HTML

## 5.1.3.3.WebP 自适应
默认关闭，Web 安全加速节点智能判断浏览器是否支持 WebP，来决定返回
WebP 格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度。
WebP自适应 CDN节点智能判断浏览器是否支持 WebP，来决定返回 WebP格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度，此功能需要相应的资源启用了缓存

## 5.1.3.4.异步加载
默认开启并锁定异步加载功能，该功能使得页面渲染不再因为加载长时间而被阻断。
异步加载使页面的渲染不再因为加载长时间运行的脚本而被阻断

## 5.1.3.5.全链路优化
默认开启并锁定全链路优化功能，该功能优化网站访问链路，提升网站访问 性能。
全链路优化通过大数据网络感知智能调度、TCP优化、路由优化、保障访客--CDN网络--源站最佳链路

## 5.1.3.6.移动端跳转
将来自移动端的请求自动重新定向到指定的 URL，输入带协议头的 URL并开启开关，则可实现移动端跳转功能。
移动端跳转 
将来自移动终端的请求自动重定向到指定的URL 
输入跳转后的URL，以http(https)开头

## 5.1.3.7.永远在线
该功能需配合网站快照使用，该功能开启后，当检测到源站宕机，则立即将网站快照里爬取的网站静态内容对外提供展示，保证网站永远在线。
永远在线 当源站出现宕机，将已存在的网站快照内容提供访客访问。 
请联系商务创建相应快照后，开启本功能
创建网站快照后开启永远在线功能；

## 5.1.3.8.浏览器缓存优化
当网站部署在多台服务器上，建议开启该功能，提升前端性能。
浏览器缓存优化 通过移除请求头中 Entity Tags优化前端性能

## 5.1.4. 高级缓存
【Web安全加速-业务列表】点击【控制台】按钮，进入【高级配置】；

## 5.1.4.1.搜索引擎优化
支持输入指定 IP 让搜索引擎线路访问(如接入方式为 NS，则可直接在云安全加速—DNS 安全加速模块内进行搜索引擎线路的添加)
搜索引擎优化 指定IP让蜘蛛爬取，提高搜索引擎检索效率 
搜索引擎回源IP 更新

## 5.1.4.2.HTTPS
回源配置里添加 HTTPS协议类型加速的域名及源站设置，然后在证书管理模块中上传证书。上传后须在 Web安全加速-业务列表控制台—高级配置—HTTPS版块里选择证书并进行相应配置，方可开启 HTTPS加速。
表格：HTTP 跳转 HTTPS 方式 说明 关闭 不对用户请求进行强制跳转 全量跳转 对所有 HTTP 请求强制重定向为 HTTPS 指定浏览器跳转 仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS
表格1：
列包括：HTTP 跳转 HTTPS 方式、说明。
HTTP 跳转 HTTPS 方式为关闭；说明为不对用户请求进行强制跳转。
HTTP 跳转 HTTPS 方式为全量跳转；说明为对所有 HTTP 请求强制重定向为 HTTPS。
HTTP 跳转 HTTPS 方式为指定浏览器跳转；说明为仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS。

## 5.1.4.3.OCSP Stapling
浏览器需要使用 OCSP 服务检验网站证书的合法性，这里由优化节点获取网站证书的状态，主动推送给浏览器，避免因此造成的用户访问延迟；

## 5.1.4.4.WebSocket
开启开关后，即可支持 WebSocket 协议。
（仅限开通Web安全加速高级版及以上或高防 IP套餐后支持WebSocket）
WebSocket 开启WebSocket服务 开启开关 OFF

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.