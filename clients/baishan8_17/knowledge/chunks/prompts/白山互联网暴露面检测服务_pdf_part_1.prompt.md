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

Document: 白山互联网暴露面检测服务.pdf (part 1/4)

---BEGIN DOCUMENT CHUNK---
## 白山互联网暴露面检测服务
2023年6月12日
利密， 
01 白山YUNDUN安全服务体系 
互联网暴露面检测服务介绍 
03 关于白山 
利密， 
密，

## 01 白山YUNDUN安全服务体系
表格：服务分类 安全服务 服务介绍 咨询规划类 等保一体化服务 帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。 白山云科技安全评估类CLOU 互联网暴露面检测服务 对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。 漏洞扫描服务 基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。 渗透测试服务 渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B 反钓鱼监测和关停服务 站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。 安全巡检与加固服务 针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。 攻防演练服务D 模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。 重保应急类 重保服务 重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。 应急响应服务 事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN 培训类 安全意识培训 种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。
表格1：
列包括：服务分类、安全服务、服务介绍。
服务分类为咨询规划类；安全服务为等保一体化服务；服务介绍为帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。。
服务分类为白山云科技安全评估类CLOU；安全服务为互联网暴露面检测服务；服务介绍为对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。。
服务分类为漏洞扫描服务；安全服务为基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。。
服务分类为渗透测试服务；安全服务为渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B。
服务分类为反钓鱼监测和关停服务；安全服务为站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。。
服务分类为安全巡检与加固服务；安全服务为针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。。
服务分类为攻防演练服务D；安全服务为模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。。
服务分类为重保应急类；安全服务为重保服务；服务介绍为重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。。
服务分类为应急响应服务；安全服务为事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN。
服务分类为培训类；安全服务为安全意识培训；服务介绍为种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。。

## 影子资产和边界资产成为巨大安全隐患
 云的广泛应用：94%的企业在使用云服务，导致接入节点大幅增多，基础外围防护设备难以全面覆盖
IaaS和PaaS的大量使用：例如云存储、容器
远程办公大量普及：导致接入点、设备的大量增加
 内部管理不严谨：代码泄露、文档泄露、员工信息泄露
影子资产和边界资产大量增加
对已知资产执行风险评估很容易但很难跟踪未知的数字资产。
UNMANAGED ASSETS
企业公开暴露的资产比预期的多 30%-80%每一个影子资产和边界资产都成为单一风险点

## 影子资产
通过影子资产可进入内网，内网沦陷

## 文档和员工信息泄露
可进行社工和钓鱼

## 源站服务器IP泄露
可直接绕过防护
可进行DDOS攻击

## 源代码泄露
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.