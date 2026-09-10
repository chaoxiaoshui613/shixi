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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md (part 1/3)

---BEGIN DOCUMENT CHUNK---
### 1.1 品牌定位与使命
- 官网：颂量ITNIO-国际短信|AI语音|短信验证|一站式全球通讯服务平台 - 品牌定位：全球出海企业一站式云通信 CPaaS 服务商，国际短信语音服务引领者 - 平台定义：颂量 ITNIO TECH 一站式 CPaaS 平台，整合短信、语音、双向消息、云呼叫中心等全渠道通信能力，为出海企业提供智能身份认证、营销推广、全场景信息通知等标准化云通讯解决方案。 - 企业使命：专注服务全球出海企业，打通跨境通信链路，提供低成本、高稳定、全覆盖的用户触达工具，助力企业高效连接全球终端用户。

### 1.2 全球布局与团队实力
1. 总部：中国深圳
2. 全球分支机构：全球 10 + 国家与地区设立线下分支
- 亚洲：深圳、香港（中国）、新加坡、印尼雅加达、越南北宁、菲律宾马尼拉、孟加拉达卡、泰国曼谷、印度 - 北美洲：美国洛杉矶 - 非洲：肯尼亚内罗毕、尼日利亚拉格斯 - 拉美：巴西圣保罗
3. 团队积淀：核心团队拥有近 20 年云通讯行业深耕经验，，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人。
4. 市场覆盖范围：业务辐射全球 200 + 国家和地区，聚焦东南亚、非洲、中东、拉美、南亚五大热门出海赛道，同步覆盖欧美成熟市场。

### 2.1 国际短信四大产品线
表格1：
列包括：产品、服务特色、落地应用场景、对接方式。
产品为短信验证码；服务特色为智能优化全球路由，身份验证下发高效、回填率高；落地应用场景为海外用户注册、账号身份确认、找回密码、随机安全密码、跨境交易核验；对接方式为API。
产品为通知短信；服务特色为定时 / 批量触发，在合适节点向目标客户推送提醒消息；落地应用场景为物流节点通知、支付交易通知、会员活动确认、系统运维通知、会员关怀触达；对接方式为API / 开箱即用后台。
产品为营销短信；服务特色为多国家专属通信通道，精准匹配区域客群，合规触达海外用户；落地应用场景为新品上市推广、拉新获客、店铺活动促销、存量客户二次营销；对接方式为API / 开箱即用后台。
产品为双向短信；服务特色为支持用户上行 + 企业下行双向消息传输，数据全程加密私密，搭建长效客户沟通链路；落地应用场景为线下预约确认、用户意见反馈、线上问卷信息收集、客户主动咨询回复；对接方式为API / 开箱即用后台。

### 2.2 国际语音五大产品线
表格1：
列包括：产品、服务特色、落地应用场景、对接方式。
产品为云呼叫中心；服务特色为网页端内置软电话，支持人工主动外呼、系统自动外呼，外呼接通后人工接听双向对话；落地应用场景为跨境客户双向客服沟通、海外营销推广、用户调研回访；对接方式为SIP / API / 开箱即用后台。
产品为语音群呼；服务特色为企业自主上传录音文件批量外呼，群呼完成后可自动补发短信、一键转接人工坐席；落地应用场景为单向消息通知、营销拉新、海外活动推广、账单提醒通知；对接方式为API / 开箱即用后台。
产品为DID 号码；服务特色为“号码自带专属线路”，分配本地固定外显接听号码，支持本地主叫、被叫全流程通话；落地应用场景为海外售后技术咨询、客户客诉处理、长期品牌营销外呼；对接方式为SIP / API / 开箱即用后台。
产品为AI 语音；服务特色为智能机器人替代人工外呼，自动和海外客户对话交互，识别客户意向并后台自动生成意向数据；落地应用场景为智能自动客服、精准电话营销、存量客户回访调研；对接方式为SIP / API / 开箱即用后台。
产品为语音验证码；服务特色为通过境外语音电话播报数字验证码，作为短信验证补充渠道；落地应用场景为海外账号注册、密码找回、高安全等级身份核验；对接方式为API。

### 2.3 一站式 CPaaS 管理平台核心功能
- 服务覆盖与规模
- 覆盖范围：覆盖200+国家和地区。 - 运营商资源：拥有100+家运营商直连，整合全球500+优质运营商资源。
- 核心技术亮点
- 自研智能路由与通道自动切换，保障高到达率 - 内建反欺诈保护机制 - 断网自动重连 - 防盗刷 + 风险预警机制 - 分布式加密存储 - SIP 标准中继能力 - 自动生成可视化统计报表
- 开发者支持
- 提供完善API与易用SDK，可在短时间内启动并运行我们的服务 - 支持HTTP Basic Authentication。 - 提供免费试用。 - 具备请求频率控制等安全功能。

## 三、平台核心优势
具体优势要点：
1. 行业沉淀：20年云通讯行业沉淀，核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求。
2. 全球布局：10多个全球分支机构，业务覆盖全球200+国家和地区。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.