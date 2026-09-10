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

Document: 白山云渗透测试服务方案.pptx (part 2/7)

---BEGIN DOCUMENT CHUNK---
验证码可识别 
中 
验证码长度可控 
中 
无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等） 
中 
验证码机制过于简单 
中 
前端可控的验证码生成机制 
中 
验证码机制可以被绕过 
中 
验证码可重复利用 
中 
更改密码时不需要输入原密码 
中 
用户凭证暴力破解 
中 
单因素认证 
中 
用户账户可重复 
中 
弱口令 
高 
不安全的错误提示（单独提示账户、密码错误等） 
中
表格：不安全的配置 
反序列化漏洞 
中 
CORS跨域共享设置不严 
中 
应用程序未容错 
中 
jQuery 版本漏洞 
中 
Robots文件配置（互联网应用） 
中 
会话管理 
会话标识未更新 
中 
登录信息直接写入cookie 
中 
会话固定 
中 
账号可同时登陆 
中 
未启用会话超时功能 
中 
cookie属性安全 
中 
其他 
Apache Struts 2 S2-045远程代码执行漏洞 
高 
Struts2 S2-032任意代码执行 
高 
Struts2 S2-019 远程代码执行 
高 
Oracle WebLogic Server远程代码执行漏洞 
高
表格1：
列包括：注入类、SQL注入、高。
注入类为xml注入；SQL注入为高。
注入类为命令注入；SQL注入为高。
注入类为Xpath注入；SQL注入为高。
注入类为链接注入；SQL注入为高。
注入类为远程代码执行；SQL注入为高。
注入类为跨站类；SQL注入为存储型XSS；高为高。
注入类为反射型XSS；SQL注入为中。
注入类为DOM型XSS；SQL注入为中。
注入类为CSRF跨站；SQL注入为中。
注入类为SSRF服务器端请求伪造；SQL注入为中。
注入类为敏感信息泄露；SQL注入为敏感信息泄露；高为高。
注入类为敏感信息未模糊化；SQL注入为高。
注入类为后台管理界面外网暴露；SQL注入为中。
注入类为js文件敏感信息泄露；SQL注入为中。
注入类为密码不应返回前端；SQL注入为中。
注入类为内部IP地址泄露；SQL注入为中。
注入类为WEB.XML配置文件泄露；SQL注入为高。
注入类为中间件信息泄露；SQL注入为中。
注入类为TOMCAT示例文件未删除；SQL注入为中。
注入类为安装文件未删除；SQL注入为高。
注入类为备份文件泄露；SQL注入为高。
注入类为.svn信息泄露；SQL注入为中。
注入类为文件遍历；SQL注入为中。
注入类为目录遍历；SQL注入为中。
注入类为服务器路径泄露；SQL注入为中。
注入类为任意文件上传/下载漏洞；SQL注入为任意文件上传；高为高。
注入类为任意文件下载/读取；SQL注入为高。
注入类为任意文件删除；SQL注入为高。
注入类为不安全的数据传输；SQL注入为启用不安全的HTTP方法；高为中。
注入类为敏感信息明文传输；SQL注入为高。
注入类为敏感数据GET传输；SQL注入为中。
注入类为会话令牌不应写入URL；SQL注入为中。
注入类为登录信息不应写入URL；SQL注入为中。
注入类为脆弱的加密方式；SQL注入为中。
表格2：
列包括：逻辑权限、垂直越权访问、高。
逻辑权限为水平越权访问；垂直越权访问为高。
逻辑权限为未授权访问；垂直越权访问为高。
逻辑权限为用户密码重置漏洞；垂直越权访问为高。
逻辑权限为支付漏洞；垂直越权访问为高。
逻辑权限为重放漏洞（认证、交易数据）；垂直越权访问为高。
逻辑权限为防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改）；垂直越权访问为高。
逻辑权限为内网接口无校验访问；垂直越权访问为中。
逻辑权限为互联网接口无校验访问；垂直越权访问为中。
逻辑权限为未验证的URL跳转；垂直越权访问为中。
逻辑权限为安全功能设计不健全；垂直越权访问为短信轰炸；高为高。
逻辑权限为短信验证码重复利用；垂直越权访问为高。
逻辑权限为短信验证码未绑定；垂直越权访问为高。
逻辑权限为验证码返回到前端（短信、图形验证码值）；垂直越权访问为高。
逻辑权限为短信验证码可爆破；垂直越权访问为高。
逻辑权限为登录认证可被绕过；垂直越权访问为高。
逻辑权限为短信内容可控；垂直越权访问为中。
逻辑权限为邮件验证码安全；垂直越权访问为中。
逻辑权限为前端可读的验证码机制；垂直越权访问为中。
逻辑权限为验证码可识别；垂直越权访问为中。
逻辑权限为验证码长度可控；垂直越权访问为中。
逻辑权限为无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等）；垂直越权访问为中。
逻辑权限为验证码机制过于简单；垂直越权访问为中。
逻辑权限为前端可控的验证码生成机制；垂直越权访问为中。
逻辑权限为验证码机制可以被绕过；垂直越权访问为中。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.