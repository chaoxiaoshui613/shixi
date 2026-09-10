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

Document: Web安全加速操作手册.pdf (part 11/11)

---BEGIN DOCUMENT CHUNK---
## 5.6.3. 缓存预热
展示预热刷新任务进度及详情

## 5.7. 统计报表
登录云盾控制台，选择【云安全加速—Web 安全加速—统计报表】
表格：项目 监控指标 可选时间 流量带宽 命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询） 今天、昨天、7天、自定义30天内 访问分析 总请求数、加速请求数、独立IP个数、页面浏览量 今天、昨天、7天、自定义30天内 请求分布 浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5 今天、昨天、7天、自定义30天内 状态码分析 状态码总数、错误码总数、错误率 今天、昨天、7天、自定义30天内 热点分析 热门 URLTOP20、热门 referer TOP20 今天、昨天、7天、自定义30天内 漏洞入侵分析 攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件 今天、昨天、7天、自定义30天内 CC 攻击分析 攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图 今天、昨天、7天、自定义30天内 Bot 面板 请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析 今天、昨天、7天、自定义30天内 精准访问控制 命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表 今天、昨天、7天、自定义30天内 可视化推演 实时展示 WAF 攻击数据
表格1：
列包括：项目、监控指标、可选时间。
项目为流量带宽；监控指标为命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询）；可选时间为今天、昨天、7天、自定义30天内。
项目为访问分析；监控指标为总请求数、加速请求数、独立IP个数、页面浏览量；可选时间为今天、昨天、7天、自定义30天内。
项目为请求分布；监控指标为浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5；可选时间为今天、昨天、7天、自定义30天内。
项目为状态码分析；监控指标为状态码总数、错误码总数、错误率；可选时间为今天、昨天、7天、自定义30天内。
项目为热点分析；监控指标为热门 URLTOP20、热门 referer TOP20；可选时间为今天、昨天、7天、自定义30天内。
项目为漏洞入侵分析；监控指标为攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件；可选时间为今天、昨天、7天、自定义30天内。
项目为CC 攻击分析；监控指标为攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图；可选时间为今天、昨天、7天、自定义30天内。
项目为Bot 面板；监控指标为请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析；可选时间为今天、昨天、7天、自定义30天内。
项目为精准访问控制；监控指标为命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表；可选时间为今天、昨天、7天、自定义30天内。
项目为可视化推演；监控指标为实时展示 WAF 攻击数据。

## 5.8. 操作记录
操作记录可以查看 Web 安全加速操作记录，可以通过起止日期、日志关键词查询记录，可以导出查询的记录。

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.