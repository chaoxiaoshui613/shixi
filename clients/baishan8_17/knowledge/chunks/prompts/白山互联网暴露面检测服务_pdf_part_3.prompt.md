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

Document: 白山互联网暴露面检测服务.pdf (part 3/4)

---BEGIN DOCUMENT CHUNK---
64.6%
技术人员占比

## 10地办公
贵阳（总部） 上海（YUNDUN）
北京、厦门、深圳、广州、成都、长沙、
西雅图、新加坡

## 科研实力与行业影响
510+
270+
已提交专利申请
已获得专利
80+
计算机软件著作权
• 2017年，白山云被认定为国家高新技术企业
• 白山云为开源数据可视化套件Grafana贡献核心代码

## 认证资质
• ISO 27001 信息安全管理体系认证
• ISO 27017 云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018 个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证

## 屡获权威认证
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
• SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
• 入选 IDC 首次发布的边缘云报告-《中国边缘云研究2021》
• 2021年荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 入选“2020年度中国 互联网百强 企业”
• 2019年起，连续4年蝉联工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续3年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
• 在历年国家级、世界级重大活动期间，提供网络安全保障服务。
• 在2022年 网络安全攻防实战演练 中，为20余家企事业单位及政府部门一站式解决方案，保障客户在攻防演练期间 “零事故”。

## 来自客户的认可
##

## 表扬信
##
##
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升；进一步提升了我部政府网站的安全性和稳定性。据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB 安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度。在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟、帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！
seal
事付部信中心
11010519422
##

## 感谢信
任务已圆满完成，建党百年庆视活动政治性强，保障任务重，安全责任大，贵公司作为央视国的技术服务商、积极派出精兵强将，精心组织筹备，为央视网提供了强有力的支撑服务。最终按时保质完成了各项技术保障任务，尤其是由江桂林、胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，寿现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励。
积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧、售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万法、牛朝倩、安全专家陈伟豪等同志表现出了高度的责任感和专
在此、对你公司上述同志精淇的业务水平和认真的工作态度提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望你公司继续支持我中心工作。
seal
法制网传媒(北京)有限公司
18105031950
seal
部信息心
互联网 电商 音视频 游戏 在线教育 资讯 生活服务 荔枝 看联招聘

## 感谢信
任务已圆满完成，建党百年庆视活动政治性强，保障任务重，安全责任大，贵公司作为央视国的技术服务商、积极派出精兵强将，精心组织筹备，为央视网提供了强有力的支撑服务。最终按时保质完成了各项技术保障任务，尤其是由江桂林、胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，寿现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励。

## 感谢信
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.