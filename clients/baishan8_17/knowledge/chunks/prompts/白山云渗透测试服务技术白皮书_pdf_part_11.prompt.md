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

Document: 白山云渗透测试服务技术白皮书.pdf (part 11/12)

---BEGIN DOCUMENT CHUNK---
安全通信测评为第三方SDK安全性检测；不安全的HTTP协议为中；高中为漏洞 任意文件删除；高为验证码可重复利用；短信轰炸为中。
安全通信测评为手势密码安全；不安全的HTTP协议为留存的测试组件或信息；高中为中；第4列为启用不安全的HTTP方法；敏感信息泄露为高高高 中；高为更改密码时不需要输入原密码；高为中。
安全通信测评为保留的内网地址信息；不安全的HTTP协议为中；敏感信息泄露为用户凭证暴力破解；短信轰炸为中。
安全通信测评为手势密码复杂度；不安全的HTTP协议为中；高中为敏感信息明文传输；第4列为高 中；敏感信息泄露为单因素认证；短信轰炸为中。
安全通信测评为手势密码修改和取消；不安全的HTTP协议为中；高中为敏感数据GET传输 不安全的数据传输；高为用户账户可重复；短信轰炸为中。
安全通信测评为注入类；不安全的HTTP协议为手势密码本地信息保存；高中为高；第4列为会话令牌不应写入URL；敏感信息泄露为中 中；高为弱口令；高为高。
安全通信测评为SQL注入；不安全的HTTP协议为高；高中为登录信息不应写入URL；第4列为中；高为不安全的错误提示（单独提示账户、密码错。
安全通信测评为xml注入；高中为脆弱的加密方式；第4列为高；敏感信息泄露为误等）；短信轰炸为中。
安全通信测评为命令注入；不安全的HTTP协议为高；高中为垂直越权访问 水平越权访问；高为反序列化漏洞；短信轰炸为中。
不安全的HTTP协议为Xpath注入；高中为高；第4列为未授权访问；敏感信息泄露为高高高高高；高为CORS跨域共享设置不严 应用程序未容错；高为中。
不安全的HTTP协议为高；敏感信息泄露为不安全的配置；短信轰炸为中。
安全通信测评为链接注入 远程代码执行；不安全的HTTP协议为高；高中为用户密码重置漏洞；敏感信息泄露为jQuery 版本漏洞；短信轰炸为中。
安全通信测评为存储型XSS；不安全的HTTP协议为高；高中为支付漏洞；敏感信息泄露为Robots文件配置（互联网应用）；短信轰炸为中。
安全通信测评为反射型XSS；不安全的HTTP协议为中；高中为重放漏洞（认证、交易数据）；敏感信息泄露为会话标识未更新；短信轰炸为中。
安全通信测评为跨站类 CSRF跨站；不安全的HTTP协议为DOM型XSS；高中为中；第4列为逻辑权限 防篡改（对影响价格、会员积分 等交易场景的数字参数信息进行；敏感信息泄露为高；高为登录信息直接写入cookie 会话固定；高为中 中。
不安全的HTTP协议为中；高中为效验，保证传输过程不被篡改）；敏感信息泄露为会话管理；高为账号可同时登陆；短信轰炸为中。
安全通信测评为SSRF服务器端请求伪造；不安全的HTTP协议为中；高中为内网接口无校验访问；第4列为中；敏感信息泄露为未启用会话超时功能；短信轰炸为中。
高中为互联网接口无校验访问；第4列为中；敏感信息泄露为cookie属性安全；短信轰炸为中。
高中为未验证的URL跳转；第4列为中；短信轰炸为高。
不安全的HTTP协议为其他；高中为Apache Struts 2 S2-045远程代码执行漏洞 Struts2 S2-032任意代码执行 Struts2 S2-019 远程代码执行；第4列为高；敏感信息泄露为高。

## 五.相关工具
本章节列出部分常见的渗透测试工具，但并不能完整包括真实环境下全部渗透测试工具。

## 5.1 信息收集工具
表格：工具名称 官方地址 Nessus http://www.tenable.com/ Nmap http://nmap.org/ httprecon http://www.computec.ch/projekte/httprecon/ nikto http://cirt.net/nikto2 AWVS https://www.acunetix.com/vulnerability-scanner/download NC http://joncraton.org/files/nc111nt.zip Sqlmap http://sqlmap.org/
表格1：
列包括：工具名称、官方地址。
工具名称为Nessus；官方地址为http://www.tenable.com/。
工具名称为Nmap；官方地址为http://nmap.org/。
工具名称为httprecon；官方地址为http://www.computec.ch/projekte/httprecon/。
工具名称为nikto；官方地址为http://cirt.net/nikto2。
工具名称为AWVS；官方地址为https://www.acunetix.com/vulnerability-scanner/download。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.