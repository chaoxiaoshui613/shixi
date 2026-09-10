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

Document: 安全加速SDK产品介绍v20210326.pptx (part 1/3)

---BEGIN DOCUMENT CHUNK---
（文档开头）
• - **安全加速SDK产品介绍**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **DDoS攻击现状**
黑客
控制器
肉鸡
用户
客户端
服务器
**01**
**02**
**03**
**04**
**大流量攻击常态化**
• - 2018年3月一起Memcached DDoS攻击，峰值达1.7 Tbps标志着DDoS攻击T级时代已经来临。
**CC攻击越来越精细化**
• - IDC、PC、IoT、移动端，深度模拟业务数据发起攻击；
• - 低频攻击防御难度大。
**游戏行业仍然为DDOS首先对象**
• - 游戏行业依然是DDoS攻击的首选对象，其中手机游戏是主要攻击目标。
**攻击服务高度自动化**
• - DDOS黑色产业链快速演进，攻击服务平台化、自助化，几秒内可实现超大流量攻击。
• - **传统防护方案**

## **基于高防IDC的防护方案**
**防护特点**
• - 基于高防IDC防护方案，以IDC为中心，单点服务能力有上限；
• - 进攻方有明确目标；
• - 防守方通过肉搏的方式对抗，攻击有多大，就储备多大的带宽资源。
• - **传统防护方案**

## **基于高防SAAS的防护方案**
**防护特点**
• - 基于SAAS云平台，防护前置到边缘防护节点；
• - 通过反向代理方式，隐藏被保护对象，进攻方无法获知攻击目标，实现了替身式云防护；
• - 攻击全部牵引到防御节点，依赖于节点池、调度系统、人机识别算法。
• - **传统防护不足**
**防护节点有限，单节点防护能力有限**
• - 防护节点数量有限，攻防资源严重不对等；
• - 抗海量攻击能力有限，大攻击情况下，节点稳定性差；
• - 节点调度分配集中化，节点宕机切换延迟高，对客户业务影响面大；
**DDoS被动挨打**
**DDoS资源军备竞赛**
**防护方法单一、防护成本高**
• - CC粗颗粒度防护，依赖人工设置防护策略，漏防、误防严重；
• - 防护能力依赖带宽大小和清洗能力，防护成本高；
**DNS解析风险高**
• - DNS解析生效慢，缓存机制下节点切换延迟高；
• - 通过DNS解析，节点被暴露，更有DNS解析劫持、查询攻击风险；

## **防御思路演进**
• - 实现了源服务器隐藏，云防护节点可以隐藏么？
• - 如何打破资源对抗的防御瓶颈？
• - 有没有一种方法可以取代DNS？
• - 如何进一步提升防御精准度？
**基于SDK的防护方案**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **产品功能**
**产品定位**
基于端边云一体化架构，解决PC客户端、移动端、IoT新场景下的DDoS/CC攻击和业务安全问题。
**产品功能**
**设备风险识别**
精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行，提供精准访问控制能力
**链路加密和可信通信**
高强度动态加密算法实现一机一密，一链一密，加密隧道保证数据传输安全，黑客无法抓包获取业务相关数据，无法做任何伪造和重放攻击请求
**全网安全加速**
全球 1000+多云BGP分布式节点，实现就近网络节点接入，结合智能选路、弱网加速、UDP多路传输、全球加速、拥塞调度等技术，确保服务超低延时和高可靠性
**智能调度**
融合风控、网络状态等多维度数据，智能分组调度、拥塞调度，取代DNS解析，无解析延迟，支持基于SDK的设备粒度调度，按需定制调度策略
典型客户
集结号游戏
上海互联网医院
• - **技术架构**
以全新算法、终端风险检测、大数据分析技术、海量分布式节点为基础，为游戏、金融、电商等行业APP应用推出的端安全解决方案。
**原生APP**
**IOS 安卓 Win**
**SDK**
**环境检查**
**数据加密**
**应用检查**
**数据混淆**
**业务安全**
**安全加固**
**链路加密**
**可信访问**
**1机1密**
**1链1密**
DDoS流量清洗
流量压制
黑洞牵引
……
**融合边缘平台**
**智能调度**
**节点资源池**
**加速节点池**
**高防节点池**
**业务系统**
**业务服务器**
**实时分析**
**云平台**
**配置管理**
**运营分析**
**智能分析**
**链路质量**
**实时监控**
**攻击定位**
**拆分调度**
**......**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.