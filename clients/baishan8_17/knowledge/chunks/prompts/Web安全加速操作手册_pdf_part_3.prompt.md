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

Document: Web安全加速操作手册.pdf (part 3/11)

---BEGIN DOCUMENT CHUNK---
a) 将域名托管到 YUNDUN DNS 安全加速，并添加相应主机头的 A 记录或 CNAME 记录，详见 DNS 安全加速操作文档；
b) 网站审核通过后，选择 NS模式，并开启网站功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）。

## 4.4. 开启加速开关
验证 Web 安全加速服务是否生效：在添加完 CNAME 记录或开启 NS 模式后，一般会在 3-5 分钟生效。您可以本地 ping 所添加的加速域名，ping 出的结果为对应的CNAME 值或解析到Web安全加速节点，即表示 Web 安全加速功能生效。

## 5.1. 业务列表
在Web安全加速网站控制台，支持对添加的加速域名，进行【显隐性转发】【回源配置】、【性能优化】、【高级配置】、【应用安全】、【内容安全】、【业务安全】、【精准访问控制】、【网络安全】设置。

## 5.1.1. 显隐性转发
【Web 安全加速-业务列表】点击更多按钮，弹出显隐性转发按钮，点击显隐性转发按钮后，弹出显隐性转发配置窗口；
将请求自动重定向到指定 URL；
开启该功能后，控制台内相关功能配置将不再生效
表格：网站 接入状态/服务状态 接入模式 域名节点调究 操作 ① 审核中 0 CNAME O NS 回源√ 控制台 更多 © 未接入 O CNAME O NS WEB安全加速网络 控制台更多 0 未启用 CNAME NS 0 O 回源 显隐性转发
表格1：
列包括：网站、接入状态/服务状态、接入模式、域名节点调究、操作。
接入状态/服务状态为① 审核中；接入模式为0 CNAME O NS；域名节点调究为回源√；操作为控制台 更多。
接入状态/服务状态为© 未接入；接入模式为O CNAME O NS；域名节点调究为WEB安全加速网络；操作为控制台更多。
接入状态/服务状态为0 未启用；接入模式为CNAME NS 0 O；域名节点调究为回源；操作为显隐性转发。

## 5.1.2. 回源配置
【Web安全加速-业务列表】点击【控制台】按钮，进入【回源配置】；

## 5.1.2.1.源站设置
支持指定回源地址和监听端口，支持回源到 IP 及域名。具体信息请参考快速接入-源站设置；

## 5.1.2.2.回源 HOST
自定义 Web安全加速节点取源站数据时所需访问的 WEB 服务器域名；

## 5.1.2.3.Range 回源
需要源站支持 Range请求，开启后可以按块缓存，按需回源，提高缓存命中率和相应速度；
Range 回源 需要源站支持Ranqe请求，开启后可以按块缓存，按需回源，提高缓存命中率和响应速度 
OFF 
只对下面这些文件后缀名生效 
视频：AVI,MP4、RMVBFLV、WMV,MOV,3GP、ASF、MPG,F4V、MKV,VOB、M3U8、TS、DAT、RM 
音频：MP3、OGG、M4A、WMA、AIF、AU 
安装包：APK、ZIP、EXE、RAR、IPA、PXL、DEB、SIS、JAR、XAP 
其他: SO. CUE. CCD. MDS. IMG. 7Z. CAB. DHP. GZ. ISO. MPO. PBCV. PXL. ONP. P00, XY. XY2

## 5.1.2.4.回源请求时长
安全节点的回源请求 TCP 建连超时等待时间。默认值为 30 秒，最高不超过300 秒；
回源请求时长 
安全节点的回源清求TCP建连超时等待时间默认为30秒，您可以根据实际需求设置国源清求的最长等待时间，最长不超过300s。

## 5.1.2.5.回源健康检查
对于存在多个源 IP时，当安全节点在指定时间间隔内回源到某个源的失败次数连续超过指定次数时，将在指定时间内禁用此源 IP。
回源健康检查 对于存在多个源IP，当安全节点在指定时间间隔内回源到某个源的失败次数超过指定次数时，将在指定时间内禁用此源IP 
回源失败次数 
回源失败统计时间间隔 
回源失败禁用不可用IP时间

## 5.1.2.6.回源保持长连接
回源使用连接保活可以复用现有的连接（需源服务器支持 keepalive），避免每次请求都重新建立 TCP请求，可大幅提升回源性能，减小延迟。

## 5.1.3. 性能优化
【Web安全加速-业务列表】点击【控制台】按钮，进入【性能优化】；

## 5.1.3.1.高级缓存
该功能可以针对不同“后缀名”和“目录路径”及“精确匹配”的资源进行服务器缓存的设置，您可自定义资源的缓存过期时间，且支持设置缓存策略优先级。
➢ 控制台里默认添加了一条静态资源缓存规则，点击编辑可进行修改。
➢ 点击【新增】，增加缓存规则，下拉选择后缀名、精确匹配、模糊匹配、目录、游客缓存类型。

## ➢ 说明
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.