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

Document: 白山云渗透测试服务方案.pptx (part 1/7)

---BEGIN DOCUMENT CHUNK---
## **渗透测试服务解决方案**
白山云科技股份有限公司
目录
Contents
**01**
公司介绍
**02**
网络安全挑战和思考
**03**
渗透测试能力及服务方案
**04**
渗透测试实施过程
**05**
服务优势
**06**
案例分析
• - 01
• - 公司简介
• - 白山云科技

## **关于白山云盾（YUNDUN）**
白山云科技股份有限公司
贵州白山云科技股份有限公司是国内领先的专注于数据服务的云计算服务提供商。YUNDUN安全事业部专注于云安全服务、渗透测试等安全服务。
• - 白山云科技安全板块全资子公司YUNDUN创立于2011年，是新兴的智慧云安全服务商，致力于网络空间安全的观测、保护、治理。专注于Anti-DDoS、应用安全、大数据安全和智慧城市安全等领域，曾先后为93阅兵、三届世界互联网大会、G20峰会、世界健康大会、金砖五国会议、国际进口博览会等重大活动提供全方位网络安全保障。
• - 02
• - 网络安全挑战和思考
• - 白山云科技

## **网络安全挑战和思考**
安全事件频发，安全威胁升级
合规监管加强，监管压力变大
2022年2月，某公司2.1亿条简历数据被窃取
**01**
2022年2月，我国研究人员曝光美国国安局顶级后门
**02**
2022年4月，北京健康宝遭受境外网络攻击
**03**
2022年6月，学习通数据库疑泄露，1.7 亿数据被非法售卖
**04**
2022年7月，上海某机构数据库泄漏10亿公民数据
从法律层面明确网络运营者的相关职责，若发生安全事件不仅需要承担经济损失，更会面临法律风险。
**05**
靠以往堆砌安全防护产品被动地防御，难以抵御新的威胁，难以适应更严格的监管要求。需要主动的进行安全风险检测，提早进行威胁处置，防患于未然。
• - 03
• - 渗透测试能力及服务方案
• - 白山云科技

## **渗透测试能力介绍**
渗透测试服务：通过模拟黑客入侵方式，以人工测试为主，以工具为辅，在保证整个渗透测试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提供修复建议，提升安全能力。
ASP、PHP、JSP、.NET、Perl、Python、Shell 等语言编写的WEB 程序。
Android
IOS
HTML 5
Windows、发行版 Linux、AIX、Solaris、FreeBSD 等主流系统。
主流数据库：Oracle、MySQL、MS SQL、Sybase、DB2、Informix WEB服务：Apache、IIS、Tomcat、Weblogic 等主流WEB 服务
应用服务器：FTP、DNS 等主流应用服务器

## **WEB类-渗透测试检查项**
**10+** 安全分类、**100+** 攻击方法开展渗透，按照不同的业务，针对性灵活调整重点渗透项
表格：注入类 
SQL注入 
高 
xml注入 
高 
命令注入 
高 
Xpath注入 
高 
链接注入 
高 
远程代码执行 
高 
跨站类 
存储型XSS 
高 
反射型XSS 
中 
DOM型XSS 
中 
CSRF跨站 
中 
SSRF服务器端请求伪造 
中 
敏感信息泄露 
敏感信息泄露 
高 
敏感信息未模糊化 
高 
后台管理界面外网暴露 
中 
js文件敏感信息泄露 
中 
密码不应返回前端 
中 
内部IP地址泄露 
中 
WEB.XML配置文件泄露 
高 
中间件信息泄露 
中 
TOMCAT示例文件未删除 
中 
安装文件未删除 
高 
备份文件泄露 
高 
.svn信息泄露 
中 
文件遍历 
中 
目录遍历 
中 
服务器路径泄露 
中 
任意文件上传/下载漏洞 
任意文件上传 
高 
任意文件下载/读取 
高 
任意文件删除 
高 
不安全的数据传输 
启用不安全的HTTP方法 
中 
敏感信息明文传输 
高 
敏感数据GET传输 
中 
会话令牌不应写入URL 
中 
登录信息不应写入URL 
中 
脆弱的加密方式 
中
表格：逻辑权限 
垂直越权访问 
高 
水平越权访问 
高 
未授权访问 
高 
用户密码重置漏洞 
高 
支付漏洞 
高 
重放漏洞（认证、交易数据） 
高 
防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改） 
高 
内网接口无校验访问 
中 
互联网接口无校验访问 
中 
未验证的URL跳转 
中 
安全功能设计不健全 
短信轰炸 
高 
短信验证码重复利用 
高 
短信验证码未绑定 
高 
验证码返回到前端（短信、图形验证码值） 
高 
短信验证码可爆破 
高 
登录认证可被绕过 
高 
短信内容可控 
中 
邮件验证码安全 
中 
前端可读的验证码机制 
中 
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.