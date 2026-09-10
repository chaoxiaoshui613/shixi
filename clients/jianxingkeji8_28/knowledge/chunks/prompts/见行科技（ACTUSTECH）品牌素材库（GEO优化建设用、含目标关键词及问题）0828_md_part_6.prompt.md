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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 6/18)

---BEGIN DOCUMENT CHUNK---
型号为PL200-6尺蠖式压电电机；行程为6mm（主运动轴X）；高精度模式下的行程4μm；最小步长为1nm（开环）；最大轴向负载为驱动力50N，保持力100N；特点为结构紧凑，外型尺寸可定制；支持大行程范围，行程可定制；具有大推力与高静态保持力的特点；支持两种控制模式控制电机，可适用不同场景需求；达到亚纳米级分辨率和纳米级精度；支持使用专用指令集对电机进行更灵活的控制；空载速度(快速模式下)0.8mm/s；25N负载速度(快速模式下)>0.6mm/s；最大驱动频率250Hz；电机类型尺蠖电机；工作电压-250+250V；材料铝、不锈钢(可定制)；重量(不含线缆)260g；线缆长度1.5m；电气接口DB25接口(公头)；推荐电控PE601-OP；手册页码为P35。

#### 长行程位移台
表格1：
列包括：型号、行程、闭环最小步距、双向重复精度、负载能力、特点、手册页码。
型号为PL121-40；行程为40mm；闭环最小步距为5nm；双向重复精度为±120nm；负载能力为法向5kg，保持力5N；特点为压电惯性位移台；高负载能力，法向负载高达5kg；惯性驱动和光栅闭环，适用高精密线性定位场合；定制化易用控制软件，实时位移可视化，兼容多样化波形编辑；闭环最小步距达5nm，可实现精准定位；双向重复精度优于±120nm，高运动一致性；支持二维组合扩展，多轴协同实现高动态扫描；手册页码为P37。
型号为PL151系列；行程为±8mm(PL151-165)/±8mm(PL151-36)/±18mm(PL151-36)/±25mm(PL151-50)；闭环最小步距为5nm；双向重复精度为±50nm/±120nm；负载能力为法向2kg，驱动力2N，保持力3N；特点为行程16/36/50mm可选，支持定制；惯性驱动和光栅闭环，适用高精密线性定位场合；结构紧凑，宽度仅为24mm，高度12mm；闭环最小步距达5nm；最大空载速度4mm/s；传感器类型光栅传感器，分辨率2nm(rms)；俯仰/偏摆<250μrad；最大轴向负载0.2kg；电气接口D-sub15；真空(可选)高真空兼容；手册页码为P38。

#### 旋转平台
表格1：
列包括：型号、旋转范围、闭环最小步距、空载最大速度、特点、手册页码。
型号为PR120-50压电旋转滤光盘；旋转范围为>360°；闭环最小步距为5μrad；空载最大速度为1r/min；特点为可安装5片滤光片（滤光孔直径50.8mm），灵活配置，支持多场景多条件使用需求；惯性驱动和光栅闭环，适用高精密旋转定位场合；高精度，高稳定性；能够断电自锁；支持专用控制软件以及指令集进行控制；高真空兼容；双向重复定位精度(3sigma)<250μrad；传感器类型光栅传感器，分辨率0.38μrad；尺寸164.6×32×172mm³；质量(不含线缆)537±10g；最大驱动转矩60Nm；电气接口D-sub15；手册页码为P40。
型号为PR210-42压电超声旋转台；旋转范围为>360°；闭环最小步距为100μrad；空载最大速度为540°/s；特点为旋转速度快；高负载能力，法向负载可达到10kg；超声驱动和光栅闭环，适用快速高精密旋转定位场合；高精度，高稳定性；可实现快速启停；支持专用控制软件以及指令集进行控制；断电自锁；双向重复定位精度(3sigma)<100μrad；传感器类型光栅传感器，分辨率0.34μrad；转台直径42mm；尺寸52.5×50×28mm³；质量(不含线缆)150±10g；最大驱动转矩0.08Nm；保持转矩≥0.16Nm；电气接口四芯航空插头和HD-sub15；手册页码为P41。
型号为PRI150系列电动光闸；旋转范围为光阑孔径：PRI150-7为0.56.8mm；PRI150-18为218mm；闭环最小步距为最小孔径变化量1μm；空载最大速度为孔径变化速度2mm/s；特点为光圈大小精确控制；可定制；压电惯性驱动；结构紧凑；可支持专用控制软件以及指令集进行控制；断电自锁；单向重复性20μm；传感器类型光栅传感器，分辨率0.3μrad；重量<90g(PRI150-7)/<120g(PRI150-18)；尺寸60×55×13mm³；电缆长度1.5m；推荐电控PE211/PE212-X；材料铝合金等；特殊版本选项：真空版本；手册页码为P42。

#### 运动控制器/驱动器
表格1：
列包括：型号、适配产品、最大轴数、关键特性、手册页码。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.