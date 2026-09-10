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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 4/11)

---BEGIN DOCUMENT CHUNK---
新增或修改的安全策略发布到正式的生产环境中，会强制经过严格的工作流，即必须经过测试环境验证，且验证通过后才有可能进入到生产环境中。

### **2.2.1 模块说明**
Web蜜罐作为一种诱捕攻击的方式，其可以让黑客尽可能的将自身具备的攻击方法在其中施展，用来发现很多新型攻击手法，并且可以成功入侵蜜罐的黑客其本身具备威胁程度特征。
该模块基于当前云WAF需要提升防护能力及定位攻击威胁程度出发，将云WAF与蜜罐结合，搭建的WEB蜜罐系统，用来捕获攻击者攻击手法，提升云WAF防护能力，并根据域名信息可以明确判断出黑客攻击对象。

### **2.2.2 原理和技术实现**
WEB蜜罐系统包括云WAF检测防御模块、诱导模块、WEB蜜罐系统和大数据分析模块。
• 1. **云WAF检测防御模块**
主要用来检测访客访问是否有攻击行为，需要进行阻断等。与WEB蜜罐紧密相关的是，检测是否需要进行诱导，以及采用何种方式诱导。
• 2. **诱导模块**
诱导方案主要分为两种模式，一种是“指定目录诱导”，如当一个站点没有”／admin”目录，但是黑客扫描带”/admin”目录时，基本可以判断黑客在尝试猜解系统后台地址，如有此种方式出现将会将诱导至WEB蜜罐中；第二种诱捕方式为“威胁设备诱导”，此种方式会将识别出来的发起了恶意攻击的终端设备（如浏览器、APP等）诱导至蜜罐系统；
指定目录诱导过程：
正常访客在访问业务系统时有一定的顺序性，比如先访问首页，然后点登录或注册等页面，并且访问页面一般均为存在的页面；而黑客在攻击业务系统前一般会对业务系统后台进行猜解，如/admin、/login等。
步骤一：设置需要进行诱导的目录，如：“／admin”
步骤二：访客发起请求，访问云WAF防御集群下的某站点；
步骤三：云WAF检测是否开启了WEB蜜罐并且为目录诱导模式
如果开启了WEB蜜罐，检测其模式是否为“指定目录诱导”，如果是，检测访客访问目录是否为预设的目录，如果访客访问的目录为预设的目录，则请求将直接被引导至蜜罐；
威胁设备诱导过程：
步骤一：
云WAF检测模块判断某IP请求中是否有攻击风险；
对访客发起的请求body体及响应数据通过AI模型+规则双引擎进行检测，检测其是否进行了恶意扫描或恶意攻击，模型及规则来源于多年的经验积累、国内外权威系统如CNNVD、CVE、OWASP等。常规攻击分析一般采用规则方式或者按照漏洞风险级别作为威胁程度的纬度。该系统中的云WAF在定义威胁程度时是按照攻击将会对系统产生的影响为纬度，如在整个云WAF系统中，某黑客仅针对某一个系统进行了攻击，则此攻击针对性明显，将会被系统识别为高危攻击；当攻击者触发了云WAF的拦截并且拦截页面在浏览器中成功显示、进行了低频探测、有对Webshell进行访问等类型的高危动作均会被识别为高风险攻击。此步骤主要为了判断需要将哪些用户诱导至蜜罐系统中。
步骤二：检查是否开启了WEB蜜罐，并且模式是否为“威胁设备诱导”；
步骤三：如果攻击无威胁或威胁程度低则云WAF节点直接至真实Server去取数据；如果有恶意扫描或者高危攻击将通过将黑客诱导至WEB蜜罐；
如果没有攻击的话走正常的云WAF访问路径，云WAF节点代理访客去真正的源服务器取数据，然后返回给访客。如果有攻击的话会将其通过诱导模块诱导至蜜网系统。
• 3. **WEB蜜罐系统**
通过诱导模块诱导后黑客将访问到带非强口令账号的“企业核心系统”的蜜罐系统，黑客进行相关破解后将可获得登录蜜罐系统权限；
将黑客诱导至WEB蜜罐系统后，开始记录其各种攻击，如暴力破解、木马上传等。如果黑客入侵成功了WEB蜜罐系统，可以确定此黑客威胁程度高，针对企业系统威胁程度高。
对黑客攻击样本手法进行统计分析；通过统计黑客采用的各种攻击方式，发现云WAF还未知的攻击方式方法。
• 4. **大数据分析模块**
将统计结果作为该攻击IP画像的一个纬度，可视化展示此黑客的威胁程度。
在将黑客引导至WEB蜜罐时，“威胁设备诱导”方式采用的的是云WAF已知的攻击方式，及防御模型分析结果。攻击者被引导至蜜罐后采用的攻击手法中如果有当前云WAF未知的攻击手法、样本信息的话，如0day。结合人工分析、实时分析、离线分析等方式，可以生成云WAF新的防御规则，比如针对获取的0day，云WAF生成相关防御规则及模型，并将其使用与云WAF的防护中，由此来提升云WAF防御未知威胁的能力。
大数据分析模块将黑客攻击手法模型化，直接下发至云WAF检测模块。主动提升云WAF的防御能力。

### **2.3.1 模块说明**
内容安全模块包含网页快照和内容替换两部分。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.