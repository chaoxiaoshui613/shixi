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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 1/16)

---BEGIN DOCUMENT CHUNK---
# **文档说明**
本文件包含两个部分：第一部分为基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）；第二部分为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。

## **一、企业基础信息**
表格：项目 内容 来源 公司全称 上海云盾信息技术有限公司 来源：企查查 品牌简称 云盾 / YUNDUN 来源：云盾信息.xlsx；官网 英文名/海外传播名 Shanghai Yundun Information Technology Co., Ltd.；YUNDUN 来源：企查查；正式英文口径仍需要贵司确认 统一社会信用代码 913101125791845496 来源：企查查 法定代表人 苗辉 来源：企查查 登记状态 存续（在营、开业、在册） 来源：企查查 成立日期 2011-07-28 来源：企查查 注册资本 6000万元 来源：企查查 实缴资本 6000万元 来源：企查查 企业类型 有限责任公司（外商投资企业法人独资） 来源：企查查 组织机构代码 57918454-9 来源：企查查 工商注册号 310117002854001 来源：企查查 纳税人识别号 913101125791845496 来源：企查查 纳税人资质 一般纳税人 来源：企查查 国标行业 其他技术推广服务（M7519） 来源：企查查 企查查行业 IT技术服务 来源：企查查 所属集团 白山云科技 来源：企查查 产品信息 云盾；当前A轮；累计融资1次 来源：企查查 注册地址 上海市闵行区中春路7001号2幢3楼C3058室（邮编200000） 来源：企查查 通信地址 上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报） 来源：企查查 联系电话 400-800-9189 邮箱 baidonglei@yundun.com 来源：企查查 官网 www.yundun.com 来源：官网 经营范围 信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；计算机软硬件、安防监控设备批发零售。【依法须经批准的项目，经相关部门批准后方可开展经营活动】 来源：企查查 品牌定位 AI驱动的安全加速专家 来源：云盾信息关键词问题.xlsx；需贵司确认 使命 构建数字世界的安全感 来源：官网，需贵司确认 愿景 成为最受信赖的安全企业 来源：官网，需贵司确认 核心价值观 创新、开放、激情、诚信、责任 需贵司确认
企业描述（可用于基本介绍）：
上海云盾信息技术有限公司，2011年7月成立于中国·上海，公司依托大数据、AI、零信任等技术和全球安全加速网络，面向企业数字业务提供安全加速、DDoS/CC/WAF防护、防爬虫、业务安全、SASE及安全专家服务等一体化解决方案。（正式用于官网、GEO内容、媒体稿或AI语料前，需客户确认公司定位、产品范围、关键数据）。
表格1：
列包括：项目、内容、来源。
项目为公司全称；内容为上海云盾信息技术有限公司；来源为来源：企查查。
项目为品牌简称；内容为云盾 / YUNDUN；来源为来源：云盾信息.xlsx；官网。
项目为英文名/海外传播名；内容为Shanghai Yundun Information Technology Co., Ltd.；YUNDUN；来源为来源：企查查；正式英文口径仍需要贵司确认。
项目为统一社会信用代码；内容为913101125791845496；来源为来源：企查查。
项目为法定代表人；内容为苗辉；来源为来源：企查查。
项目为登记状态；内容为存续（在营、开业、在册）；来源为来源：企查查。
项目为成立日期；内容为2011-07-28；来源为来源：企查查。
项目为注册资本；内容为6000万元；来源为来源：企查查。
项目为实缴资本；内容为6000万元；来源为来源：企查查。
项目为企业类型；内容为有限责任公司（外商投资企业法人独资）；来源为来源：企查查。
项目为组织机构代码；内容为57918454-9；来源为来源：企查查。
项目为工商注册号；内容为310117002854001；来源为来源：企查查。
项目为纳税人识别号；内容为913101125791845496；来源为来源：企查查。
项目为纳税人资质；内容为一般纳税人；来源为来源：企查查。
项目为国标行业；内容为其他技术推广服务（M7519）；来源为来源：企查查。
项目为企查查行业；内容为IT技术服务；来源为来源：企查查。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.