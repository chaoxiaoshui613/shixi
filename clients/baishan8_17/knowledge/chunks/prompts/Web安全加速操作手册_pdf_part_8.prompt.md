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

Document: Web安全加速操作手册.pdf (part 8/11)

---BEGIN DOCUMENT CHUNK---
匹配字段为请求协议；字段描述为POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等；匹配逻辑为属于 不属于。
匹配字段为设备类型；字段描述为访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等；匹配逻辑为等于 不等于。
匹配字段为IP类型；字段描述为访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵；匹配逻辑为等于 不等于。
匹配字段为后缀；字段描述为尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等；匹配逻辑为等于 不等于。
匹配字段为服务端口；字段描述为请求的云安全节点的服 务器端口，如 80，443；匹配逻辑为等于 不等于。
匹配字段为IP请求频率 单IP 单 URL 请求频率；字段描述为客户端发出请求的频率 客户端发出单个 URL 的；匹配逻辑为• 大于 X秒Y次 • 大于 X秒Y次。
匹配字段为源响应状态码；字段描述为源服务器响应的请求状 态码，如403，404，405 等；匹配逻辑为状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次。

## 5.1.8.2.新增精准访问控制策略
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略；

## 匹配条件
处置方式

## ➢ 管理规则
用户可对已添加的规则进行暂停、启用、删除、刷新、优先级排序等操作、以及通过处置方式或者匹配条件进行搜索

## ➢ 策略管理页面-匹配记录
点击匹配记录按钮，将跳转至统计报表-精准访问控制页面，并默认筛选该规则的命中记录；

## 5.1.9.1.防 DDoS
体验版不支持防 DDoS，如遇 DDoS 攻击，YUNDUN 会将域名解析回源停止服务；
已开启套餐所分配的资源池内全力防御服务；

## 5.1.9.2.网络安全
基于 DNS 安全流量接管，隐藏源服务器 IP；

## 5.1.10.1. 批量添加网站
在【Web 安全加速-业务列表】处点击“批量添加网站”按钮，进入“批量添加网站”页面；
批量添加网站：一次性最多添加 500 个网站，使用回车键分隔多个网站；
➢ 是否为网站添加源 IP：选中后，会弹出添加源站操作，点击添加，弹出新增源站设置窗口；
➢ 是否添加到分组：选中后，会弹出添加到分组操作，点击添加，弹出新增源站设置窗口；
注意：本次添加源站仅允许添加 80、443 端口的源站；即在批量添加网站时，
网站所能添加源 IP最多有两个监听端口的源站数据；

## 5.1.10.2. 批量配置
用户勾选需要批量配置的网站，勾选完成后，点击“批量配置”按钮，跳转至批量配置页面；（可提前勾选或进入批量配置后再次选择确认）
注：仅允许审核通过、审核中的域名进行批量配置；

## 5.1.10.2..1. 批量配置-域名选择
在批量配置页面，用户可根据自己的需求通过【手动选择】和【按组选择】的方式重新筛选域名；
当用户通过【手动选择】的方式点击清空已选后，用户可选择全选，也可查询后全选；（无法选择非审核通过、审核中的网站）
域名节点调度可批量修改域名节点状态；
保留原配置:针对所选网站，不做节点状态的修改；
回源：针对所选网站，网站批量回源；
Web安全加速网络：针对所选网站，批量修改为 Web安全加速网络；
TCP安全加速网络：针对所选网站，批量修改为 TCP安全加速网络；
注：当网站已开通 TCP安全加速套餐时，只能选择回源、TCP 安全加速网络，当切换为Web安全加速网络时会切换失败；
所选网站含有审核中网站时，不可点击域名节点调度配置按钮；

## 5.1.10.2..3. 回源配置-源站设置
可批量修改所选网站的源站设置；
源站设置策略分为：保留原配置、新增、修改
保留原配置：不对当前所选网站的源站做变更；
若用户仅使用 Web 安全加速体验版、高级版，用户网站所能添加的监听端
口为 80、443；
若用户使用 Web 安全加速商业版及以上或高防 IP 旗舰版及以上套餐，用户网站可添加非标端口；
修改-回源设置变更：基于监听端口修改源站配置，当所选网站未添加该端口时无效；
修改-监听端口变更：批量修改已有监听端口信息；（请您知悉：当变更后监听端口为多个时，线路设置中端口配置无效）
当回源设置变更时，线路设置的添加策略分为追加、覆盖添加；
追加：在当前端口已有源站的基础上新增主线路或备线路；
覆盖添加：删除当前端口已配置的源站，重新添加源 IP；

## 5.1.10.2..4. 性能优化-高级缓存
高级缓存开关新增保留原配置选项，即不对所选网站是否开启做调整；
缓存或不缓存的添加方式分为追加、覆盖添加两种；
追加：即在当前的基础上新增缓存或不缓存的数据；
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.