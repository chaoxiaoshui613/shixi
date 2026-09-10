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

Document: 08-云盾Web安全加速.pptx (part 2/3)

---BEGIN DOCUMENT CHUNK---
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

### **业务级Web应用防火墙**
**入侵防御：** AI+语义+智能规则多引擎驱动，支持定向威胁诱捕
**内容安全：** 网站快照，内容防篡改，多次大型网络安保无一被黑
**业务安全：** Bot风险管理、智能人机识别、精细化访问控制

### **全站动态加速**
400+服务节点，AI智能选路 全球负载均衡，资源动态扩容 共享缓存，分层预热

### **无计量DDoS防御**
30T储备带宽，自建清洗中心 全力防御成本可控 专家实时响应，在线实战对抗
典型客户
国家政务服务平台
进口博览会
银联电子支付

### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

## **业务级Web应用防火墙**
基于**AI+语义+规则**多引擎驱动，保护Web应用免遭漏洞、入侵、篡改、后门、爬虫、业务安全等威胁
正常访客
异常访客
黑客
云
安全大脑、管控平台、态势感知
**智能边缘安全平台**
AI实时决策引擎
语义语法分析引擎
智能解码引擎
规则检测引擎
威胁情报
……
防漏洞
防入侵
精准访问控制
防CC
防爬虫
….
源
**Web应用防火墙-应用安全**

## **漏洞攻击防护**
基于大数据人工智能攻击识别引擎，可防御SQL注入、XSS攻击、恶意扫描等各种漏洞攻击

### **漏洞防御类型**
防御CVE、OWASP、CNVD、0day等各种漏洞

### **0day漏洞虚拟补丁**
0day漏洞快速防护，专业安全团队 7x24 小时持续检测漏洞更新防御补丁，由云WAF更新规则即可，客户无需更改业务系统代码

### **白山全球威胁情报库**
整合白山僵尸网络、扫描器特征、爬虫等全网威胁情报库
**Web应用防火墙-应用安全**

## **Webshell防护/Web蜜网**
通过访客行为和安全大数据分析，深层次发现拦截WebShell、诱捕黑客攻击手法

### **Webshell防御**
独有的双向流量和私有的WebShell特征库，高效精准的发现系统中存在的WebShell

### **Web蜜网**
针对高风险攻击者使用的工具及其攻击手法的诱捕技术，可以将攻击者引导至YUNDUN蜜罐网络中或者客户自定义的蜜罐网络中，在不影响业务的情况下，挖掘记录攻击者攻击方式。支持多种实施部署方案
**Web应用防火墙-内容安全**

## **内容安全**
支持分区域、分时间对外提供快照访问控制及敏感信息过滤服务

### **网站快照**
支持分时分区域网站快照功能。支持一键预览、更新、推送备份内容。当源服务器出现异常时可保障服务永久在线。

### **敏感信息替换**
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持定制专属敏感词库
**Web应用防火墙-业务安全**

## **CC攻击防护**
应用层CC攻击识别算法防御引擎、结合内核防火墙、IP信誉库、设备指纹库、行为式验证码等快速识别拦截CC攻击，针对APP和API场景提供算法签名防御

### **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略

### **挑战机制**
客户端植入特定数据，并验证。植入频率一次一变
支持多种HTTP字段组合匹配自身业务需求的定制规则，支持多种字段和逻辑组合
1
6
CC攻击
防护
5
2

### **多级防护**
限速、行为式验证码、js等处理方案
通过算法签名对请求进行校验，适用于APP和API场景
4
3

### **全网联动**
智能行为分析，联动防御策略
对于所有Cc攻击会话特征全网同步实时生效
**Web应用防火墙-业务安全**

## **BOT行为管理**
使用ATD智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略

### **专用策略**
定制化专用策略，增强反爬对抗难度，真人无感透明

### **Bot流量精准识别**
12大类，数百种已知Bot情报库，结合ATD智能引擎识别真人与Bot行为

### **Bot流量全景展示**
全景式Bot流量分析，随时掌握Bot与真人流量现状

### **Bot流量精细化管理**
提供蜜网、观察、阻断、封禁、人机识别等多种管控手段，结合精准访问控制，按需进行流量管理
**Web应用防火墙-精准访问控制**

## **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略

### **匹配条件**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.