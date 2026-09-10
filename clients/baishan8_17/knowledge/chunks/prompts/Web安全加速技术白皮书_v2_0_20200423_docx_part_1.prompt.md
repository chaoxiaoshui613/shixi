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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 1/11)

---BEGIN DOCUMENT CHUNK---
（文档开头）
Web安全加速产品技术白皮书
上海云盾科技有限公司
2020年4月
表格：版本 完成时间 起草人 修订 v1.0 2020年4月21日 朱传江、刘美麟 朱传江、刘美麟 v2.0 2020年4月23日 高力、刘贺 朱传江、刘美麟
表格1：
列包括：版本、完成时间、起草人、修订。
版本为v1.0；完成时间为2020年4月21日；起草人为朱传江、刘美麟；修订为朱传江、刘美麟。
版本为v2.0；完成时间为2020年4月23日；起草人为高力、刘贺；修订为朱传江、刘美麟。

# **保密申明**
本文为上海云盾信息技术有限公司Web安全加速产品核心技术秘密和商业秘密，文中出现的任何文字叙述、文档格式、插图、照片、方法、过程等内容，除另有特别注明，仅供内部学习使用，禁止外部传播。
任何个人、机构在履行商业合作过程中，以任何方式获知了本文，均对本文负有保密义务，不得向任何第三方透露或泄露其中部分或全部内容。否则，我方有权追究泄密方法律责任，并且由此产生的一切后果由泄密方承担。

### **2.1.1 模块说明**
漏洞入侵模块由自动机算法驱动，基于语义分析引擎、规则引擎和机器学习引擎三大部分，面向针对Web系统脆弱性造成的入侵行为进行检测和处置。自动机算法驱动引擎可灵活调配三大核心检测引擎对威胁进行检测，三大核心检测引擎极大程度地提升了漏洞检测的准确率和召回率，具有很强的抗干扰性；同时，风险决策模块和风险处置模块可以依据检测结果进行决策和处置，使整个威胁防御过程更灵活，更贴合用户需求。
同时，针对Webshell，该模块提供了专门的完全基于机器学习的检测引擎，以确保精确识别真正的Webshell。这种检测方式无需考虑Webshell源文件进行如何的变形及加密，亦无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，均可被识别。

### **2.1.2 原理和技术实现**
• - **“1+3”核心防护体系**
漏洞防护核心体系主要由“1+3”防护体系构成，“1”指的是自动机算法驱动机制，“3”则指的是由规则检测引擎、语义检测引擎、机器学习模型检测引擎这三大引擎组成。
**规则检测引擎**，主要用于紧急漏洞、新型漏洞、0day漏洞等快速响应、有效实施防护，达到快速响应、快速防护、及时阻断新型漏洞对应用及业务造成攻击的风险。之所以仍保留规则检测引擎，正是由于其具备天生的可靠性、可控性、灵活性。试想下，在新型漏洞出现的时候，并且恰好现有的语义检测引擎和AI模型检测引擎均不能识别时，此时若针对该新型漏洞，进行新的机器学习模型训练迭代，一方面新的机器学习模型进行训练迭代，需要足够的新型样本数据，这就需要一个前提条件，要准备足够的样本数据，另外还要考虑训练时长及精度的参数调优等问题，在及时性以及效果上很难保证快速响应、快速防护；同样的对于语义检测引擎，我们能要考虑新型攻击的指纹特征、语法树构建等因素，甚至需要完善内部的代码处理逻辑，并进行新的编译与发布。
总而言之，规则检测引擎与其他的引擎相比，在快速响应、快速防护、灵活调整、可控性强上仍具备其天然优势。
**语义检测引擎**，主要用于应对各种绕过手法，目前支持SQL注入语义检测和XSS注入语义检测。SQL注入和XSS注入是最容易出现且容易被利用的攻击，对于黑客攻击者来说，也总是喜爱尝试寻找SQL或XSS的注入点，一旦发现业务系统中存在SQL注入点或XSS注入点，则会重点作为攻破的入口之一， 可谓是业务系统漏洞的重灾区。即便业务系统业务接口逻辑中做了一些安全策略或者开启了漏洞防护功能，黑客也总是绞尽脑汁进行各种尝试，试图寻找绕过点。攻击者通常会利用一种技术思想---Fuzzing技术（模糊测试），作为绕过防护尝试的方针。总体思路就是利用脚本或工具，在主体的注入语句中掺杂一些干扰因素、特殊字符符号或构建、拼接成较为独特的语句，这对于漏洞防护体系来说，特别是仅依靠正则表达式规则的防护来说，对抗成本和要求是较为严格的。
语义检测，是不同于规则检测SQL注入防护、XSS注入防护的另外一种检测方法，在对抗SQL注入、XSS注入的各类奇葩绕过上具有天然的抗干扰能力，透过“表面现象看本质”，在引擎的内部层层剥离语句，排除干扰因素，构建识别其本质涵义。所以，语义检测上对SQL注入和XSS注入的识别不仅仅效果好、抗干扰能力强，而且误报率极小。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.