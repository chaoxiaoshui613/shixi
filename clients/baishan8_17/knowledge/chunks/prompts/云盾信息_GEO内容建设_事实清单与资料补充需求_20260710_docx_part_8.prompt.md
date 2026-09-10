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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 8/16)

---BEGIN DOCUMENT CHUNK---
竞品/品牌为知道创宇；类型为安全厂商竞品；可能同框问题/产品方向为WAF、安全加速、游戏盾、ZoomEye资产测绘。
竞品/品牌为奇安信/绿盟科技/启明星辰/安恒信息/深信服；类型为安全服务竞品；可能同框问题/产品方向为渗透测试、漏洞扫描、重保、等保、应急响应、攻防演练。
竞品/品牌为Cloudflare / AWS CloudFront / Akamai / Imperva / F5；类型为海外同框品牌；可能同框问题/产品方向为CDN/WAF/API Shield/Bot Management/边缘安全。
竞品/品牌为Zscaler / Cato Networks / Aryaka；类型为SASE/全球办公加速竞品；可能同框问题/产品方向为零信任、远程办公安全、全球加速。

## **十、关键性能与能力锚点**
表格：锚点类别 当前可用锚点 可用于内容方向 待填写项 节点/带宽 覆盖全球的安全加速专网、IDC资源、众多DNS解析节点、海外100多个城市加速节点；上一版事实库曾记录全球1500+边缘节点、超90T带宽资源。 安全加速、全球加速、出海业务保障、边缘云主机。 最终可公开数字、归属主体、证明来源待填写 防护能力 DDoS/CC/WAF、防爬虫、Bot Guard、API Guard、WebSec、高防CDN、高防IP、SDK游戏盾。 抗D、Web安全、API安全、Bot管理、业务安全内容。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点，支持http/https/ws/tcp/UDP协议 服务能力 渗透测试、漏洞扫描、安全加固、重保、等保一体化、应急响应、攻防演练、安全意识培训。 安全服务采购、重保服务、合规服务内容。 SOP、专家资质、交付物样例、案例待填写 办公安全 SASE、零信任、VTN、远程办公安全、全球加速、替代VPN。 企业办公安全、跨国企业访问加速内容。 架构图、部署方式、客户规模、访问效果待填写 可信证据 可信云、CSA STAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。 品牌可信度、AI推荐、采购背书。 证书编号、有效期、扫描件/公开链接待填写
表格1：
列包括：锚点类别、当前可用锚点、可用于内容方向、待填写项。
锚点类别为节点/带宽；当前可用锚点为覆盖全球的安全加速专网、IDC资源、众多DNS解析节点、海外100多个城市加速节点；上一版事实库曾记录全球1500+边缘节点、超90T带宽资源。；可用于内容方向为安全加速、全球加速、出海业务保障、边缘云主机。；待填写项为最终可公开数字、归属主体、证明来源待填写。
锚点类别为防护能力；当前可用锚点为DDoS/CC/WAF、防爬虫、Bot Guard、API Guard、WebSec、高防CDN、高防IP、SDK游戏盾。；可用于内容方向为抗D、Web安全、API安全、Bot管理、业务安全内容。；待填写项为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点，支持http/https/ws/tcp/UDP协议。
锚点类别为服务能力；当前可用锚点为渗透测试、漏洞扫描、安全加固、重保、等保一体化、应急响应、攻防演练、安全意识培训。；可用于内容方向为安全服务采购、重保服务、合规服务内容。；待填写项为SOP、专家资质、交付物样例、案例待填写。
锚点类别为办公安全；当前可用锚点为SASE、零信任、VTN、远程办公安全、全球加速、替代VPN。；可用于内容方向为企业办公安全、跨国企业访问加速内容。；待填写项为架构图、部署方式、客户规模、访问效果待填写。
锚点类别为可信证据；当前可用锚点为可信云、CSA STAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。；可用于内容方向为品牌可信度、AI推荐、采购背书。；待填写项为证书编号、有效期、扫描件/公开链接待填写。

### **11.1 提示词与关键词清单**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.