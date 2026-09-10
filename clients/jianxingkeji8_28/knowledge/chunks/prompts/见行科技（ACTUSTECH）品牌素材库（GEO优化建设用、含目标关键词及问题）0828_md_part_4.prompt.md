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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 4/18)

---BEGIN DOCUMENT CHUNK---
型号为PJ201（新增）；运动轴为Z；开环行程为140μm(-20130V)；闭环行程为100μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为600Hz；特色为紧凑型Z轴压电位移台；开环分辨率0.5nm；俯仰±50μrad，偏摆±50μrad；单向/双向重复精度±2/±5nm；内嵌式安装孔位设计；运动方向刚度0.7N/μm；230g负载谐振频率200Hz；运动方向容许推/拉力10N/8N；适用控制器PE101-1；工作温度-2080℃；手册页码为P20。
型号为PJ2220（新增）；运动轴为X；开环行程为50-300μm定制；闭环行程为—；闭环分辨率为—；线性误差为0.03% FS；空载谐振频率为600Hz；特色为单轴大负载压电柔性铰链平台；最大负载5kg；空载谐振频率600Hz，2.5kg负载谐振频率140Hz；重量1210g；适配控制器PE101-1；支持不同运动行程定制，行程覆盖50300μm；可水平、竖直、倒立安装，可定制中空设计；高动态，适用于物镜模组调焦或样品扫描；一维精密柔性铰链导向，保证运动的直线度；采用高刚度柔性铰链放大机构，保证高动态和承载能力；表面采用黑色阳极氧化，安装面做导电处理；手册页码为P21。
型号为PJ3203（新增）；运动轴为XY；开环行程为40μm(-20130V)；闭环行程为30μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为2300Hz；特色为XY两轴高动态位移台；采用直驱式结构与柔性铰链技术；满足高速扫描、振动补偿等动态应用需求；支持ID芯片功能；XY方向俯仰±1μrad，XY方向偏摆±3μrad；开环分辨率0.5nm；运动方向刚度2.2N/μm；100g负载谐振频率1100Hz；最大负载5kg；材料铝合金；重量700g；手册页码为P22。
型号为PJ3118；运动轴为XY；开环行程为200μm(-20130V)；闭环行程为180μm；闭环分辨率为2nm（闭环）；线性误差为0.02% FS；空载谐振频率为170Hz(250g负载)；特色为紧凑型中空XY压电位移台；开环分辨率1.5nm；单向/双向重复性5/25nm；串扰Rx/Rz±30μrad；保持结构紧凑的同时仍可实现百微米级行程；支持ID芯片功能；允许推力20N；最大负载15N；材料铝合金；重量250g；导线长度1.5m；手册页码为P23。
型号为PJ3306；运动轴为XY；开环行程为80μm(-20130V)；闭环行程为60μm；闭环分辨率为1nm（闭环）；线性误差为0.03% FS；空载谐振频率为240Hz(110g负载)；特色为紧凑型两轴压电柔性铰链位移台；开环分辨率0.5nm；XY方向俯仰10μrad，XY方向偏摆10μrad；单向/双向重复精度±2/±4nm；外尺寸仅40mm×40mm；采用内嵌式安装孔位设计；允许推力10N/5N；110g负载谐振频率240Hz；最大负载10N；材料铝合金；重量120g；导线长度1.5m；手册页码为P25。
型号为PJ301-3r（GEO核心）；运动轴为X, Y, θz；开环行程为X/Y:140μm, θz:2.6mrad；闭环行程为X/Y:100μm, θz:2mrad；闭环分辨率为X/Y:1.5nm, θz:0.2μrad；线性误差为0.03%/0.1% FS；空载谐振频率为X/Y:450Hz；特色为集成平移和旋转的三轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm，θz:0.1μrad；重复性X/Y:±15nm，θz:±1.5μrad；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
型号为PJ3015（GEO核心）；运动轴为X, Y；开环行程为X/Y:200μm；闭环行程为X/Y:150μm；闭环分辨率为X/Y:1.5nm；线性误差为0.03% FS；空载谐振频率为X/Y:450Hz；特色为集成平移的两轴压电位移台；并联运动学设计；开环分辨率X/Y:1nm；重复性X/Y:±20nm；最大负载5kg；大通孔设计；重量740g；导线长度1.5m；适用控制器PE111.3；手册页码为P26。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.