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

Document: 白山云渗透测试服务技术白皮书.pdf (part 10/12)

---BEGIN DOCUMENT CHUNK---
第2列为内部IP地址泄露；第3列为中；第5列为短信验证码可爆破；第6列为高；第7列为账号可同时登陆；第8列为中。
第2列为WEB.XML配置文件泄露；第3列为高；第5列为登录认证可被绕过。
第1列为敏感信息泄露；第2列为中间件信息泄露；第3列为中；第8列为未启用会话超时功能；不安全的配置为中。
第6列为TOMCAT示例文件未删除；第7列为中；第8列为中。
第7列为前端可读的验证码机制；第8列为中；反序列化漏洞为cookie属性安全；中为中。
第2列为备份文件泄露；第3列为高；第5列为验证码长度可控；第6列为中；第7列为其他；第8列为Apache Struts 2 S2-045远程代码执行漏洞；不安全的配置为高。
第2列为.svn信息泄露；第3列为中；第4列为安全功能设计不健全；第5列为无图形验证码功能（登录注册页面、短信。
第4列为及邮箱认证页面、限时抢购类等）。
第4列为中。
第2列为文件追历；第3列为中。
第2列为目录遍历；第3列为中；第5列为验证码机制过于简单；第6列为中。
第2列为服务器路径泄露；第3列为中；第5列为前端可控的验证码生成机制。
第2列为Struts2 S2-032任意代码执行；第3列为高。
第1列为中。
第2列为任意文件上传；第5列为验证码机制可以被绕过。
第1列为载漏洞；第2列为任意文件下载/读取；第3列为高；第6列为验证码可重复利用；第7列为中；第8列为Struts2 S2-019 远程代码执行；不安全的配置为高。
第5列为更改密码时不需要输入原密码；第6列为中。
第2列为启用不安全的HTTP方法；第3列为中。
第1列为不安全的数据传；第2列为敏感数据GET传输；第3列为中。
第5列为Oracle WebLogic Server远程代码执行漏洞；第6列为高。
第1列为输；第2列为会话令牌不应写入URL；第3列为中；第5列为弱口令。
第5列为不安全的错误提示（单独提示账户、密码错误等）；第6列为中。
表格2：
列包括：安全通信测评、不安全的HTTP协议、高中、、敏感信息泄露、高、短信轰炸、高。
安全通信测评为服务端证书校验；高中为敏感信息未模糊化；第4列为高；敏感信息泄露为短信验证码重复利用；高为高。
安全通信测评为键盘键入安全性测评；不安全的HTTP协议为软键盘安全；高中为中；第4列为后台管理界面外网暴露；敏感信息泄露为中；高为短信验证码未绑定；短信轰炸为高。
安全通信测评为Activity组件本地拒绝服务；不安全的HTTP协议为中；高中为js文件敏感信息泄露；第4列为中；敏感信息泄露为验证码返回到前端（短信、图形验证码值）；高为高。
安全通信测评为Activity劫持；不安全的HTTP协议为高；高中为密码不应返回前端；第4列为中；敏感信息泄露为短信验证码可爆破；高为高。
安全通信测评为Activity组件绕过；不安全的HTTP协议为中；高中为内部IP地址泄露；第4列为中；敏感信息泄露为登录认证可被绕过；高为高。
安全通信测评为Broadcast Receiver组件本地拒绝服务；不安全的HTTP协议为中；高中为WEB.XML配置文件泄露；第4列为高；敏感信息泄露为短信内容可控 邮件验证码安全；高为中。
安全通信测评为客户端运行时安全测评；不安全的HTTP协议为Content Provider组件本地拒绝服务；高中为中；第4列为中间件信息泄露；敏感信息泄露为中；短信轰炸为中。
安全通信测评为Service组件本地拒绝服务；不安全的HTTP协议为中；高中为TOMCAT示例文件未删除；第4列为中；敏感信息泄露为前端可读的验证码机制 验证码可识别；高为中。
安全通信测评为本地数据文件存储安全；不安全的HTTP协议为高；高中为安装文件未删除；第4列为高；高为中。
安全通信测评为调试信息是否关闭；不安全的HTTP协议为中；高中为备份文件泄露；第4列为高；敏感信息泄露为验证码长度可控；高为中。
安全通信测评为应用完整性校验；不安全的HTTP协议为中；高中为文件遍历；第4列为中；敏感信息泄露为无图形验证码功能（登录注册页面、短信及。
安全通信测评为逆向分析；不安全的HTTP协议为中；高中为目录遍历；第4列为中 中；敏感信息泄露为邮箱认证页面、限时抢购类等）；高为中。
安全通信测评为客户端安全防护测评 代码安全测评；不安全的HTTP协议为二次打包；高中为中；第4列为服务器路径泄露；高为验证码机制过于简单；高为中。
安全通信测评为允许任意备份检测；不安全的HTTP协议为中；高中为任意文件上传；敏感信息泄露为前端可控的验证码生成机制；短信轰炸为中。
安全通信测评为硬编码的加密秘钥检测；不安全的HTTP协议为高；高中为任意文件上传/下载 任意文件下载/读取；敏感信息泄露为验证码机制可以被绕过；短信轰炸为中。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.