You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: demo用例漏扫报告模板.pdf
Document title: demo用例漏扫报告模板
Headings:
- 扫描对象
- YUNDUN Web漏洞扫描报告
- 目录
- 漏洞等级风险分布：
- 漏洞列表：
- 3.1 高危漏洞
- 3.2 中危漏洞
- 3.3 低危漏洞
- 3.4 信息

---BEGIN CONTENT SAMPLE---
[Page: 1]
## 扫描对象
rsbot.lvluoyun.com
2023-04-06 15:15:18

[Page: 1]
## YUNDUN Web漏洞扫描报告
上海云盾信息技术有限公司
本报告由上海云盾信息技术有限公司生成，如果您对报告有任何疑问，可联系：021-60310101

[Page: 2]
## 目录
1. 安全概况 
2. 漏洞统计 
3. 漏洞详情 
3.1. 高危漏洞 
3.2. 中危漏洞 
3.3. 低危漏洞 
3.4. 信息收集 
4. 附录: 漏洞定义
表格：账号 1208010487@qq.com 目标站点 http:// rsbot.lvluoyun.com 起始URL http://rsbot.lvluoyun.com 漏洞类型 高危：1 中危：1 低危：6 信息：2 合计：10 OWASP漏洞个数 36 漏洞数量 43 扫描模式 web全面扫描 执行方式 立即扫描 时间统计 开始：2023-04-06 15:15:18 结束： 历时：
表格1：
列包括：账号、1208010487@qq.com。
账号为目标站点；1208010487@qq.com为http:// rsbot.lvluoyun.com。
账号为起始URL；1208010487@qq.com为http://rsbot.lvluoyun.com。
账号为漏洞类型；1208010487@qq.com为高危：1。
账号为中危：1。
账号为低危：6。
账号为信息：2。
账号为合计：10。
账号为OWASP漏洞个数；1208010487@qq.com为36。
账号为漏洞数量；1208010487@qq.com为43。
账号为扫描模式；1208010487@qq.com为web全面扫描。
账号为执行方式；1208010487@qq.com为立即扫描。
账号为时间统计；1208010487@qq.com为开始：2023-04-06 15:15:18。
账号为结束： 历时：。

[Page: 4]
## 漏洞等级风险分布：
OWASP Top 10 占比分布：

[Page: 5]
## 漏洞列表：
表格：漏洞名称 类型 数量 漏洞等级 Spring Framework 远程命令执行漏洞 命令注入 1 高危 表单CSRF攻击 跨站腳本攻击 31 中危 响应头X-Frame-Options字段检测 点击劫持 1 低危 发现电子邮件地址模式 信息泄露 1 低危 登录验证码检测 逻辑错误 1 低危 响应头Server字段检测 信息泄露 1 低危 启用TRACE 和 TRACK HTTP方法 命令注入 1 低危 危险的HTTP请求方法 命令注入 1 低危 恶意链接检测 外链 4 信息 响应头X-XSS-Protection字段检测 跨站腳本攻击 1 信息
表格1：
列包括：漏洞名称 类型 数量、漏洞等级。
漏洞名称 类型 数量为Spring Framework 远程命令执行漏洞；漏洞等级为命令注入 1；第3列为高危。
漏洞名称 类型 数量为表单CSRF攻击；漏洞等级为跨站腳本攻击 31；第3列为中危。
漏洞名称 类型 数量为响应头X-Frame-Options字段检测；漏洞等级为点击劫持 1；第3列为低危。
漏洞名称 类型 数量为发现电子邮件地址模式；漏洞等级为信息泄露 1；第3列为低危。
漏洞名称 类型 数量为登录验证码检测；漏洞等级为逻辑错误 1；第3列为低危。
漏洞名称 类型 数量为响应头Server字段检测；漏洞等级为信息泄露 1；第3列为低危。
漏洞名称 类型 数量为启用TRACE 和 TRACK HTTP方法；漏洞等级为命令注入 1；第3列为低危。
漏洞名称 类型 数量为危险的HTTP请求方法；漏洞等级为命令注入 1；第3列为低危。
漏洞名称 类型 数量为恶意链接检测；漏洞等级为外链 4；第3列为信息。
漏洞名称 类型 数量为响应头X-XSS-Protection字段检测；漏洞等级为跨站腳本攻击 1；第3列为信息。

[Page: 6]
## 3.1 高危漏洞

[... middle omitted ...]

响应头X-XSS-Protection字段检测 信息收起详情为1. 0：关闭对浏览器的xss防护。；第2列为2. 1：开启xss防护。 3. 1；mode=block：开启xss防护并通知浏览器阻止而不是过 滤用户注入的脚本。。
响应头X-XSS-Protection字段检测 信息收起详情为详情；第2列为响应头未检测到X-XSS-Protection字段 GET http://rsbot.lvluoyun.com/。
响应头X-XSS-Protection字段检测 信息收起详情为请求；第2列为Host: rsbot.lvluoyun.com Connection: Keep-alive Accept: text/plain User-Agent: Mozilla/5.0 (Windows; U; Windows NT 5.1; zh-CN; rv:1.9.1) Gecko/20090624 Firef ox/3.5。
第2列为响应 date:Thu, 06 Apr 2023 07:52:50 GMT content-type:text/html；第3列为HTTP/1.1 200 OK content-location:http://rsbot.lvluoyun.com/ accept-ranges:bytes vary:Accept-Encoding server:***** last-modified:Thu, 20 Oct 2022 02:51:30 GMT connection:close etag:"44b-5eb6e66fe1f63"。
表格3：
列包括：高危、漏洞在这个级别通常被披露与安全相关的信息，这可能导致误用或利用。例子包括源代码披露或传播身份验证凭证没有加密的通道。。
高危为中危；漏洞在这个级别通常被披露与安全相关的信息，这可能导致误用或利用。例子包括源代码披露或传播身份验证凭证没有加密的通道。为入侵者可以收集敏感信息应用平台，如准确版本的软件使用。根据这些信息，入侵者可以很容易地利用已知的漏洞特定软件版本。其他类型的敏感信息可能会被披露几行源代码或隐藏目录。。
高危为低危；漏洞在这个级别通常被披露与安全相关的信息，这可能导致误用或利用。例子包括源代码披露或传播身份验证凭证没有加密的通道。为基本信息披露（如web服务器类似，编程语言）可能会使入侵者发现其他漏洞。但缺乏这些信息并不使漏洞难找到。。
高危为信息；漏洞在这个级别通常被披露与安全相关的信息，这可能导致误用或利用。例子包括源代码披露或传播身份验证凭证没有加密的通道。为信息收集的问题包括可见的web应用程序的平台，信息代码，或者架构。它也可以包括web应用程序的用户信息。。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.