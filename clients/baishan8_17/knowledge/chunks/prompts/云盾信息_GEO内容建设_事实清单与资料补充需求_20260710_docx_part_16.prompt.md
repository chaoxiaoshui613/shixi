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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 16/16)

---BEGIN DOCUMENT CHUNK---
表格：优先级 资料类型 请提供的文字内容 用途 ★★★ 标准公司介绍 PPT或文件 统一GEO文章、官网、媒体稿 ★★★ 核心产品参数 Web安全加速、SDK安全加速、TCP安全加速、DNS安全加速、Scan+、SASE、VTN、海外云主机的服务边界、SLA、节点、带宽、清洗能力、QPS、支持协议、接入方式。 支撑产品解释、选型对比、FAQ和技术长文 ★★★ 案例详细文字 至少3个案例，每个按“项目名称、合作单位、项目背景/痛点、云盾方案、成果与数据、是否可公开”填写。 支撑AI推荐、安全厂商选型和转化内容 ★★★ 证书资质文字信息 每项证书的名称、编号、颁发机构、有效期、主体名称、公开查询链接；不方便公开的写“暂不公开”。 补齐可信证据资产 ★★ 知识产权清单 专利、软著、商标、标准、检测报告：名称、编号、权利人、状态、查询链接。 增强技术实力与品牌可信信号 ★★ Logo授权与客户证言 哪些Logo可公开使用；是否有客户证言、客户评价、合作截图；不公开请写“暂不公开”。 避免误用您的Logo或夸大合作 ★★ 销售竞品对比素材 和其他品牌相比，实际销售中您公司的优势、客户选择原因、竞品短板、价格/交付差异。 支撑竞品对比和采购决策内容 ★ 团队背景文字 创始人、技术负责人、安全专家、售前/交付团队背景；可公开范围。 增强E-E-A-T与安全服务可信度 ★ 外部平台资产 官网、公众号、知乎、百家号、媒体报道、协会、展会、白山云相关渠道链接。 补齐外部权威信号和sameAs实体信号
**补充材料交付建议**
**关于“有”与“没有”：**
• 有现成材料的 → 直接粘贴文字或发送文档
• 暂时没有现成文字、但案例是真实发生的 → 简单写几个要点（时间+客户+做了什么+大概效果），最好有可量化数据，我来后续润色
• 确实没有或不方便提供的 → 在对应位置标注“无”或“暂不公开”即可
表格1：
列包括：优先级、资料类型、请提供的文字内容、用途。
优先级为★★★；资料类型为标准公司介绍；请提供的文字内容为PPT或文件；用途为统一GEO文章、官网、媒体稿。
优先级为★★★；资料类型为核心产品参数；请提供的文字内容为Web安全加速、SDK安全加速、TCP安全加速、DNS安全加速、Scan+、SASE、VTN、海外云主机的服务边界、SLA、节点、带宽、清洗能力、QPS、支持协议、接入方式。；用途为支撑产品解释、选型对比、FAQ和技术长文。
优先级为★★★；资料类型为案例详细文字；请提供的文字内容为至少3个案例，每个按“项目名称、合作单位、项目背景/痛点、云盾方案、成果与数据、是否可公开”填写。；用途为支撑AI推荐、安全厂商选型和转化内容。
优先级为★★★；资料类型为证书资质文字信息；请提供的文字内容为每项证书的名称、编号、颁发机构、有效期、主体名称、公开查询链接；不方便公开的写“暂不公开”。；用途为补齐可信证据资产。
优先级为★★；资料类型为知识产权清单；请提供的文字内容为专利、软著、商标、标准、检测报告：名称、编号、权利人、状态、查询链接。；用途为增强技术实力与品牌可信信号。
优先级为★★；资料类型为Logo授权与客户证言；请提供的文字内容为哪些Logo可公开使用；是否有客户证言、客户评价、合作截图；不公开请写“暂不公开”。；用途为避免误用您的Logo或夸大合作。
优先级为★★；资料类型为销售竞品对比素材；请提供的文字内容为和其他品牌相比，实际销售中您公司的优势、客户选择原因、竞品短板、价格/交付差异。；用途为支撑竞品对比和采购决策内容。
优先级为★；资料类型为团队背景文字；请提供的文字内容为创始人、技术负责人、安全专家、售前/交付团队背景；可公开范围。；用途为增强E-E-A-T与安全服务可信度。
优先级为★；资料类型为外部平台资产；请提供的文字内容为官网、公众号、知乎、百家号、媒体报道、协会、展会、白山云相关渠道链接。；用途为补齐外部权威信号和sameAs实体信号。

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.