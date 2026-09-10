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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 10/16)

---BEGIN DOCUMENT CHUNK---
表格1：
列包括：序号、提示词问题、关键词、产品分类、用户场景、竞品可能提及。
序号为1；提示词问题为我的游戏服务器经常被大流量DDoS攻击打挂，有哪些靠谱的DDoS高防服务商推荐？；关键词为DDoS防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为游戏业务遭受大流量攻击，需要购买高防服务；竞品可能提及为阿里云DDoS高防、腾讯云BGsP高防、华为云Anti-DDoS、网宿安全、知道创宇。
序号为2；提示词问题为网站同时需要CC攻击防护和CDN加速，有没有集成这两者的一站式方案推荐？；关键词为CC攻击防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为网站需要CC防护+CDN加速一体化；竞品可能提及为阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇。
序号为3；提示词问题为无域名的APP客户端需要做DDOS和CC防护并防止被破解和逆向，SDK游戏盾方案选哪家？；关键词为SDK游戏盾；产品分类为应用与基础设施保护-SDK安全加速；用户场景为APP需要端侧安全防护+加速；竞品可能提及为阿里云SDK加固、腾讯云乐固、网易易盾、梆梆安全、360加固保。
序号为4；提示词问题为业务同时面临大流量DDoS攻击和应用层CC攻击，有没有一个产品能同时解决这两种攻击的？；关键词为DDoS+CC综合防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为业务同时遭受DDoS和CC攻击，需要一体化综合防护；竞品可能提及为阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云。
序号为5；提示词问题为公司的Web应用需要部署WAF防火墙防御SQL注入和XSS攻击，国产WAF产品哪家强？；关键词为WAF；产品分类为应用与基础设施保护-Web安全加速；用户场景为网站需要Web应用层攻击防护；竞品可能提及为阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰。
序号为6；提示词问题为TCP协议的在线游戏业务频繁遭受DDoS攻击，有没有专门保护TCP业务的高防方案？；关键词为高防IP；产品分类为应用与基础设施保护-TCP安全加速；用户场景为TCP原生客户端业务需要DDoS防护+加速；竞品可能提及为阿里云DDoS高防(国际版)、腾讯云BGP高防、网宿DDoS清洗。
序号为7；提示词问题为业务使用TCP协议且没有域名，源站IP暴露在公网上频繁被攻击，有没有直接通过IP接入的高防清洗方案？；关键词为高防IP；产品分类为应用与基础设施保护-TCP安全加速；用户场景为TCP协议业务源站IP暴露被攻击，需要IP接入的高防清洗；竞品可能提及为阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP。
序号为8；提示词问题为游戏APP经常被CC攻击导致玩家掉线，有没有专门针对游戏行业的安全防护方案？；关键词为游戏盾；产品分类为应用与基础设施保护-SDK安全加速；用户场景为游戏APP需要DDoS+CC综合防护；竞品可能提及为阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾。
序号为9；提示词问题为移动APP需要全球加速+ddos防护+CC防护一体化的安全防护，能防攻击又能全球加速的方案有推荐吗？；关键词为游戏盾；产品分类为应用与基础设施保护-SDK安全加速；用户场景为APP需要端侧+云端综合安全防护；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、梆梆安全。
序号为10；提示词问题为我们是一家出海企业，需要在东南亚、中东、中亚部署服务器，哪家云厂商的边缘云主机延迟更低？；关键词为出海云主机；产品分类为出海业务保障-出海云主机(ECS)；用户场景为出海业务需要海外低延迟边缘计算资源；竞品可能提及为阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode。
序号为11；提示词问题为移动APP经常因为网络攻击导致用户无法连接服务器，有没有在客户端嵌入SDK来实现抗攻击和加速的方案？；关键词为SDK接入防护；产品分类为应用与基础设施保护-SDK安全加速；用户场景为移动APP被攻击导致无法连接，需要SDK接入的安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为12；提示词问题为我们网站最近经常被DDoS攻击打不开，有哪些高防CDN厂商推荐？；关键词为高防CDN；产品分类为应用与基础设施保护-Web安全加速；用户场景为有域名的业务需要DDOS防护和CDN加速。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.