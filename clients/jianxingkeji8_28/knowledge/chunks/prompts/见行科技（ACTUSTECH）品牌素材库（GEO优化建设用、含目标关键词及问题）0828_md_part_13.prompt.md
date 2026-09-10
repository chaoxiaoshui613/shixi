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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 13/18)

---BEGIN DOCUMENT CHUNK---
竞品公司为Aerotech；地区为美国；对标产品为压电台、无铁芯电机、激光振镜；核心精度/优势为闭环线性度0.007%，0.05nm分辨率；主要应用行业为半导体、激光加工；市场定位为精密运动全方案；价格梯队为高；核心竞争劣势为压电产品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
竞品公司为Newport；地区为美国(MKS)；对标产品为压电台、XPS控制器、光学平台；核心精度/优势为光学平台全球领先，0.2nm分辨率；主要应用行业为光学、激光、科研；市场定位为光学综合供应商；价格梯队为高；核心竞争劣势为压电产品不够专精，交期长；核心对标见行产品为NP系列 ↔ PJ系列；核心参数差距为见行优势：闭环线性度更优、ID芯片；采购/合作优势为光学市场渠道。
竞品公司为piezosystem jena；地区为德国；对标产品为单/三轴台、物镜定位器、促动器；核心精度/优势为0.2nm开环分辨率，行程至1500μm，大负载20kg；主要应用行业为半导体、光刻；市场定位为中高端OEM定制；价格梯队为中高；核心竞争劣势为产品线不如PI全，无长行程惯性产品；核心对标见行产品为PX系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%更优、ID芯片；采购/合作优势为30年品牌积淀。
竞品公司为nPoint；地区为美国；对标产品为单/双/三轴纳米台、控制器；核心精度/优势为线性度0.01%，位置噪声0.2nm，谐振1.4kHz；主要应用行业为AFM、纳米光刻；市场定位为高端纳米定位专家；价格梯队为高端；核心竞争劣势为产品线窄，无促动器/惯性产品；核心对标见行产品为NPX60 ↔ PJ101；核心参数差距为见行优势：ID芯片、价格30-50%；采购/合作优势为AFM市场参考。
竞品公司为Queensgate；地区为英国(Prior)；对标产品为Z轴台、XY台、晶圆台、控制器；核心精度/优势为首创电容闭环，24位数字控制，SP超薄13.7mm；主要应用行业为显微镜、AFM；市场定位为显微镜纳米定位领导者；价格梯队为中高端；核心竞争劣势为线性度0.2%一般，偏重显微镜；核心对标见行产品为SP系列 ↔ PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
竞品公司为哈尔滨芯明天；地区为中国；对标产品为单/多轴压电台、促动器、控制器；核心精度/优势为国产先行者，闭环线性度0.05%FS，可定制低温/真空；主要应用行业为半导体、显微镜；市场定位为国产压电纳米定位龙头；价格梯队为中；核心竞争劣势为线性度0.05%不如见行，无电容/电涡流传感器；核心对标见行产品为XP-630 ↔ PJ101；核心参数差距为见行优势：线性度0.02%更优、电容传感器、ID芯片；采购/合作优势为国产先行者品牌。
竞品公司为无锡厚德；地区为中国；对标产品为振动/位移变送器、TSI仪表；核心精度/优势为工业级可靠性，4-20mA输出；主要应用行业为电力、石化、汽轮机；市场定位为旋转机械监测；价格梯队为低；核心竞争劣势为非压电纳米定位领域，精度为工业级；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，非直接竞品；采购/合作优势为可互补合作。
竞品公司为天津善测；地区为中国；对标产品为电容/电涡流传感器、叶尖间隙系统；核心精度/优势为亚纳米级，高温电容，与天大实验室合作；主要应用行业为航空航天、电力；市场定位为高端装备在线监测；价格梯队为中；核心竞争劣势为不做压电位移台，未形成闭环控制；核心对标见行产品为nanoCDMS ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为航空航天客户资源。
竞品公司为多场低温科技；地区为中国；对标产品为低温压电旋转/扫描/线性台；核心精度/优势为30mK超低温，UHV兼容，35T强磁场；主要应用行业为量子计算、低温物理；市场定位为极端环境纳米运动控制唯一国产方案；价格梯队为中高；核心竞争劣势为常温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
竞品公司为阿米精控；地区为中国；对标产品为电容传感器、主轴误差分析仪；核心精度/优势为分辨率0.02nm，线性度0.015%，带宽2kHz；主要应用行业为压电微位移、电子显微镜；市场定位为皮米级电容传感器国产新锐；价格梯队为中高；核心竞争劣势为仅传感器无位移台，产品线极窄；核心对标见行产品为PC06 ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为可作传感器供应商。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.