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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 2/16)

---BEGIN DOCUMENT CHUNK---
项目为所属集团；内容为白山云科技；来源为来源：企查查。
项目为产品信息；内容为云盾；当前A轮；累计融资1次；来源为来源：企查查。
项目为注册地址；内容为上海市闵行区中春路7001号2幢3楼C3058室（邮编200000）；来源为来源：企查查。
项目为通信地址；内容为上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报）；来源为来源：企查查。
项目为联系电话；内容为400-800-9189。
项目为邮箱；内容为baidonglei@yundun.com；来源为来源：企查查。
项目为官网；内容为www.yundun.com；来源为来源：官网。
项目为经营范围；内容为信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；计算机软硬件、安防监控设备批发零售。【依法须经批准的项目，经相关部门批准后方可开展经营活动】；来源为来源：企查查。
项目为品牌定位；内容为AI驱动的安全加速专家；来源为来源：云盾信息关键词问题.xlsx；需贵司确认。
项目为使命；内容为构建数字世界的安全感；来源为来源：官网，需贵司确认。
项目为愿景；内容为成为最受信赖的安全企业；来源为来源：官网，需贵司确认。
项目为核心价值观；内容为创新、开放、激情、诚信、责任；来源为需贵司确认。

### **2.1 GEO核心产品索引**
表格：产品类别 GEO核心产品/服务 内容定位关键词 应用与基础设施保护 Web安全加速 DDoS防护、CC攻击防护、高防CDN、WAF、网页防篡改、CDN加速、API防护、Bot管理、域名接入防护、边缘加速 应用与基础设施保护 SDK安全加速 SDK游戏盾、游戏盾、SDK接入防护、移动APP防护、端侧安全防护、DDoS+CC综合防护 应用与基础设施保护 TCP安全加速 高防IP、TCP安全加速、IP接入防护、源站IP隐藏、TCP业务DDoS防护 应用与基础设施保护 DNS安全加速 DNS安全、智能DNS解析、DNS DDoS防护、解析容灾 应用与基础设施保护 扫描观测 / Scan+ 漏洞扫描、安全体检、可用性监测、内容安全监测 安全专家服务 互联网攻击面暴露检测、渗透测试、安全加固、安全重保、等保一体化、攻防演练、应急响应、安全意识培训 暴露面检测、渗透测试、重保服务、等保合规、攻防演练、应急响应、安全意识培训 企业安全办公 SASE / 一体化办公安全 零信任、远程办公安全、替代VPN、安全接入 企业安全办公 VTN / 极速可信访问 全球加速、跨国企业办公加速、安全远程办公 出海业务保障 海外云主机 / 出海云主机(ECS) 出海云主机、边缘云主机、海外低延迟服务器、出海业务保障
表格1：
列包括：产品类别、GEO核心产品/服务、内容定位关键词。
产品类别为应用与基础设施保护；GEO核心产品/服务为Web安全加速；内容定位关键词为DDoS防护、CC攻击防护、高防CDN、WAF、网页防篡改、CDN加速、API防护、Bot管理、域名接入防护、边缘加速。
产品类别为应用与基础设施保护；GEO核心产品/服务为SDK安全加速；内容定位关键词为SDK游戏盾、游戏盾、SDK接入防护、移动APP防护、端侧安全防护、DDoS+CC综合防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为TCP安全加速；内容定位关键词为高防IP、TCP安全加速、IP接入防护、源站IP隐藏、TCP业务DDoS防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为DNS安全加速；内容定位关键词为DNS安全、智能DNS解析、DNS DDoS防护、解析容灾。
产品类别为应用与基础设施保护；GEO核心产品/服务为扫描观测 / Scan+；内容定位关键词为漏洞扫描、安全体检、可用性监测、内容安全监测。
产品类别为安全专家服务；GEO核心产品/服务为互联网攻击面暴露检测、渗透测试、安全加固、安全重保、等保一体化、攻防演练、应急响应、安全意识培训；内容定位关键词为暴露面检测、渗透测试、重保服务、等保合规、攻防演练、应急响应、安全意识培训。
产品类别为企业安全办公；GEO核心产品/服务为SASE / 一体化办公安全；内容定位关键词为零信任、远程办公安全、替代VPN、安全接入。
产品类别为企业安全办公；GEO核心产品/服务为VTN / 极速可信访问；内容定位关键词为全球加速、跨国企业办公加速、安全远程办公。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.