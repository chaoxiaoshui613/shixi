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

Document: 白山云零信任Access2.0.pdf (part 8/8)

---BEGIN DOCUMENT CHUNK---
几十个部门，建设应用及服务50+，且云上云下，各数据中心比较分散，业务使用由个人自行维护，标准不一

## 实现价值：
• 企业逐步摒弃传统VPN方式远程办公，使用Access进行无感远程办公，员工免升级、维护、零安全风险，效率提升3\~5倍
将企业内部资源由云端统一管控，即可实现云上云下等多数据中心协同，员工无需关注复杂的技术，无需手工

## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。

## 某跨国企业无缝高效跨区域协作
办公无边界，安全零信任

## 某跨国企业无缝高效跨区域协作
轻量级客户端将流量牵引至全球边缘云网络，实现企业海内外应用的高效安全访问
覆盖六大洲、海内外 250+ 城市、1000+节点

## 某农业上市公司零信任整体方案
将企业各类边缘敏捷安全地连接到白山云SASE网络，统一进行智能连接、智能优化、网络控制管理

## 中立云安全
多网：支持与多厂家SD-WAN集成；
• 多云：支持对接多家公有云；
一体化安全：开放生态合作，多个领域合作联动，打造全链路一体化零信任安全体系；

## “管家式”安全服务
7\*24安全专家团队全方位立体护航，提供配置代维服务；
一线安服实战经验积累，服务千家政企客户，获高度认可；

## 定制化业务适配
• 敏捷定制：敏捷开发适配客户业务，保障各类业务接入零信任后的业务办公体验；
品牌呈现：支持定制化门户域名、客户端样式等，提供深度品牌化支持；

## 应用访问加速
总部/分支应用定向访问加速，效果提升50%以上；
全球互联网应用及SaaS服务访问加速，效果提升50%以上；

## 7\*24专家服务
汇聚白山云顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可。
售后服务
产品托管
渗透测试
X重保护航
应急响应
白山云7\*24业务护航，平台级联防联控，敏捷易扩展

## SaaS应用加速
• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问
• 采用白山云自有加密传输协议，全程加密，保障数据安全

## 突尼斯 跨境应用加速
• 跨境应用加速服务，覆盖全球
• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼
• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务

## 2021年可信云，白山云获评：
先进级
广域网用户零信任访问代表厂商
AAA级

## ABISHAN CLOUD
贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获
2021数字化赋能千行百业优秀解决方案
信息化建设服务平台二〇二一年十二月
白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自

## 04关于白山
白山公司情况

## 关于白山
白山成立于2015年，作为国内领先的边缘云服务提供商，白山云科技通过打造面向开发者的可编程边缘网络，提供基于Serverless的中立、安全、快速、强大的混合边缘云服务。边缘云平台围绕基础设施、安全、开发者引擎三大产品线，构建CDN、智能DNS、SD-WAN、内容优化、WAF、DDoS防护、零信任安全接入、NG-SIEM、API全生命周期管理、应用集成编排等核心功能。
目前，我们已建立了遍布全球的边缘网络，超过1000个边缘节点，遍布海内外城市250+，每日处理全球请求数5000亿+，已覆盖互联网、政府、电商、游戏、能源交通、金融、制造、医疗、地产等众多行业，为1000+家企业客户提供安全可靠的高性能服务。

## 数字白山
5G/loT时代，让世界每一台设备都能高质量的连接
8
8地办公：北京、上海、深圳、广州、厦门、贵阳、西雅图、新加坡
700+ 
复合型创新人才结构，包括：各大一线云厂 
商、海外等人
67.6%技术人员占比
400+ 已提交专利申请
203已获得专利
5000亿+每日处理全球请求数5000亿+

## 大型互联网
JUMEI.COM

## Thanks
A 白山云科技BAISHANCLOUD
Copyright © 2015-2022 Baishan. All rights reserved.

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.