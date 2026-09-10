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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 13/16)

---BEGIN DOCUMENT CHUNK---
表格：序号 关键词 提示词数量 产品分类 竞品可能提及 1 API防护 1 应用与基础设施保护-Web安全加速 阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield 2 Bot管理 1 应用与基础设施保护-Web安全加速 阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management 3 CC攻击防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇 4 CDN加速 1 应用与基础设施保护-Web安全加速 阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront 5 DDoS+CC综合防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云 6 DDoS防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云BGP高防、华为云Anti-DDoS、网宿安全、知道创宇 7 DDoS防护选型 1 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare 8 IP接入防护 1 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP 9 SDK接入防护 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 10 SDK游戏盾 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 11 WAF 1 应用与基础设施保护-Web安全加速 阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰 12 全球加速 1 企业安全办公-极速可信访问VTN Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP 13 出海云主机 1 出海业务保障-出海云主机(ECS) 阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode 14 域名接入防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare 15 安全意识培训 1 安全专家服务-安全意识培训服务 KnowBe4、Cofense、安恒信息、奇安信、绿盟科技 16 应急响应 1 安全专家服务-应急响应服务 绿盟科技、奇安信、启明星辰、安恒信息、360政企安全 17 攻防演练 1 安全专家服务-攻防演练服务 奇安信、绿盟科技、启明星辰、安恒信息、深信服 18 暴露面检测 1 安全专家服务-互联网暴露面检测服务 奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan 19 渗透测试 1 安全专家服务-渗透测试服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 20 游戏盾 2 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾 21 漏洞扫描 1 应用与基础设施保护-扫描观测 绿盟RSAS、启明星辰天镜、Nessus、Qualys、阿里云漏洞扫描 22 等保合规 1 安全专家服务-等保一体化服务 深信服、奇安信、绿盟科技、启明星辰、安恒信息 23 网页防篡改 1 应用与基础设施保护-Web安全加速 深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF 24 边缘加速 1 应用与基础设施保护-Web安全加速 阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿 25 远程办公安全 1 企业安全办公-极速可信访问VTN Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵 26 重保服务 1 安全专家服务-重保服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 27 零信任 1 企业安全办公-一体化办公安全(SASE) 深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks 28 高防IP 2 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿高防IP 29 高防CDN 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云EdgeOne、华为云Anti-DDoS、网宿安全、知道创宇、Cloudflare 30 TCP安全加速 1 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿DDoS清洗、知道创宇
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.