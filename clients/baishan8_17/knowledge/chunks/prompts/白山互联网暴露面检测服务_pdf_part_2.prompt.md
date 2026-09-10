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

Document: 白山互联网暴露面检测服务.pdf (part 2/4)

---BEGIN DOCUMENT CHUNK---
通过泄露的源代码，可进行代码审计，为攻击提供最新的利用方式（0Day）
首页 | 宪法 | 人大机构 | 栗战书委员长 | 代表大会会议 | 常委会会议 | 委员长会议 | 权威发布 | 立法 | 监督 | 代表对外交往|选举任免 | 法律研究 |理论|机关工作|地方人大|图片|视频|直播| 专题|资料库 |国旗|国歌|国徽
当前位置：首页
中华人民共和国个人信息保护法(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
 对数据泄露进行：监测、预警、研判、应急、防止危害扩大等要求
来源：中国人大网浏览字号：大中小
2021年08月20日16:53:44
ICS 35.030 
CSS L .80
中华人民共和国国家标准GB/T 39204—2022

## 信息安全技术关键信息基础设施安全保护要求
Information security technology— Cybersecurity requirements for critical information infrastructure protection
 最高处以1000万元罚款、吊销营业执照、追究法律责任
《中华人民共和国个人信息保护法》2021年11月1日起实施：
 履行部门具有保护职责，对信息泄露要有汇报、通知、应急、减轻危害等预案
 最高处以5000万元/上一年5%营业额罚款、吊销营业执照、追究法律责任
首页 | 宪选 | 人大机构 | 票战书委员长 | 代表大会会议 | 常要会会议 | 爱员长会议 | 权感发布 | 立法 | 监督 | 代表对外交往 | 选举任免 | 法律研究 | 理论 | 机关工作 | 地方人大 | 图片 | 视频 | 直婚 | 专题 | 资科库 | 国旗 | 国歌 | 国徽
当前位置：首页
中华人民共和国主席令
来源：中国人大网浏览字号：大中小
2021年06月10日17:42:04
第八十四号
《中华人民共和国数据安全法》已由中华人民共和国第十三届全国人民代表大会常务委员会第二十九次会议于2021年6月10日通过，现予公布，自2021年9月1日起施行。
中华人民共和国主席习近平2021年6月10日

## 《关键信息基础设施安全保护要求》2022年10月12日发布，2023年5月1日起实施：
第十章：主动防御，10.1节：收敛暴露面

##  收敛暴露面要求包括：
a） 应识别和减少互联网和内网资产的互联网协议地址、端口、应用服务等暴露面，压缩互联网出口数量
b） 应减少对外暴露组织架构、邮箱账号、组织通信录等内部信息，防范社会工程学攻击；
c） 不应在公共存储空间（例如∶代码托管平台、文库、网盘等）存储可能被攻击者利用的技术文档。例如∶网络拓扑图、源代码、互联网协议地址规划等。

## 互联网暴露面检测服务
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。

## 周期性进行进行暴露面检测服务
检测逻辑和流程

## 专家服务
 疑似泄露代码校验
疑似文档校验
 疑似信息系统校验
信息泄露告警
通过暴露面检测服务，按建议进行暴露面收敛可以指数倍数提升攻击者的攻击成本。

## 影子资产
收敛和关闭

## 疑似和仿冒网站
需对外服务资产
进行关停和下线处置
加入安全防护
敏感信息
发生泄露事件进行快速发现和遏制处置

## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。

## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。

## 三、客户收益
露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+ 暴露 站点 暴
30+高危敏感站点
1000+影子资 产、边界资产
200+ 暴露 邮箱
500+暴露代码

## 关于白山
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。

## 600+ 复合型创新人才
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.