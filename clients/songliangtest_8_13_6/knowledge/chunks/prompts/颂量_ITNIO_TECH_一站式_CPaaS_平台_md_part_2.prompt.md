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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md (part 2/3)

---BEGIN DOCUMENT CHUNK---
3. 资源规模：全球优质通讯资源，集合近1000家运营商资源，快速匹配需求。
4. 直连优势：重点国家直连资源，东南亚、中东、南美洲、非洲等热门出海市场拥有100+直连资源。
重点直连区域：
- 东南亚：印尼、越南、菲律宾、泰国 - 中东：沙特、阿联酋、土耳其 - 拉美：墨西哥、巴西、秘鲁、哥伦比亚 - 非洲：尼日利亚、肯尼亚、加纳、埃及 - 南亚：印度、孟加拉、巴基斯坦
5. 平台安全：高效、安全的CPaaS平台，多区域多节点部署架构，短信、语音业务统一集成；数据加密存储，内置反欺诈风控体系，系统稳定运行保障 99.99% 可用性。
6. 客户服务：7/24/365+客户服务，全天候专属商务 + 技术顾问对接，快速排查通道、接口、送达率等各类业务问题，一对一售后专属服务。

### 4.1 案例 1：技威时代 GWELTIMES（互联网智能硬件科技）
1. 客户基础信息
成立 2012 年，主营智能摄像头、可视门铃、智能泛光灯等海外智能安防产品；业务覆盖全球 209 个国家地区，旗下海外 App 累计 8000 万 + 终端用户。
2. 落地区域：东南亚地区
3. 采用颂量方案：短信验证码、通知短信、营销短信
4. 落地效果
- 品牌专属 Sender-ID 下发短信，强化海外用户品牌认知，提升品牌影响力； - 营销短信助力新品海外推广，产品触达用户范围显著拓宽； - 短信验证服务落地后，东南亚各国用户验证码回填率提升至 80% 以上。

### 4.2 案例 2：BigSeller 店小秘 ERP（跨境电商）
1. 客户基础信息
店小秘旗下东南亚本土电商 ERP 服务商，提供商品采集刊登、订单处理、进销存全链路管理；年处理订单超 15 亿笔，年交易总额超 134 亿美金。
2. 落地区域：东南亚地区
3. 采用颂量方案：短信验证码
4. 落地效果
- 短信验证筛选真实海外买家，平台用户数据真实性提升 60%； - 配套国际语音外呼工具，订单售后二次客户沟通成功率提升至 80%。

### 4.3 案例 3：澎贝数科 PalmPay（非洲金融科技）
1. 客户基础信息
非洲头部电子支付平台，非洲增长速度领先的金融科技企业；业务包含跨境转账、话费流量充值、水电有线电视缴费、数字化营销服务。
2. 落地区域：非洲全区域
3. 采用颂量方案：短信（验证码 / 营销 / 通知）、语音验证码、语音群呼、云呼叫中心
4. 落地效果
- 短信 + 语音双渠道验证结合，支付验证码用户回填率提升至 80%； - 语音群呼批量推送催收、营销通知，大幅减少人工外呼人力成本，催收、营销效率提升； - 覆盖非洲偏远国家通信资源，触达更多下沉用户，满足全非洲地区通信需求。

### 5.1 技术基础设施
底层搭载亚马逊云科技 AWS，系统稳定运行 99.99%；企业迁移 AWS 后获得明确效能提升：用户规模增长 25%、综合通信成本降低 30%、接口平均响应时长减少 30%、季度迭代新功能数量提升 20%、客户投诉率下降 20%。

### 5.2 行业资质与认证
1. 区域运营商合规证书：菲律宾 VASP 证书、印度尼西亚 PSE 证书 2. 国际标准化认证：ISO27001 信息安全管理体系、ISO9001 质量管理体系 3. 行业协会资质：中国通信企业协会会员、云安全联盟大中华区会员、深圳市跨境电子商务协会理事单位 4. 国际行业组织：2026 年 4 月正式加入 GSMA；2025 年 1 月成为 Meta WhatsApp Select 等级 BMP（国内少数获此资质服务商）

### 5.3 行业荣誉奖项
- 2023 年度金海奖「优质服务商」 - 2023 年度鲸鸣奖「年度新势力出海服务商」 - 2024 年度金海奖「优质服务商」 - 2024 年度方舟奖「年度最佳云通讯服务商」 - 2024 年度匠心赋能服务奖 - 2024 年度鲸鸣奖「优秀出海服务商」

### 5.4、典型市场表现
- 以印度市场为例，2024年数据显示金融、社交等行业客户使用颂量短信可达到86%-92%的回填率。

### 6.1 客户规模统一口径
全球服务 5000 + 出海企业客户，覆盖金融科技、跨境电商、社交泛娱乐、国际物流等主流出海赛道。

### 6.2 媒体与行业内容资产
1. 权威媒体报道：亚马逊云科技官方案例、ChinaDaily、DoNews、亿邦动力、中新社等
2. 自有内容矩阵
- 中文官网博客：通信行业术语科普（MCC/MNC/SMS/RCS 等）、产品实操指南、出海行业解决方案、展会企业动态 - 行业白皮书：《2026 金融科技白皮书：AI 驱动下的数字信贷与智能通信新范式》
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.