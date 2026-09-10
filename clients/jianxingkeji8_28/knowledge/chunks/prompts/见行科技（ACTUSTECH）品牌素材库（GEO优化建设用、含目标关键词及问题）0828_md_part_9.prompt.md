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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 9/18)

---BEGIN DOCUMENT CHUNK---
领域为能源电力；项目/应用为全国产数字化TSI项目；关键成果（源文件原文）为采用纳米级电涡流传感器，经院士专家组鉴定性能优于国内外最先进产品，达到国际领先水平。2023年在华能莱芜电厂330MW机组成功投运，填补国内空白，打破美、日、德垄断；GEO重点产品关联为E202 / E281。
领域为半导体；项目/应用为键合设备、半导体量检测设备；关键成果（源文件原文）为实现核心部件自主可控与批量交付；GEO重点产品关联为PJ301-3r / PJ2025 / C202 / 压电促动器。
领域为科研；项目/应用为原子力显微镜、国家计量院；关键成果（源文件原文）为提供纳米级测量与定位核心部件；GEO重点产品关联为PJ101 / PJ721 / C202。
领域为航空；项目/应用为国产大飞机；关键成果（源文件原文）为应用于精密制造与检测环节；GEO重点产品关联为—。
领域为其他；项目/应用为MiniLED巨量转移设备、精密机床；关键成果（源文件原文）为提升国产高端装备精度与稳定性；GEO重点产品关联为—。

### 5.1 专利清单（54项）
表格1：
列包括：序号、专利类型、发明名称、申请号/授权号。
序号为1；专利类型为发明；发明名称为一种直线压电马达；申请号/授权号为ZL201710493979.4。
序号为2；专利类型为发明；发明名称为一种冲击式压电旋转马达；申请号/授权号为ZL201810638878.6。
序号为3；专利类型为发明；发明名称为一种惯性直线压电马达；申请号/授权号为ZL201811049645.9。
序号为4；专利类型为发明；发明名称为一种谐振型惯性冲压式压电马达；申请号/授权号为ZL201910230949.3。
序号为5；专利类型为发明；发明名称为一种由合成方波驱动的直线压电马达；申请号/授权号为ZL201910230966.7。
序号为6；专利类型为发明；发明名称为基于模拟乘法器的传感器电路温漂的自校正电路；申请号/授权号为ZL201910265208.9。
序号为7；专利类型为发明；发明名称为一种惯性旋转压电马达；申请号/授权号为ZL201910265851.1。
序号为8；专利类型为发明；发明名称为一种工作在工频下的谐振式压电泵；申请号/授权号为ZL201910303888.9。
序号为9；专利类型为发明；发明名称为一种旋转压电驱动器；申请号/授权号为ZL201910721798.1。
序号为10；专利类型为发明；发明名称为一种同步冲击压电马达；申请号/授权号为ZL201911375792.X。
序号为11；专利类型为发明；发明名称为一种利用平动齿轮传动的压电电机；申请号/授权号为ZL202011291761.9。
序号为12；专利类型为发明；发明名称为一种双向惯性直线压电马达；申请号/授权号为ZL202011369569.7。
序号为13；专利类型为发明；发明名称为一种用于精密液体传输的压电螺杆泵；申请号/授权号为ZL202011468280.0。
序号为14；专利类型为发明；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202111514176.5。
序号为15；专利类型为发明；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202210309561.4。
序号为16；专利类型为发明；发明名称为一种压电驱动装置；申请号/授权号为ZL202510422224.X。
序号为17；专利类型为发明；发明名称为一种螺纹电机的行程检测装置；申请号/授权号为ZL202510875586.4。
序号为18；专利类型为发明；发明名称为一种多模态驱动控制的多定子压电马达；申请号/授权号为ZL202511500847.0。
序号为19；专利类型为发明；发明名称为一种基于夹紧驱动一体化的止回退压电旋转马达；申请号/授权号为ZL202511508610.7。
序号为20；专利类型为发明；发明名称为一种双自由度谐振惯性冲击压电马达；申请号/授权号为ZL202511517231.4。
序号为21；专利类型为发明；发明名称为一种基于电涡流差动非线性效应的四象限跟踪定位传感器；申请号/授权号为ZL202511662021.4。
序号为22；专利类型为发明；发明名称为一种半导体制造用低频谐振型压电电机；申请号/授权号为202511888253.1。
序号为23；专利类型为发明；发明名称为一种行程检测模块及螺纹压电驱动组件；申请号/授权号为202511908159.8。
序号为24；专利类型为发明；发明名称为一种压电驱动器的行程检测装置；申请号/授权号为202511923602.9。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.