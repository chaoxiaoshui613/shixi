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

Document: 白山云零信任Access2.0.pdf (part 4/8)

---BEGIN DOCUMENT CHUNK---
活跃数据分布总览为1.5；第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为1；第3列为2022-09-08 19:52:48；第4列为gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0.5；第3列为2022-09-08 19:52:06 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:52:06；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:51:58；第4列为gfds；第5列为zhaoyajing@yundun.com；第6列为非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0；第3列为2022-09-08 19:51:25 gfds；第5列为zhaoyajing@yundun.com 非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为10月25日0:00 10月25日 4:15 10月25日 8:30；登录日志为10月25日12；第3列为2022-09-08 19:51:25；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。

## Access助力便捷混合办公随时随地开展混合办公
以浏览器模式访问服务。Web应用、SaaS应用、RDP、SSH、VNC等
按照原来的服务访问模式。只需提前连接客户端，形成私有通道链路。

## SASE的基石，统一管控：安全+加速
覆盖全球的节点是边缘云的基石，已下沉到城域网，解决全球访问“最后一公里”的问题
1000+全球边缘节点

## 50+Tbps
网络容量
250+
城市
100+
海外运营商
5000亿+ 次 每日处理全球请求数
5000万+ 次 每日阻断CC攻击

## 统一门户精细化集中管控
千人千面：从混乱的个人管理应用，升级为在云端统一门户授权管理。管理方式的升级，从个人管理，转换成由企业统一集中管控。

## 传统方式访问信息系统
• 云上、云下不同服务，需要员工自身手动维护；
• 不同浏览器、不同电脑，存在很大差异；

## 基于Access的统一门户访问
• 企业统一管理，不同用户，不同授权，展示授权界面
• 图形化，自定义，便于应用访问
• 信息存储于云端，无需用户手动保存

## Access助力便捷混合办公
▲Pad办公

## 统一应用管理
• 自托管应用、协议应用、SaaS应用，统一界面，随时增删应用、添加/删除授权

## 统一通路管理
• 多数据连接器，统一管理多数据中心（多云、混合云、多私有数据中心）

## 统一权限管理
• 分组等，按用户权限，授权应用，未授权不可访问

## 统一平台加固安全
• WAF、抗DDoS、SDK服务

## 统一审计管理
• 操作日志、访问日志、登录日志。联动SIEM处理

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.