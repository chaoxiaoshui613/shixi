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

Document: 白山云渗透测试服务方案.pptx (part 3/7)

---BEGIN DOCUMENT CHUNK---
逻辑权限为验证码可重复利用；垂直越权访问为中。
逻辑权限为更改密码时不需要输入原密码；垂直越权访问为中。
逻辑权限为用户凭证暴力破解；垂直越权访问为中。
逻辑权限为单因素认证；垂直越权访问为中。
逻辑权限为用户账户可重复；垂直越权访问为中。
逻辑权限为弱口令；垂直越权访问为高。
逻辑权限为不安全的错误提示（单独提示账户、密码错误等）；垂直越权访问为中。
表格3：
列包括：不安全的配置、反序列化漏洞、中。
不安全的配置为CORS跨域共享设置不严；反序列化漏洞为中。
不安全的配置为应用程序未容错；反序列化漏洞为中。
不安全的配置为jQuery 版本漏洞；反序列化漏洞为中。
不安全的配置为Robots文件配置（互联网应用）；反序列化漏洞为中。
不安全的配置为会话管理；反序列化漏洞为会话标识未更新；中为中。
不安全的配置为登录信息直接写入cookie；反序列化漏洞为中。
不安全的配置为会话固定；反序列化漏洞为中。
不安全的配置为账号可同时登陆；反序列化漏洞为中。
不安全的配置为未启用会话超时功能；反序列化漏洞为中。
不安全的配置为cookie属性安全；反序列化漏洞为中。
不安全的配置为其他；反序列化漏洞为Apache Struts 2 S2-045远程代码执行漏洞；中为高。
不安全的配置为Struts2 S2-032任意代码执行；反序列化漏洞为高。
不安全的配置为Struts2 S2-019 远程代码执行；反序列化漏洞为高。
不安全的配置为Oracle WebLogic Server远程代码执行漏洞；反序列化漏洞为高。

## **APP类-渗透测试检查项**
针对APP专属特性提供全方位渗透
表格：安全通信测评 
不安全的HTTP协议 
高 
服务端证书校验 
中 
键盘键入安全性测评 
软键盘安全 
中 
客户端运行时安全测评 
Activity组件本地拒绝服务 
中 
Activity劫持 
高 
Activity组件绕过 
中 
Broadcast Receiver组件本地拒绝服务 
中 
Content Provider组件本地拒绝服务 
中 
Service组件本地拒绝服务 
中 
本地数据文件存储安全 
高 
调试信息是否关闭 
中 
客户端安全防护测评 
应用完整性校验 
中 
逆向分析 
中 
二次打包 
中 
代码安全测评 
允许任意备份检测 
中 
硬编码的加密秘钥检测 
高 
第三方SDK安全性检测 
中 
留存的测试组件或信息 
中 
保留的内网地址信息 
中 
手势密码安全 
手势密码复杂度 
中 
手势密码修改和取消 
中 
手势密码本地信息保存 
高 
注入类 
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
表格：安全功能设计不健全 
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
不安全的配置 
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
表格：敏感信息泄露 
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
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.