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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 3/16)

---BEGIN DOCUMENT CHUNK---
产品类别为出海业务保障；GEO核心产品/服务为海外云主机 / 出海云主机(ECS)；内容定位关键词为出海云主机、边缘云主机、海外低延迟服务器、出海业务保障。

### **2.2 核心产品与服务说明**
表格：产品/服务 定位 核心功能/能力 选填项（如可以提供） Web安全加速 网站与Web业务安全加速核心产品 面向有域名网站/业务，承接DDoS防护、CC攻击防护、WAF、网页防篡改、CDN加速、API防护、Bot管理、隐藏源站与边缘加速等内容方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点 SDK安全加速 移动APP/游戏APP端侧安全防护与加速方案 承接无域名APP、移动端DDoS/CC防护、SDK游戏盾、SDK接入防护、游戏APP防护等问题方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，支持PC、安卓、IOS TCP安全加速 TCP协议业务和固定IP业务高防清洗方案 承接高防IP、TCP安全加速、IP接入防护、源站IP暴露被攻击等问题方向。 支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，90Tbps带宽储备 DNS安全加速 智能DNS解析与DNS安全防护服务 承接DNS解析加速、DNS攻击防护、双栈解析、灾备解析等内容方向。 不是我们的主流产品，我们一般免费提供给客户，可以作为web安全加速的免费增值项 扫描观测 / Scan+ 网站安全体检与漏洞扫描服务 承接漏洞扫描、安全体检、可用性监测、内容安全监测等问题方向。 漏扫的资料已提供 安全专家服务 企业安全评估、重保与应急响应服务体系 承接渗透测试、重保服务、等保合规、攻防演练、暴露面检测、应急响应、安全意识培训等内容方向。 渗透测试服务周期一般2-7天，可加急 SASE / 一体化办公安全 零信任与安全远程办公方案 承接替代VPN、零信任、远程办公安全、安全接入等问题方向。 架构图、部署方式、客户案例、价格口径待填写 VTN / 极速可信访问 全球办公访问加速与可信接入方案 承接跨国企业全球办公加速、全球网络加速、安全接入等问题方向。 产品边界、节点覆盖、SLA、与SASE关系待填写 出海云主机(ECS) 出海业务海外低延迟云主机资源 承接东南亚、中东、中亚等海外部署、海外低延迟服务器、出海云主机等问题方向。 新加坡、香港、东京、蒙古、哈萨克斯坦、乌兹别克斯坦、巴基斯坦、越南阿塞拜疆、阿联酋沙特阿拉伯、阿曼、伊拉克、尼日利亚、肯尼亚、南非、利比亚、美国、澳大利亚、德国、俄罗斯、巴西
表格1：
列包括：产品/服务、定位、核心功能/能力、选填项（如可以提供）。
产品/服务为Web安全加速；定位为网站与Web业务安全加速核心产品；核心功能/能力为面向有域名网站/业务，承接DDoS防护、CC攻击防护、WAF、网页防篡改、CDN加速、API防护、Bot管理、隐藏源站与边缘加速等内容方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点。
产品/服务为SDK安全加速；定位为移动APP/游戏APP端侧安全防护与加速方案；核心功能/能力为承接无域名APP、移动端DDoS/CC防护、SDK游戏盾、SDK接入防护、游戏APP防护等问题方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，支持PC、安卓、IOS。
产品/服务为TCP安全加速；定位为TCP协议业务和固定IP业务高防清洗方案；核心功能/能力为承接高防IP、TCP安全加速、IP接入防护、源站IP暴露被攻击等问题方向。；选填项（如可以提供）为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，90Tbps带宽储备。
产品/服务为DNS安全加速；定位为智能DNS解析与DNS安全防护服务；核心功能/能力为承接DNS解析加速、DNS攻击防护、双栈解析、灾备解析等内容方向。；选填项（如可以提供）为不是我们的主流产品，我们一般免费提供给客户，可以作为web安全加速的免费增值项。
产品/服务为扫描观测 / Scan+；定位为网站安全体检与漏洞扫描服务；核心功能/能力为承接漏洞扫描、安全体检、可用性监测、内容安全监测等问题方向。；选填项（如可以提供）为漏扫的资料已提供。
产品/服务为安全专家服务；定位为企业安全评估、重保与应急响应服务体系；核心功能/能力为承接渗透测试、重保服务、等保合规、攻防演练、暴露面检测、应急响应、安全意识培训等内容方向。；选填项（如可以提供）为渗透测试服务周期一般2-7天，可加急。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.