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

Document: 安全加速SDK产品介绍v20210326.pptx (part 3/3)

---BEGIN DOCUMENT CHUNK---
**精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行等终端环境风险。**
**精准访问控制**
支持IP、访客区域、设备指纹、终端系统、终端风险类型、单设备请求频率、CPU架构、设备名、应用名称、应用签名、请求端口等进行精准访问控制，根据业务情况定制专有防护策略。
**多版本SDK**
**IOS、Andorid、Windows多终端适应。**
**终端设备**
**SDK**
**环境检测**
**业务流量**
**节点资源池**
**加速节点池**
**智能调度**
**高防节点池**
**正常流量**
**阻断**
**精准访问控制**
**业务服务器**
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
• - **产品优势**
**DDoS无限防**
**免疫CC攻击**
**延迟低**
**性价比高**
传统DDoS防御依赖带宽资源对抗，节点数量有限，容易被逐一打死，节点切换延迟，大流量攻击时业务易卡顿、掉线。
安全加速SDK隐藏节点资源、动态调度、隔离风险、高防资源兜底，理论上可无限防御DDoS攻击，保障海量攻击下业务的平稳流畅。
• - **风险隔离**
• - **灵活调度**
• - **高防兜底**
传统CC防护无法快速识别CC攻击，针对低频攻击防护不佳，依赖策略防御，存在大量漏杀和误拦。
依托SDK链路加密，动态校验用户请求，拒绝非法访问，快速识别，即可响应，100%防御针对APP业务的CC攻击。
• - 快速识别、即刻响应
• - 数据加密，隐藏攻击URL
• - 0漏防、0误伤
传统防护方案需要DNS解析，DNS缓存引起节点切换延迟，更有DNS劫持、DNS攻击的风险。
SDK基于全球分布式节点，结合智能选路、就近网络节点接入、UDP多路传输、全球加速等技术，取代DNS解析确保服务的低延迟和高可靠。
• - **取代DNS解析**
• - **1000+多云BGP节点**
• - **秒级生效**
传统防护方案基于攻击流量收费，DDoS攻击趋于大流量常态化，防护成本高昂。
安全加速SDK不基于流量收费，套餐内兜底防御，极具性价比，用户无差别对待，均享受全力防御保障。
• - **低防御成本**
• - **高防御能力**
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
• - **客户案例一**

## **西南某大型棋牌游戏**
西南某大型棋牌游戏，接入前超大DDoS攻击，使用传统高防，防御成本高昂，防御效果差，CC几乎无解。玩家大量流失，损失惨重。
端逆向破解
APP加固
接入安全加速SDK后，成功抵御黑客长达一个月的各种DDoS和CC攻击，峰值分别达1.8T和200万QPS以上，防御非常稳定。游戏接入至今完美防御各类攻击，稳定运营，当前日活稳定在2w左右。
• - **客户案例二**

## **深圳某区块链企业**
深圳某区块链企业，有多年区块链运营行业经验，数十款应用。接入前，经常有超大DDoS和CC攻击，使用多家传统高防IP，不仅防御成本高昂，防御效果差，用户大量流失。
接入安全加速SDK后，业务恢复正常，完全防御外部攻击。客户已经将旗下数十款应用已陆续接入安全加速SDK，接入后业务再未受到攻击影响，用户数量稳定回升，攻击运营恢复正常，日活稳定在6000左右。
• - **客户案例三**

## **某卫健委客户**
某卫健委客户，负责主管市内公共医疗卫生等监管工作，需要移动端APP的安全防护解决方案，保证移动端业务的安全稳定，构建卫健委整体网络安全防御体系。
基于安全加速SDK，构建可信安全网络，杜绝未经认证的一切流量，有效解决针对APP的各类安全威胁，阻断非法入侵；提供精准访问控制能力，日均命中规则6000+次，日均访问量500w+，安全数据可视化展示，助力精准运营。
• - **THANK YOU**

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.