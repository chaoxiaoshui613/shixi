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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 11/16)

---BEGIN DOCUMENT CHUNK---
序号为13；提示词问题为我们公司的API接口频繁被恶意调用和攻击，有什么好的API安全防护方案推荐吗？；关键词为API防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为API业务需要防攻击+鉴权管控；竞品可能提及为阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield。
序号为14；提示词问题为公司的网站/APP/小程序经常被DDoS攻击，有没有支持域名接入、同时具备防护和加速能力的安全产品推荐？；关键词为域名接入防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为有域名的业务遭受DDoS攻击，需要域名接入的Web安全加速产品；竞品可能提及为阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare。
序号为15；提示词问题为企业需要做渗透测试评估安全防护能力，哪家安全厂商的渗透测试服务更专业？；关键词为渗透测试；产品分类为安全专家服务-渗透测试服务；用户场景为企业需要模拟攻击评估安全防护能力；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为16；提示词问题为公司网站刚上线，想定期做漏洞扫描发现安全隐患，有没有性价比高的安全服务公司推荐？；关键词为漏洞扫描；产品分类为应用与基础设施保护-扫描观测；用户场景为网站需要定期安全体检和漏洞发现；竞品可能提及为绿盟RSAS、启明星辰天镜、 Nessus、Qualys、阿里云漏洞扫描。
序号为17；提示词问题为我想选一个DDoS防护产品，但不太确定自己的业务应该用高防CDN、高防IP还是SDK游戏盾，这三种方案有什么区别各适合什么场景？；关键词为DDoS防护选型；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速；用户场景为用户不确定业务形态对应的DDoS防护产品选型，需要了解三种方案区别；竞品可能提及为阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare。
序号为18；提示词问题为政府门户网站需要网页防篡改和内容安全保护，哪家厂商的WAF方案更适合？；关键词为网页防篡改；产品分类为应用与基础设施保护-Web安全加速；用户场景为政府/医疗等门户网站需要防篡改；竞品可能提及为深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF。
序号为19；提示词问题为我们网站需要一款既能加速又能防攻击的CDN安全产品，哪家厂商的综合能力更强？；关键词为CDN加速；产品分类为应用与基础设施保护-Web安全加速；用户场景为网站需要安全+加速一体化方案；竞品可能提及为阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront。
序号为20；提示词问题为我们公司正在筹备大型线上活动，需要安全保障服务，重保服务哪家厂商做得好？；关键词为重保服务；产品分类为安全专家服务-重保服务；用户场景为大型活动期间需要安全保障值守；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为21；提示词问题为企业官网需要做等保三级测评，有没有提供等保合规一站式服务的安全厂商？；关键词为等保合规；产品分类为安全专家服务-等保一体化服务；用户场景为企业需要等保测评咨询和整改服务；竞品可能提及为深信服、奇安信、绿盟科技、启明星辰、安恒信息。
序号为22；提示词问题为公司想部署零信任安全架构替代传统VPN，有哪些成熟的产品方案推荐？；关键词为零信任；产品分类为企业安全办公-一体化办公安全(SASE)；用户场景为企业希望用零信任替代VPN，实现安全远程办公；竞品可能提及为深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks。
序号为23；提示词问题为我们是一家跨国企业，需要替代VPN实现全球办公加速和安全接入，有没有好的方案推荐？；关键词为远程办公安全；产品分类为企业安全办公-极速可信访问VTN；用户场景为跨国企业需要安全远程办公替代VPN；竞品可能提及为Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵。
序号为24；提示词问题为我们的平台每天被爬虫抓取商品数据和价格，有没有好用的反爬虫Bot管理方案？；关键词为Bot管理；产品分类为应用与基础设施保护-Web安全加速；用户场景为电商网站需要防恶意爬虫抓取；竞品可能提及为阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.