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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 14/18)

---BEGIN DOCUMENT CHUNK---
竞品公司为赛米精密；地区为中国；对标产品为六自由度定位台；核心精度/优势为设计分辨率2.5nm，250kg大负载，行程100mm/60°；主要应用行业为半导体、精密光学；市场定位为六自由度大负载定位平台；价格梯队为中；核心竞争劣势为分辨率2.5nm较粗糙，品牌知名度低；核心对标见行产品为SH-660 ↔ 见行无六足；核心参数差距为见行优势：纳米级精度远超2.5nm；采购/合作优势为六足大负载可互补。
竞品公司为三英精控；地区为中国；对标产品为纳米定位台、电容传感器、偏摆镜、气浮平台；核心精度/优势为国家级专精特新小巨人，闭环分辨率0.1nm，自研电容传感器；主要应用行业为半导体、大科学装置；市场定位为国产超精密运动控制标杆；价格梯队为中；核心竞争劣势为闭环线性度未公开0.02%级别，无ID芯片；核心对标见行产品为NS系列 ↔ 见行；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为国家标准制定者。
竞品公司为隐冠半导体；地区为中国；对标产品为精密运动台、压电产品、特种电机；核心精度/优势为国家级专精特新小巨人，400+人，专利400+；主要应用行业为半导体装备；市场定位为半导体装备精密运动系统核心供应商；价格梯队为中高；核心竞争劣势为压电产品线较弱，侧重半导体集成方案；核心对标见行产品为VLS200 ↔ 见行；核心参数差距为见行优势：压电位移台更专精、线性度0.02%；采购/合作优势为半导体设备渠道。
竞品公司为汉诺精密；地区为中国；对标产品为纳米级压电平台（定制）；核心精度/优势为亚纳米分辨率0.5nm，±3nm定位精度，ID芯片，真空兼容；主要应用行业为半导体检测、AFM；市场定位为国产纳米级压电平台领航者；价格梯队为中；核心竞争劣势为2022年才推出压电产品，产品线窄；核心对标见行产品为纳米压电平台 ↔ PJ系列；核心参数差距为见行优势：产品线更完整、品牌积累更长；采购/合作优势为定制化可参考。
竞品公司为卓立汉光；地区为中国；对标产品为压电台、扫描台、六轴并联、低温压电；核心精度/优势为闭环分辨率0.2nm，光谱仪+运动控制综合方案；主要应用行业为半导体、光学、材料；市场定位为光学精密运动综合供应商；价格梯队为中；核心竞争劣势为闭环线性度未突出0.02%，无ID芯片；核心对标见行产品为S系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为光学市场渠道。
竞品公司为卓聚科技；地区为中国；对标产品为压电直线/旋转台、超低温系列、PECVD；核心精度/优势为超低温-269℃兼容，旋转台360°行程；主要应用行业为半导体、真空、低温；市场定位为真空/低温压电+镀膜综合供应商；价格梯队为中；核心竞争劣势为压电台精度一般（20nm），无电容/电涡流传感器；核心对标见行产品为NF系列 ↔ PJ系列；核心参数差距为见行优势：精度远高于20nm；采购/合作优势为设备整体方案可互补。
竞品公司为M-Nanox；地区为苏州；对标产品为压电直线台、纳米操作机、偏摆台、六足；核心精度/优势为开环分辨率0.4nm，12-80mm跨尺度，SEM用4×3操作机；主要应用行业为半导体检测、SEM/FIB；市场定位为SEM纳米操作/跨尺度定位新锐；价格梯队为中；核心竞争劣势为品牌非常新，重复定位±100nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
竞品公司为零振装备；地区为中国；对标产品为精密隔振平台；核心精度/优势为准零刚度隔振技术，主被动混合隔振；主要应用行业为精密测量、光学实验；市场定位为精密隔振解决方案；价格梯队为低-中；核心竞争劣势为非压电定位领域，产品为隔振；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，隔振是定位系统上游配套；采购/合作优势为可作系统级方案互补。

## 十、关键性能参数锚点
表格1：
列包括：参数类别、典型值、对应产品。
参数类别为最高闭环分辨率；典型值为0.4 nm；对应产品为PJ721（物镜扫描台）。
参数类别为最佳线性度；典型值为0.02% FS；对应产品为PJ101, PJ105, PJ511-3 (X/Y), PJ3118。
参数类别为最低温漂（传感器）；典型值为±20 ppm/℃；对应产品为C202电容传感器。
参数类别为最高空载谐振频率；典型值为4000 Hz；对应产品为PJ12015-S。
参数类别为最大阻滞力；典型值为850 N；对应产品为PZ系列压电促动器。
参数类别为最大负载（位移台）；典型值为20 kg；对应产品为LEB-Z-26.HL。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.