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

Document: Web安全加速操作手册.pdf (part 6/11)

---BEGIN DOCUMENT CHUNK---
提供分时、分区的快照服务，保障业务系统的安全。网页遭受破坏和篡改后，自动调用备份内容对外提供服务，避免篡改页面流出，以免对业务系统信誉造成不良影响。当业务系统宕机或服务不可用时可以自动调用镜像内容对外提供服务，保证业务系统永远在线。

## 5.1.6.2.内容替换
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持YUNDUN 默认词库、定制专属敏感词库，可避免因敏感信息导致的业务系统被关停的风险。
开启自名单后只允许自名单中城名访词，开启黑名单后只禁止墨名单中城名访间
过滤和替换敏感信息、反动言论和淫秽内容 
1.默认模式·使用 YUNDUN专人定期画新的教感词岸 
2. 自定义模式：用户需要设置自定义敏感词，系统仅对自定义敏感词进行检测 
3. 温合模式：敏感词座取 YUNDUN默认词座与用户自定义敏感词并集 
4. 敏感词默认替换为\* 
5.自定义敏感词的设置上限为100个，单个敏感词长度上限为25个字 
自定义敏感词 添加 
数感词替换为

## 5.1.7. 业务安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【业务安全】；

## 5.1.7.1.防盗链
保护网站资源不被外部盗用；

## 5.1.7.2.区域屏蔽
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问；
区域屏蔽 可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
开启白名单后只允许白名单中地区访间，开启黑名单后只禁止黑名单中地区访问城名 
支持按国家、省市维度进行配置 
电踏准访问控制引整驱动，开启防御后具体防御策略配置请至随准访问控制引警处查看

## 5.1.7.3.源站保护
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的请求将被丢弃，可有效防止回源请求过大导致服务器过载
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的清求格被丢弃，可有效防止回源清求讨大导致服务器过载 
2. 设置前请确认正常业务回源请求大小，否则可能影响业务使用体验 
回源请求数

## 5.1.7.4.防 CC
有效防止 CC 攻击。YUNDUN 全局默认对搜索引擎放行，防护等级分为默认、普通、严格和验证码四种，防护的严格程度层层递进，适合对服务体验和安全性侧重不同的用户。
置 
默认：系统只对灾难性攻击行为为用户进行安全拦截 
普通：系统会智能识别出可疑请求，并且自动选择合适的验证方式（建议正在遗受到CC攻击时开启） 
严格：建议仅在正在受到CC攻击且防御不佳时开启

## 5.1.7.5.访客鉴权
通过算法签名对请求进行校验，可 100%识别针对应用的各种 CC攻击，无漏报误报，适用于 APP和API 场景；
注：访客鉴权一旦开启，该域名下的所有请求必须鉴权通过才能正常访问，斗则请求将被拒绝，务必对接测试通过后再切业务。
访客鉴权 
开启访问鉴权功能前，请将生成的密钥部署到请求中，并按援入文档步逐完成清求签名。 
开启此功能后，安全节点将开启访问校验，校验通过的予以放行，未通过校验的请求将被拦截。接入幕助

## 5.1.7.6.Bot 行为管理
使用 ATD 智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略；
系统预设 12 种 Bots 类型，用户可以选择相应的 Bots 进行处置方式的选择，处置方式有：通用、观察、阻断、封禁、人机验证、密网牵引；

## 5.1.8. 精准访问控制
【Web 安全加速-业务列表】点击【控制台】按钮，进入【精准访问控制】；

## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.