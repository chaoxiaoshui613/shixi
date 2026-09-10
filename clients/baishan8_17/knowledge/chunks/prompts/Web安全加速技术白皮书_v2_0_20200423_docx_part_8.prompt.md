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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 8/11)

---BEGIN DOCUMENT CHUNK---
匹配字段为请求协议；字段描述为访问云安全节点的请求协议，如HTTP、HTTPS、Websocket等；匹配逻辑为属于 不属于。
匹配字段为设备类型；字段描述为访问云安全节点的终端应用类型，如QQ浏览器、微信浏览器、PC浏览器等；匹配逻辑为等于 不等于。
匹配字段为IP类型；字段描述为访问云安全节点的客户端IP的属性，如搜索引擎、合作伙伴、IDC、僵尸网络等；匹配逻辑为等于 不等于。
匹配字段为后缀；字段描述为请求URL的文件名后缀，如jpg、png、css、php等；匹配逻辑为等于 不等于。
匹配字段为服务端口；字段描述为请求的云安全节点的服务器端口，如80，443；匹配逻辑为等于 不等于。
匹配字段为IP请求频率；字段描述为客户端发出请求的频率；匹配逻辑为大于 X秒Y次。
匹配字段为单IP单URL请求频率；字段描述为客户端发出单个URL的请求频率；匹配逻辑为大于 X秒Y次。
匹配字段为源响应状态码；字段描述为源服务器响应的请求状态码，如403，404，405等；匹配逻辑为状态码 等于 X秒Y次 状态码 大于 X秒Y次 状态码 大于等于 X秒Y次。

### **2.5.1 模块说明**
ADS基于独有的乐高松耦合分布式架构，支持ISO三至七层的全链路流量防御，对常见的三至七层DDoS攻击具有很强的防御能力，并通过自学习和特征处置联动有效防御各类变种的DDoS攻击。并且由于其松耦合的架构，各个模块相互独立，不互相影响，支持灵活横向扩展和灾备冗余；各个防御集群收敛聚合管理，方便运维。
ADS解决了传统TCP防护的两大核心痛点：TCP链接中断与TCP反射攻击。
在防御ACK Flood攻击时，依赖特定的防御算法和智能分流架构设计，已经建立连接的TCP连接不会中断。解决了以往在防御ACK Flood攻击时造成用户TCP连接中断，对业务产生影响，特别是一些长连接的场景，游戏、下载等一些业务场景。
黑客利用公网服务器的开放服务进行反射Syn-Ack报文，由于此类攻击具有协议栈行为可以穿透虚假源认证算法，并且公网的开放服务数量庞大将反射源加入黑名单难度很大。YUNDUN ADS特有的客户源站自学习神经元算法，可以识别并且区分客户源站数据包与攻击数据包，有效过滤TCP反射报文。

### **2.5.2.1 工作原理与核心功能**
ADS包含引流模块、黑洞模块、检测防御模块、大数据分析模块。
• 1. **引流模块**
当目的IP流量需要进行清洗时，此模块通过路由通告的方式，将流经上层交换机的流量牵引至ADS进行清洗。支持BGP、OSPF等多种路由协议方式的流量牵引，ADS与上层交换机（路由器）建立BGP或OSPF邻居，ADS向上层交换机（路由器）通告被防护IP的32位路由信息，将被防护IP的流量牵引至ADS进行清洗。如果ADS出现故障，邻居自动断开，被牵引的流量仍可以通过默认路由到达源站。
• 2. **黑洞模块**
虽然ADS可以清洗掉攻击流量保护源站，但当攻击流量带宽达到ADS入向带宽的极限时，仍将导致DDoS攻击成功，源站无法服务。这种情况不仅仅影响单IP，而且影响整个ADS下的所有被防护IP甚至整个ADS所在的机房。黑洞模块将达到一定流量阈值的IP，通过BGP、OSPF路由通告或接口调用的方式，通知上层交换机将此IP黑洞掉。从而达到舍小保大的目的。
• 3. **检测防御模块**
ADS攻击检测防御模块可以对多种攻击进行检测防御，检测防御攻击类型包括：land flood、icmp flood、syn flood、syn-ack flood、tcp反射、ack flood、fin/rst flood、连接耗尽、tcp分片、udp分片、DNS 反射放大等。
通过GEOIP过滤、黑白名单过滤、报文合法性检查、IP信誉库过滤、虚假源IP认证、会话分析等多种方法技术对流量进行层层检查过滤，保证攻击流量能被相应的检测防御算法识别过滤。
• 4. **大数据分析模块**
ADS可以过源IP认证的方式过滤掉所有的虚假源IP的攻击流量，而且还可以通过设置防御阈值，将并发连接数和新建连接数大于特定阈值的源IP加入黑名单。通过设置静态阈值的方式将源IP加入黑名单很容易产生误封的情况，特别是规模庞大的僵尸网络发起的CC攻击，单个IP的并发连接数和新建连接数都很小，通过阈值的方式很难区分攻击IP与正常访客的IP。此时将可疑源IP访问信息输入到大数据分析模块进行分析，大数据分析模块通过多种维度信息进行关联分析，形成IP画像，标记IP的威胁等级，输出IP信誉库。ADS通过匹配IP信誉库，可以精准过滤掉高危IP的攻击流量。增加防御成功率，降低误封率。

### **2.6.2.2 核心功能技术实现**
• - syn flood攻击防御
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.