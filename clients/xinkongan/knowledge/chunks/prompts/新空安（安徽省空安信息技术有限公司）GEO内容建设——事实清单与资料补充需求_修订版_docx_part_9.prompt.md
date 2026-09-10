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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 9/21)

---BEGIN DOCUMENT CHUNK---
解决方案概述：为乡镇综合安全治理提供低空数字化应用场景，开展安全巡查、应急处置、宣传警示等“无人机+”应用。
成果与数据：2024年8月落地，“中国农村改革第一村”探索“无人机+”数字乡村转型示范。**
**项目名称：守护巢湖（防汛/湿地）
合作单位：合肥消防
项目背景/痛点：巢湖岸线长、湿地范围广，汛期地面巡检力量不足。
解决方案概述：新空安无人机管理平台携手大疆机场守护巢湖沿岸，自动化巡检；汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。
成果与数据：解决地面巡检力量不足，提高水域管理数字化科技化水平，保障江河安澜、助力安全度汛；2024年8月获大疆行业应用推荐。**
**项目名称：高速交警低空治理
合作单位：郴州高速交警
项目背景/痛点：高速公路事故处置时间长，现场勘察难，二次事故风险高。
解决方案概述：使用新空安接警侦查系统处理事故，系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。
成果与数据：2024年9月实战应用，缩短事故处置时间、降低二次事故风险。**
**项目名称：交通勘察
合作单位：合肥交警
项目背景/痛点：交通事故现场人工勘察丈量效率低、绘图不规范，易造成拥堵与二次事故。
解决方案概述：无人机空中勘察与事故全景还原（公司拥有“基于低空高精度技术的交通事故全景还原系统”软件著作权及相关发明专利），自动生成符合GA/T 49-2019标准的勘察图。
成果与数据：比例尺误差＜10cm，事故勘察由人工丈量升级为无人机自动化作业，效率与证据规范性显著提升。**
**1.2 标杆项目详情（★★★）**
表格：项目名称 需要的文字信息 合肥“空中之翼”机巢矩阵 项目名称：合肥“空中之翼”机巢矩阵
合作单位：合肥市公安局交警支队
项目背景/痛点：城区交管执法存在盲区，警力不足，巡检效率低。
解决方案概述：合肥交警联合新空安打造“空中之翼”机巢矩阵，网格化自动巡控、多机同屏轮巡、全天候执勤。
成果与数据：2025年4月建成；2025年12月升级为全国首个“无人机+高速管理”示范场景。 合肥交警“无人机+高速管理” 项目名称：合肥交警“无人机+高速管理”
合作单位：合肥市公安局交警支队
项目背景/痛点：高速公路巡检人力不足、事故处置慢、执法闭环缺失。
解决方案概述：全国率先打造“无人机+高速管理”超级场景，约每10公里布设机场、指挥端统一管理，覆盖道路设施/路面隐患巡检、事故处置、交通流量巡检、交通违法巡查。
成果与数据：2025年12月落地，为全国首个“无人机+高速管理”超级示范场景；公开报道已实现合肥绕城105公里高速全覆盖。 合肥“一网统飞”平台 项目名称：合肥“一网统飞”平台
合作单位：国际先进技术应用推进中心（合肥）
项目背景/痛点：政务飞行资源分散、重复采购、空域冲突、数据孤岛。
解决方案概述：全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，以统一服务、统一智能分析、统一飞行控制、统一时空信息、统一数据管理五大系统构建低空数字底座。
成果与数据：2025年8月上线，打造全国低空政务飞行改革样板，实现从“单机作战”到“城市级智能体”的跨越。【飞行数据】累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个，为全国首个城市级平台（累计飞行超3万架次）。
**二、量化数据（★★★）**
**请提供以下数据的文字版本：**
1. 城市覆盖数据：覆盖32省级行政区，100余地市。
2. 用户构成数据：服务全国320+政企客户，以政府客户（公安、交警、消防、城管、水利、林业、数据资源管理等政务部门）为主体，
3. 机场管理数据：平台兼容大疆机场1/2/3全系列，已经接入管理机场数量1200+。
4. 飞行数据：平台累计调度飞行总架次45000+架次，累计总时长14000+小时，累计飞行里程超15万公里。
**三、证书资质文字信息（★★）**
*不需要提供证书扫描件，请将以下文字字段直接粘贴到文档中即可。*
**需要补充的证书文字信息：**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.