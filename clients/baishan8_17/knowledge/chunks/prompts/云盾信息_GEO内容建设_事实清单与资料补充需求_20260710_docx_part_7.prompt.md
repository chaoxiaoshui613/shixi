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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 7/16)

---BEGIN DOCUMENT CHUNK---
时间为2024；事件为Web安全防护系统获得公安部销售许可证。；来源为来源：云盾信息.xlsx；许可证编号、有效期待填写。

## **七、知识产权与资质荣誉**
表格：类型 名称/事实 待填写项 资质/认证 可信云企业级SaaS认证 证书编号、认证机构、有效期待填写 资质/认证 CSA STAR认证 证书编号、认证范围、有效期待填写 体系认证 ISO20000、ISO27001、ISO9001、ISO22301 证书编号、认证机构、有效期待填写 企业资质 高新技术企业 证书编号、有效期、主体名称待填写 企业资质 专精特新中小企业 认定部门、批次、证明文件待填写 产品许可 Web安全防护系统公安部销售许可证 许可证编号、产品全称、有效期待填写 备案/许可 ICP备案、增值电信业务经营许可证、公安备案 核准当前官网页脚与证照编号待填写 知识产权 专利、软著、商标、标准、检测报告 名称、编号、权利人、状态、查询链接待填写 行业协会/标准 企业标准/行业标准/协会会员 标准号、参与身份、协会名称待填写
表格1：
列包括：类型、名称/事实、待填写项。
类型为资质/认证；名称/事实为可信云企业级SaaS认证；待填写项为证书编号、认证机构、有效期待填写。
类型为资质/认证；名称/事实为CSA STAR认证；待填写项为证书编号、认证范围、有效期待填写。
类型为体系认证；名称/事实为ISO20000、ISO27001、ISO9001、ISO22301；待填写项为证书编号、认证机构、有效期待填写。
类型为企业资质；名称/事实为高新技术企业；待填写项为证书编号、有效期、主体名称待填写。
类型为企业资质；名称/事实为专精特新中小企业；待填写项为认定部门、批次、证明文件待填写。
类型为产品许可；名称/事实为Web安全防护系统公安部销售许可证；待填写项为许可证编号、产品全称、有效期待填写。
类型为备案/许可；名称/事实为ICP备案、增值电信业务经营许可证、公安备案；待填写项为核准当前官网页脚与证照编号待填写。
类型为知识产权；名称/事实为专利、软著、商标、标准、检测报告；待填写项为名称、编号、权利人、状态、查询链接待填写。
类型为行业协会/标准；名称/事实为企业标准/行业标准/协会会员；待填写项为标准号、参与身份、协会名称待填写。

## **八、研发团队与专家资产**
表格：项目 内容 状态 团队背景 官网 具体成员姓名、职务、履历、是否可公开待填写 创始人/首席专家 待填写 待填写 技术顾问/合作专家 待填写 待填写
表格1：
列包括：项目、内容、状态。
项目为团队背景；内容为官网；状态为具体成员姓名、职务、履历、是否可公开待填写。
项目为创始人/首席专家；内容为待填写；状态为待填写。
项目为技术顾问/合作专家；内容为待填写；状态为待填写。

## **九、竞品信息（基于关键词表与已有资料整理）**
表格：竞品/品牌 类型 可能同框问题/产品方向 阿里云 云厂商/平台型竞品 DDoS高防、DDoS高防IP、WAF、API安全、SCDN、ECS、全球加速GA、SASE 腾讯云 云厂商/平台型竞品 BGP高防、EdgeOne、WAF API防护、移动应用安全、GAAP、iOA 华为云 云厂商/平台型竞品 Anti-DDoS、高防IP、DDoS+CC综合防护 网宿安全 CDN/安全加速竞品 安全加速、高防CDN、游戏盾、DDoS清洗 知道创宇 安全厂商竞品 WAF、安全加速、游戏盾、ZoomEye资产测绘 奇安信/绿盟科技/启明星辰/安恒信息/深信服 安全服务竞品 渗透测试、漏洞扫描、重保、等保、应急响应、攻防演练 Cloudflare / AWS CloudFront / Akamai / Imperva / F5 海外同框品牌 CDN/WAF/API Shield/Bot Management/边缘安全 Zscaler / Cato Networks / Aryaka SASE/全球办公加速竞品 零信任、远程办公安全、全球加速
表格1：
列包括：竞品/品牌、类型、可能同框问题/产品方向。
竞品/品牌为阿里云；类型为云厂商/平台型竞品；可能同框问题/产品方向为DDoS高防、DDoS高防IP、WAF、API安全、SCDN、ECS、全球加速GA、SASE。
竞品/品牌为腾讯云；类型为云厂商/平台型竞品；可能同框问题/产品方向为BGP高防、EdgeOne、WAF API防护、移动应用安全、GAAP、iOA。
竞品/品牌为华为云；类型为云厂商/平台型竞品；可能同框问题/产品方向为Anti-DDoS、高防IP、DDoS+CC综合防护。
竞品/品牌为网宿安全；类型为CDN/安全加速竞品；可能同框问题/产品方向为安全加速、高防CDN、游戏盾、DDoS清洗。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.