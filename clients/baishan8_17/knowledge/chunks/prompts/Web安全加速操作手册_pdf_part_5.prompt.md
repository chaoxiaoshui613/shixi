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

Document: Web安全加速操作手册.pdf (part 5/11)

---BEGIN DOCUMENT CHUNK---
## 5.1.4.5.自定义 HTTP 响应头
设置 HTTP 响应头中的 header 信息，目前已预设9 个HTTP 请求参数且支持自定义HTTP响应头；

## 5.1.4.6.500 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
500页面定制 
当启用自定义 HTML 模式，可以通过编辑 HTML 代码自定义500页面，代码中不能包含JS

## 5.1.4.7.502/504 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
502 /504 页面定制

## 5.1.4.8.公益 404
定制专属 404 页面，当前支持默认源站错误页面、自定义 HTML、公益404；

## 5.1.5. 应用安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【应用安全】；

## 5.1.5.1.漏洞攻击防护
基于大数据人工智能攻击识别引擎，可防御 SQL 注入、XSS 攻击、恶意扫描等各种漏洞攻击。同时通过访客行为和安全大数据分析，深层次拦截 WebShel。可以在左上角下拉菜单栏里选择更换防护模式。

## ➢ 模式分为观察模式、拦截模式和封禁模式
观察模式：实时检测分析攻击，但不对攻击进行拦截
拦截模式：发现有攻击时，YUNDUN 进行实时拦截
封禁模式：发现有攻击时，YUNDUN 进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中
➢ 等级分为普通和严格
普通：较为宽松，基本无误防
严格：严格检查，综合多方面因子，可能导致误防
当您发现在严格模式下存在较多误拦截，或者业务存在较多不可控的用户输
智能算法模型，深度检测系统中存在的网站后门
入（例如富文本编辑器、技术论坛等），建议您选择普通模式
当您需要更严格地防护 SQL注入、命令执行、路径穿越时，建议您选择严格模式。
注：Web安全加速-体验版仅支持观察模式，且不支持开启 AI 引擎；
漏洞攻击防护 基于大数据人工智能攻击识别引警，可防御SOI注入 XSS攻击，恶意扫描等各种漏洞攻击，同时通过访客行为和安全大数据分 
析，深层次拦截WebShel 
如需具体配置，请跳转至精准访问控制 
1. 模式分为观察模式、拦截模式和封禁模式 观察模式 
观察模式：实时检测分析攻击，但不对攻击进行拦截 拦截模式 
拦截模式：发现有攻击时，YUNDUN进行实时拦截 
封禁模式：发现有攻击时，YUNDUN进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中 
2. 等级分为普通和严格 
普通：较为宽松，基本无误防 
严格：严格检查，综合多方面因子，可能导致误防 
当您发现在严格模式下存在较多误拦载，或省业备存在较多不可控的用户输入（例如富文本编报器，技术论坛等），建议您选择普通模式 
等级选择 普通 9 严格 
AI引擎

## 5.1.5.2.WebShell
智能算法模型，深度检测系统中存在的网站后门。

## 5.1.5.3.Web 蜜网
依多年攻防实战经验，推出了针对高风险攻击者使用的工具及其攻击手法的诱捕技术，同时支持多种实施部署方案。
开启 Web密网，选择开启模式，根据提示填写内容。

## 5.1.5.4.WAF 拦截页面定制
定制专属WAF拦截页面，不开启是默认使用Web安全加速提供的拦截页面。
WAF拦截页面定制 定制专属WAF拦截页面，不开启是默认使用Web应用防火墙提供的拦截页面 默认YUNDUN错误页面 
当启用自定义HTML模式，可以通过编辑HTML代码自定义拦截页面，代码中不能包含JS 默认YUNDUN错误页面

## 5.1.6. 内容安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【内容安全】；

## 5.1.6.1.网站快照
分区域、分时间对外提供快照访问控制，强烈建议在敏感时期启用网站快照访问控制，可100%保障内容安全。

## ➢ 创建快照
备份内容支持首页、全站；
支持每日定时抓取页面内容；

## ➢ 快照操作
支持立即刷新、预览、配置、删除网站快照；其中配置支持修改备份内容（首页/全站）、浏览器渲染抓取（需要网站支持浏览器渲染，开启后爬虫会以 JS方式抓取，但需明白，开启后会加大整体爬取时长）、每日定时更新（采取独家智能算法，每日定时抓取页面内容，若抓取失败，访客继续访问时，会再次抓取页面内容）、起始抓取页面、黑名单 URL；

## ➢ 快照使用
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.