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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 4/16)

---BEGIN DOCUMENT CHUNK---
产品/服务为SASE / 一体化办公安全；定位为零信任与安全远程办公方案；核心功能/能力为承接替代VPN、零信任、远程办公安全、安全接入等问题方向。；选填项（如可以提供）为架构图、部署方式、客户案例、价格口径待填写。
产品/服务为VTN / 极速可信访问；定位为全球办公访问加速与可信接入方案；核心功能/能力为承接跨国企业全球办公加速、全球网络加速、安全接入等问题方向。；选填项（如可以提供）为产品边界、节点覆盖、SLA、与SASE关系待填写。
产品/服务为出海云主机(ECS)；定位为出海业务海外低延迟云主机资源；核心功能/能力为承接东南亚、中东、中亚等海外部署、海外低延迟服务器、出海云主机等问题方向。；选填项（如可以提供）为新加坡、香港、东京、蒙古、哈萨克斯坦、乌兹别克斯坦、巴基斯坦、越南阿塞拜疆、阿联酋沙特阿拉伯、阿曼、伊拉克、尼日利亚、肯尼亚、南非、利比亚、美国、澳大利亚、德国、俄罗斯、巴西。

## **三、核心应用模块**
表格：模块名称 核心功能 技术/内容亮点 选填项（如可以提供） 安全加速与抗D模块 DDoS、CC、高防CDN、高防IP、源站隐藏、Web/TCP/SDK多业务形态防护 覆盖网站、TCP业务、APP/游戏APP等不同接入形态；适合做“高防CDN/高防IP/游戏盾怎么选”内容。 有域名的业务通过修改域名cname解析接入；
没有域名的业务可以参考高防ip或者sdk游戏盾的接入手册 Web应用安全模块 WAF、API防护、网页防篡改、Bot/爬虫管理 承接Web应用层攻击、SQL注入/XSS、恶意爬虫、API滥用等问题。 WAF规则能力、API鉴权/限流能力、Bot识别机制待填写 安全专家服务模块 渗透测试、漏洞扫描、暴露面检测、等保合规、攻防演练、重保、应急响应 适合构建服务型GEO内容和采购选型内容。 服务流程、人员资质、交付物样例待填写 企业办公安全模块 SASE、零信任、VTN、远程办公安全、替代VPN、全球加速 承接企业远程办公、跨国访问、内部应用安全接入等场景。 架构、部署方式、案例待填写 出海业务保障模块 海外云主机、边缘节点、海外访问加速 承接出海企业服务器部署、低延迟访问、跨境业务保障内容。 节点/区域、SLA、价格、合规要求待填写
表格1：
列包括：模块名称、核心功能、技术/内容亮点、选填项（如可以提供）。
模块名称为安全加速与抗D模块；核心功能为DDoS、CC、高防CDN、高防IP、源站隐藏、Web/TCP/SDK多业务形态防护；技术/内容亮点为覆盖网站、TCP业务、APP/游戏APP等不同接入形态；适合做“高防CDN/高防IP/游戏盾怎么选”内容。；选填项（如可以提供）为有域名的业务通过修改域名cname解析接入；
没有域名的业务可以参考高防ip或者sdk游戏盾的接入手册。
模块名称为Web应用安全模块；核心功能为WAF、API防护、网页防篡改、Bot/爬虫管理；技术/内容亮点为承接Web应用层攻击、SQL注入/XSS、恶意爬虫、API滥用等问题。；选填项（如可以提供）为WAF规则能力、API鉴权/限流能力、Bot识别机制待填写。
模块名称为安全专家服务模块；核心功能为渗透测试、漏洞扫描、暴露面检测、等保合规、攻防演练、重保、应急响应；技术/内容亮点为适合构建服务型GEO内容和采购选型内容。；选填项（如可以提供）为服务流程、人员资质、交付物样例待填写。
模块名称为企业办公安全模块；核心功能为SASE、零信任、VTN、远程办公安全、替代VPN、全球加速；技术/内容亮点为承接企业远程办公、跨国访问、内部应用安全接入等场景。；选填项（如可以提供）为架构、部署方式、案例待填写。
模块名称为出海业务保障模块；核心功能为海外云主机、边缘节点、海外访问加速；技术/内容亮点为承接出海企业服务器部署、低延迟访问、跨境业务保障内容。；选填项（如可以提供）为节点/区域、SLA、价格、合规要求待填写。

## **四、行业应用场景**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.