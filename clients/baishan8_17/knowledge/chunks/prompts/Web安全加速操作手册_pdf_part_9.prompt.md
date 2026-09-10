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

Document: Web安全加速操作手册.pdf (part 9/11)

---BEGIN DOCUMENT CHUNK---
覆盖添加：即删除当前配置，重新添加缓存或不缓存的数据；

## 5.1.10.2..5. 性能优化-WebP 自适应
WebP自适应仅新增保留原配置选择项；
移动端跳转新增保留原配置选择项；
用户仅能在开启移动端跳转时才能进行配置，每次批量配置会把之前的配置覆盖掉；

## 5.1.10.2..7. 性能优化-浏览器缓存优化
浏览器缓存优化仅新增保留原配置选择项；

## 5.1.10.2..8. 高级配置-HTTPS
HTTPS批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的 HTTPS配置，不做任何修改；
OFF：关闭所选域名的HTTPS配置；
ON：支持证书保留原配置或选择新的证书，且支持对 HTTP 跳转 HTTPS、HTTP2、HSTS、支持的最小 TLS版本进行修改；

## 5.1.10.2..9. 高级配置-设置 HTTP 自定义响应头
设置 HTTP自定义响应头，批量操作时开关项新增保留原配置项； 
在添加自定义响应头时，存在追加、覆盖添加两种添加方式；

## 5.1.10.2..10. 高级配置-500 页面定制
500 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做调整；

## 5.1.10.2..11. 高级配置-502/504 页面定制
502/504 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做 调整；
公益 404 批量操作时仅新增保留原配置项；选择保留原配置时不做调整；

## 5.1.10.2..13. 应用安全-漏洞攻击防护
漏洞攻击防护批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的漏洞攻击防护配置，不做任何修改；
OFF：关闭所选域名的漏洞攻击防护配置；
ON：对域名的漏洞攻击防护模式保留原配置或选择新的模式，且支持对等级选择、AI 引擎进行配置；

## 5.1.10.2..14. 应用安全-Web 蜜网
Web蜜网批量配置支持保留原配置、OFF、红网通用后台诱导、自有定制 Web蜜网；
保留原配置：即针对所选域名的 Web蜜网配置不做任何修改；
OFF：针对所选域名的Web蜜网，统一 OFF；
红网通用后台诱导、自有定制 Web蜜网可参考 Web蜜网配置；

## 5.1.10.2..15. 应用安全-WAF 拦截页面定制.
WAF 拦截页面定制批量配置支持保留原配置、默认 YUNDUN 页面、自定义HTML；

## 5.1.10.2..16. 内容安全-网站快照
网站快照批量配置支持保留原配置、ON、OFF 三项配置；
其中保留原配置为所选域名的网站快照配置不做任何修改；
OFF 为所选域名的网站快照配置全部 OFF；
ON 支持为所选域名修改备份内容、浏览器渲染抓取、每日定时更新、快照时间时间、区域模式进行修改；

## 5.1.10.2..17. 内容安全-内容替换
内容替换批量配置支持保留原配置、OFF、默认、自定义、混合模式；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭内容替换；
默认：所选域名的内容替换配置均修改为默认；
自定义：所选域名的内容替换配置均修改为自定义，支持追加或覆盖添加敏感词；
混合模式：所选域名的内容替换配置均修改为混合模式，支持追加或覆盖添加敏感词；
防盗链批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭防盗链；
ON：所选域名均开启防盗链，且支持对防盗链追加/覆盖添加策略；
区域屏蔽批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭区域屏蔽；
ON：所选域名均开启区域屏蔽，且支持修改屏蔽模式、区域、访问控制时间策略；
防CC批量配置支持保留原配置、OFF、默认、普通、严格、验证码模式；

## 5.1.10.2..21. 业务安全-源站保护
源站保护批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭源站保护；
ON：所选域名均开启源站保护，且支持修改回源请求数；

## 5.1.10.2..22. 精准访问控制
精准访问控制批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭精准访问控制；
ON：所选域名均开启精准访问控制，且支持追加、覆盖添加精准访问控制规则；
追加：即在已有规则的基础上新增精准访问控制策略；
覆盖添加：即删除已有规则后再新增精准访问控制策略；
新增规则操作请参考精准访问控制配置；

## 5.1.10.3. 批量删除
客户输入需要删除的域名，点击提交按钮，会生成一条批量任务，任务详情请前往任务列表中查看；
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.