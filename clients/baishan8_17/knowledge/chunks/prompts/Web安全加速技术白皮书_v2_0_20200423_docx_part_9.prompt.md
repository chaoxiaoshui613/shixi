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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 9/11)

---BEGIN DOCUMENT CHUNK---
当ADS检测到某被防御IP 的syn 报文的速率超过阈值后，此IP进入syn flood攻击防御状态，防御syn flood主要分为以下步骤：
• 1. **重传认证**
如果ADS对每个syn数据包都做syn cookie认证的话，当入向攻击带宽非常大的时候，ADS的出向认证带宽也会非常大。因为大部分sys flood攻击都为随机源IP随机端口攻击，不具备重传特性，利用重传特性可以过滤掉大部分的攻击报文。就算攻击报文具备重传特性，在一定的时间内只会对重传的报文做一次syn cookie认证，大大降低了出向的认证带宽。
• 2. **syn cookie认证**
因为有的伪造的syn报文可以突破重传认证，所以需要对syn报文进行syn cookie认证。syn cookie认证分为right seq和error seq两种。
right seq：
error seq：
• 3. **IP信誉库过滤**
当syn报文突破重传认证和syn cookie认证后，可以认为此报文的源IP为一个真实的IP。有的syn flood攻击，是大规模的僵尸网络用真实IP发起的攻击，可以突破重传认证和syn cookie认证，此时通过IP信誉库识别此IP是否为僵尸网络IP，过滤掉僵尸网络IP发起的syn攻击报文。
• 4. **源IP阈值过滤**
有的僵尸网络不在IP信誉库中，大部分僵尸网络IP发送的syn 报文频率都明显高于正常用户IP发起的syn报文频率。可以通过设置源IP阈值，将超过阈值的IP进行限速或者加入黑名单。

### **2.5.1 模块说明**
业务系统在接入一般的云安全服务后，由于所有请求均先跳转到云安全防护节点再根据检测结果回源，所以云安全节点是影响业务连续性和服务质量的关键因素。若云安全节点无法对于请求回源和内容分发做出优化，则业务系统服务质量会受到较大影响，若云安全节点分布不均，或资源不稳定，则会造成业务连续性降低的问题，从而影响原本业务的访问体验。
该问题YUNDUN依靠集团CDN能力的结合得到解决。首先，YUNDUN的资源依附于集团资源能力，集团CDN的资源能力覆盖全球，覆盖全国所有省市运营商，服务质量无明显差异，另外，在东南亚、北美、印度、欧洲，CDN节点也覆盖当地主流运营商，可保证服务质量，全球具备400+边缘节点。
除此之外，YUNDUN的云安全节点还拥有应用于CDN动态加速的链路优化技术和内容优化技术，可依据算法实现TCP防拥塞，并配合动态路由选路以及内容压缩技术共同实现链路优化。因此对于接口或动态内容，平台节点可做到堪比CDN节点的回源优化能力。
另外，对于静态内容，YUNDUN云安全节点也提供精细化Cache能力，可按照客户需求对内容进行缓存，并利用CDN自带的秒刷技术，全网在秒级快速更新内容。

### **工作原理**
假设加速域名为www.demo.com，使用加速服务后，访问流程如下：
• 1. 当终端访客向www.demo.com下的某资源发起请求时，首先向递归DNS（LDNS）发起域名解析请求；
• 2. LDNS检查缓存中是否有www.demo.com的IP地址记录。如果有，则直接返回给终端；如果没有，则向权威DNS查询；
• 3. 当权威DNS解析www.demo.com时，返回域名CNAME 649977d7.demo.com.cname.yunduncdn.com对应IP地址；
• 4. 域名解析请求发送至YUNDUN DNS调度系统，并为请求分配最佳边缘节点IP地址；
• 5. LDNS获取DNS返回的边缘节点IP地址；
• 6. 终端获取边缘节点IP地址；
• 7. 终端向获取的IP地址发起对该资源的访问请求。
如果该边缘节点已缓存该资源，则会将数据直接返回给用户，请求结束。
如果该边缘节点未缓存该资源，则节点向源站发起对该资源的请求。获取资源后，根据控制台自定义配置的缓存策略，将资源缓存至节点。

### **智能调度**
不同区域、不同运营商终端在同边缘节点进行数据交互时，受地理位置、节点质量、运营商等因素影响，导致业务响应缓慢。YUNDUN智能调度系统根据业务系统访客分布、全局边缘节点质量、源站线路、运营商分布、攻击数据等信息结合智能风控调度策略为站点调取最优边缘节点和中心节点资源，解析最优线路，确保房客访问到就近的优质节点，兼顾安全和加速能力。在保证安全的同时，为业务系统提供不受地理位置和网络限制的快速、可靠的访问体验。

### **2.5.2.1 页面加速**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.