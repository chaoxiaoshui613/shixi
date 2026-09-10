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

Document: 白山YUNDUN安全服务整体介绍.pdf (part 2/6)

---BEGIN DOCUMENT CHUNK---
表格：等级 分级定义 适用系统 白云科技BAISAANC 信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益 OUD不重要系统 第二级 信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全 一般重要系统 第三级 信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害 比较重要系统 斗技BAISH第四级HAN OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害 非常重要系统 第五级 信息系统受到破坏后，会对国家安全造成特别严重损害 极度重要系统
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议
监测采集
组织检测
暴露风险检测
报告和辅导
检测逻辑和流程
本组织
系统／应用
域名
公开网络
二级组织
IP
人员信息
服务报告
隐匿网络
疑似泄露代码校验
代码平台
三级组织
端口
安全建议
疑似文档校验
疑似信息系统校验
社区
云盘
定期进行互联网暴露面检测服务，根据建议进行暴露面收敛，可有效提升黑客攻击成本
系基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性
以企业IT资产为核心，提供全面、快速、精准的漏洞扫描及风险监测服务，帮助企业持续地发现暴露在互联网边界上的常见安全风险。
渗透测试服务：通过模拟黑客入侵方式，以人工测试为主，以工具为辅，在保证整个渗透测试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提升服务安全能力
一站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务
表格1：
列包括：等级、分级定义、适用系统。
等级为白云科技BAISAANC；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益；适用系统为OUD不重要系统。
等级为第二级；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全；适用系统为一般重要系统。
等级为第三级；分级定义为信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害；适用系统为比较重要系统。
等级为斗技BAISH第四级HAN；分级定义为OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害；适用系统为非常重要系统。
等级为第五级；分级定义为信息系统受到破坏后，会对国家安全造成特别严重损害；适用系统为极度重要系统。

## 钓鱼网站发现服务
发现内容：钓鱼网站、仿冒网站、侵权网站、诈骗网站等
发现手段：IP侦测、反查侦测、搜索侦测、 域名侦测、举报侦测、衍生侦测等

## 钓鱼网站关停服务
关停内容：定位追踪、调查取证、渠道投诉、 网站关停、持续监控、关停统计等
关停手段：域名冻结、停止解析、删除托管、页面替换等

## 仿冒APP发现服务
发现内容：仿冒APP、侵权APP、二次打包APP、木马APP、诈骗APP等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等

## 仿冒APP下架服务
下架内容：调查取证、渠道投诉、应用下架、持续监控、下架统计等
下架手段：页面关闭、文件删除、内容更正、官方替换等

## 钓鱼公众号监测服务
发现内容：微信公众号、小程序、支付宝生活号、快手抖音账号等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等

## 钓鱼公众号冻结服务
冻结内容：调查取证、渠道投诉、平台冻结、持续监控、冻结统计等
冻结手段：账号冻结、账号更正、内容删除、内容替换等

## 网络钓鱼攻击侦测服务
针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固
基线检查
主机基线 / 中间件基线 / 数据库基线 / 网络设备配置基线
服务报告撰写
安全巡检&加固服务
日志审计
安全事件处理/潜在威胁识别分析
攻击面梳理
安全问题整改加固
服务报告解读
安全扫描
Web扫描 / 主机扫描 / 端口探测
周期性巡检加固
驻场巡检加固
应急巡检加固
攻防演练／重保巡检加固
模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力
重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生

## 目标梳理
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.