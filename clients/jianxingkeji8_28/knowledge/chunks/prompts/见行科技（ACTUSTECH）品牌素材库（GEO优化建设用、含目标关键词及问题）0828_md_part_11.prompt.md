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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 11/18)

---BEGIN DOCUMENT CHUNK---
序号为56；软件著作权名称为智能机械主轴跳动检测系统V1.0；授权号为2019SR0784859。
序号为57；软件著作权名称为基于人工智能的在线缺陷监测系统V1.0；授权号为2019SR0784869。
序号为58；软件著作权名称为智能高精度位移振动角度综合检测分析软件V1.0；授权号为2019SR0786017。
序号为59；软件著作权名称为纳米级分辨率电涡流位移传感器实时检测控制系统V1.0；授权号为2022SR0041645。
序号为60；软件著作权名称为精密位移传感器实时数据智能显示采集系统V1.0；授权号为2022SR0042191。
序号为61；软件著作权名称为精密位移传感器无线数据自动化标定系统V1.0；授权号为2022SR0055457。
序号为62；软件著作权名称为精密位移传感器智能在线检测数据监控系统V1.0；授权号为2022SR0055493。
序号为63；软件著作权名称为电容型电子塞尺实时数据显示系统V1.0；授权号为2022SR0371466。
序号为64；软件著作权名称为飞机复合材料大型结构件成型质量检测系统V1.0；授权号为2022SR0377886。

## 六、标准制定完整清单
表格1：
列包括：序号、标准名称、标准类别、标准号、发布日期、实施日期。
序号为1；标准名称为电涡流位移传感器；标准类别为企业标准；标准号为Q/JX12311-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为2；标准名称为电容位移传感器；标准类别为企业标准；标准号为Q/JX12312-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为3；标准名称为电涡流传感器状态校验仪校准规范；标准类别为国家标准；标准号为/；发布日期为2021-12-10；实施日期为2022-12-31。
序号为4；标准名称为电涡流转速、位移复合式传感器校准规范；标准类别为国家标准；标准号为MTC6-2023-03；发布日期为2023-06-13；实施日期为2025-06-30。
序号为5；标准名称为纳米技术-微纳米位移测量电涡流法；标准类别为国家标准；标准号为/；发布日期为初评审通过；实施日期为/。
序号为6；标准名称为纳米级电涡流位移传感器；标准类别为团体标准；标准号为T/AHMT 1-2025；发布日期为2025-09-19；实施日期为2025-09-19。
序号为7；标准名称为高精度传感器标定和测试技术规范 电涡流位移传感器；标准类别为团体标准；标准号为T/JQR 22-2026；发布日期为2026-04-27；实施日期为2026-05-04。

## 七、荣誉奖项完整清单
> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。
表格1：
列包括：序号、荣誉称号、颁发部门、批准日期、证书编号。
序号为1；荣誉称号为科技型中小企业；颁发部门为安徽省科技厅；批准日期为2020.03.20；证书编号为—。
序号为2；荣誉称号为中国计量测试学会会员单位；颁发部门为中国计量测试学会；批准日期为1905-07-12；证书编号为—。
序号为3；荣誉称号为合肥市重点产业企业（高端装备）；颁发部门为合肥市经信局；批准日期为2021.2.5；证书编号为—。
序号为4；荣誉称号为合肥市半导体行业协会会员单位；颁发部门为合肥市半导体行业协会；批准日期为2021.1.1；证书编号为—。
序号为5；荣誉称号为安徽省半导体行业协会会员单位；颁发部门为安徽省半导体行业协会；批准日期为1905-07-13；证书编号为—。
序号为6；荣誉称号为合肥市庐州产业创新团队；颁发部门为中共合肥市委组织部（合肥市人才工作领导小组）；批准日期为2021.4.22；证书编号为2020-3-005A。
序号为7；荣誉称号为ICCIA中国集成电路零部件创新联盟会员单位；颁发部门为ICCIA中国集成电路零部件创新联盟；批准日期为1905-07-16；证书编号为—。
序号为8；荣誉称号为ISO9001质量管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
序号为9；荣誉称号为ISO14001环境管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
序号为10；荣誉称号为ISO45001职业健康安全管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.