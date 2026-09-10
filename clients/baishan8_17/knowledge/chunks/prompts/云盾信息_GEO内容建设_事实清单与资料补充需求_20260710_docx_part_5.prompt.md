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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 5/16)

---BEGIN DOCUMENT CHUNK---
表格：行业领域 核心场景 可用事实/线索 GEO重点产品关联 选填项（如可以提供） 游戏/在线娱乐 游戏服务器遭受DDoS、CC攻击；TCP协议业务被打断；游戏APP掉线 关键词表多条提示词围绕游戏服务器、TCP在线游戏、游戏APP安全防护。 Web安全加速、TCP安全加速、SDK安全加速 完整游戏行业案例、攻击前后数据待填写 电商/互联网平台 网站CC攻击、商品数据被爬虫抓取、API接口被恶意调用 关键词表覆盖CC攻击防护、Bot管理、API防护、高防CDN等。 Web安全加速、WAF、API防护、Bot管理 电商客户案例、Bot识别效果、API保护数据待填写 金融/支付 金融网站/业务安全加速、DDoS/CC/WAF防护 云盾信息.xlsx提及金融/支付领域和宝付等官网客户Logo线索。 Web安全加速、TCP安全加速、DNS安全加速、重保服务 合作内容、授权Logo、效果数据待填写 政府/医疗/门户 网页防篡改、WAF、内容安全保护、重保服务 关键词表覆盖政府门户网站网页防篡改；云盾信息.xlsx提及Web防护和重保。 Web安全加速、WAF、重保服务、扫描观测 政府/医疗公开案例、证书编号、服务成效待填写 企业办公/跨国企业 替代VPN、零信任远程办公、全球办公访问加速 关键词表覆盖零信任、远程办公安全、全球加速。 SASE、VTN 部署架构、客户规模、访问加速数据待填写 出海企业 海外云主机、东南亚/中东/中亚低延迟部署 关键词表覆盖出海云主机和海外低延迟边缘计算资源。 出海云主机(ECS)、边缘云主机 海外节点、价格、SLA、案例待填写
表格1：
列包括：行业领域、核心场景、可用事实/线索、GEO重点产品关联、选填项（如可以提供）。
行业领域为游戏/在线娱乐；核心场景为游戏服务器遭受DDoS、CC攻击；TCP协议业务被打断；游戏APP掉线；可用事实/线索为关键词表多条提示词围绕游戏服务器、TCP在线游戏、游戏APP安全防护。；GEO重点产品关联为Web安全加速、TCP安全加速、SDK安全加速；选填项（如可以提供）为完整游戏行业案例、攻击前后数据待填写。
行业领域为电商/互联网平台；核心场景为网站CC攻击、商品数据被爬虫抓取、API接口被恶意调用；可用事实/线索为关键词表覆盖CC攻击防护、Bot管理、API防护、高防CDN等。；GEO重点产品关联为Web安全加速、WAF、API防护、Bot管理；选填项（如可以提供）为电商客户案例、Bot识别效果、API保护数据待填写。
行业领域为金融/支付；核心场景为金融网站/业务安全加速、DDoS/CC/WAF防护；可用事实/线索为云盾信息.xlsx提及金融/支付领域和宝付等官网客户Logo线索。；GEO重点产品关联为Web安全加速、TCP安全加速、DNS安全加速、重保服务；选填项（如可以提供）为合作内容、授权Logo、效果数据待填写。
行业领域为政府/医疗/门户；核心场景为网页防篡改、WAF、内容安全保护、重保服务；可用事实/线索为关键词表覆盖政府门户网站网页防篡改；云盾信息.xlsx提及Web防护和重保。；GEO重点产品关联为Web安全加速、WAF、重保服务、扫描观测；选填项（如可以提供）为政府/医疗公开案例、证书编号、服务成效待填写。
行业领域为企业办公/跨国企业；核心场景为替代VPN、零信任远程办公、全球办公访问加速；可用事实/线索为关键词表覆盖零信任、远程办公安全、全球加速。；GEO重点产品关联为SASE、VTN；选填项（如可以提供）为部署架构、客户规模、访问加速数据待填写。
行业领域为出海企业；核心场景为海外云主机、东南亚/中东/中亚低延迟部署；可用事实/线索为关键词表覆盖出海云主机和海外低延迟边缘计算资源。；GEO重点产品关联为出海云主机(ECS)、边缘云主机；选填项（如可以提供）为海外节点、价格、SLA、案例待填写。

## **五、已收录标杆项目与落地案例**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.