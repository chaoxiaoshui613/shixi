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

Document: Web安全加速操作手册.pdf (part 1/11)

---BEGIN DOCUMENT CHUNK---
# Web 安全加速操作手册
上海云盾信息技术有限公司
2020 年 12 月 16 日
1 / 60

## 目录
产品说明.. . 5 
二、 产品定位 .. . 5 
三、 产品特色 . 5 
四、 快速接入 . 6 
4.1. 添加网站 . . 6 
4.1.1. 添加网站 . . 6 
4.1.2. 加速域名说明 
4.2. 设置源站配置. 
4.2.1. 配置源站信息 
4.2.2. 源站配置说明 . 8 
4.3. 开启加速开关 .. 9 
4.3.1. 域名审核 . .. 9 
4.3.2. 接入方式 . .. 9 
4.4. 开启加速开关. .. 11 
五、 功能详解 .. 11 
5.1. 业务列表 .. 11 
5.1.1. 显隐性转发. ... 11 
5.1.2. 回源配置 ... 12 
5.1.3. 性能优化 . ... 14 
5.1.4. 高级缓存 . ... 17 
5.1.5. 应用安全 . ... 20 
5.1.6. 内容安全 .22 
5.1.7. 业务安全 . ... 25 
5.1.8. 精准访问控制 .. 27 
5.1.9. 网络安全 . ... 32 
5.1.10. 批量操作 . .. 33 
5.2. 分组管理 . .. 48 
5.2.1. 分组管理 . ... 48 
5.2.2. 分组批量配置 . ... 48 
5.2.3. 分组清理缓存 . ... 49 
5.2.4. 分组管理 . ... 49 
5.2.5. 删除分组 . ... 50 
5.3. 预热刷新 .. ... 50 
5.3.1. 清理缓存 . ... 51 
5.3.2. 缓存预热 . ... 52 
5.4. 配置模板 .. ...... 52 
5.4.1. 新增/修改配置模板. ... 52 
5.4.2. 绑定至业务. ... 53 
5.5. 证书管理 . ... 54 
5.5.1. 申购证书 . ... 54 
5.5.2. 上传证书 . .. 54 
5.5.3. 下载证书 . ... 55 
5.5.4. 证书关联 .. .. 55 
5.5.5. 编辑证书 ... 56 
5.5.6. 删除证书 . ... 56 
5.6. 任务列表 . ... 57 
5.6.1. 批量任务 . ... 57 
5.6.2. 清理缓存 . ... 58 
5.6.3. 缓存预热 ... 58 
5.7. 统计报表 . ... 58 
5.8. 操作记录 . ... 60

## 一、 产品说明
表格：文档目的 说明“Web安全加速”的操作流程。 文档概要 本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等 文档读者 销售、售后、客户 名词解释 无
表格1：
列包括：文档目的、说明“Web安全加速”的操作流程。。
文档目的为文档概要；说明“Web安全加速”的操作流程。为本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等。
文档目的为文档读者；说明“Web安全加速”的操作流程。为销售、售后、客户。
文档目的为名词解释；说明“Web安全加速”的操作流程。为无。

## 二、 产品定位
YUNDUN Web 安全防护解决方案是针对 Web/API 等在线业务提供的一站式安全解决方案。以替身的攻防思想，基于大数据、AI技术和健壮的全球网络资源，一站式解决在线业务的应用漏洞、黑客渗透、爬虫 Bot、DDoS 等安全威胁，满足合规要求，并可保持或提高服务质量，全面提高用户体验。目前方案支持IPv4/IPv6 双栈自适应。

## 三、 产品特色
➢ 性能优化：前端优化、链路优化；
➢ 移动优化：协议优化，内容优化，高效链路；
➢ 统计报告：精细化的服务统计报表，提供原始日志下载；
➢ 免费 5Mbps/月的带宽峰值，不限流量，节点根据网站信誉度分配；
➢ AI+语义+智能规则多引擎驱动，支持定向威胁诱捕；
➢ 网站快照，内容防篡改，多次大型网络安保无一被黑；
➢ Bot风险管理、智能人机识别、精细化访问控制；

## 四、 快速接入
将网站快速接入 Web 安全加速，具体步骤如下：

## 4.1.1. 添加网站
登录上海云盾控制台，选择【云安全加速--Web 安全加速—业务列表】，点击【添加网站】按钮，在弹出的窗口中输入域名，点击添加按钮；

## 4.1.2. 加速域名说明
➢ 支持泛域名添加，添加后将实现对其所有次级域名加速的效果；
➢ 加速域名不支持重复添加，若遇到“域名已经存在”的问题，请联系技术支持处理；
➢ Web 安全加速体验版套餐支持添加域名无限制，但功能配置模块有限；
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.