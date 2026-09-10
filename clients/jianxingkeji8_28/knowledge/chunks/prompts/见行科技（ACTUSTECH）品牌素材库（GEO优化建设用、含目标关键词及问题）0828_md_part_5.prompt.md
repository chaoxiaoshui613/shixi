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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 5/18)

---BEGIN DOCUMENT CHUNK---
型号为PJ6024；运动轴为Z,Rx,Ry；开环行程为Z:300μm, Rx/Ry:2.6mrad；闭环行程为Z:240μm, Rx/Ry:2mrad；闭环分辨率为Z:2nm, Rx/Ry:0.1μrad；线性误差为0.03% FS；空载谐振频率为110Hz(2.8kg负载)；特色为中空三轴压电偏振台；开环分辨率Z:1.6nm, Rx/Ry:0.05μrad；重复性Z:±15nm, Rx/Ry:±0.5μrad；允许推拉力40N；带载能力强，最大负载3.5kg；支持ID芯片功能；紧凑型设计，适合空间受限的集成系统；手册页码为P27。
型号为PJ511-3；运动轴为XYZ；开环行程为X/Y:140μm, Z:15μm(-20130V)；闭环行程为X/Y:100μm, Z:10μm；闭环分辨率为X/Y:2nm, Z:0.8nm；线性误差为X/Y:0.02% FS, Z:0.15% FS；空载谐振频率为Z轴2200Hz；特色为三轴并联中空结构，便于光路穿透，适合光学应用；内部集成电容传感器，实现纳米级分辨率；Z轴高动态响应，空载谐振频率大于2000Hz；支持ID芯片功能；俯仰±4μrad(X/Y)/±18μrad(Z)，偏摆±4μrad(X/Y)/±18μrad(Z)；开环分辨率X/Y:1nm, Z:0.4nm；单/双向重复性±2/±3nm(X/Y)/±2/±8nm(Z)；允许推/拉力40/20N；200g负载谐振频率260Hz(X/Y)/800Hz(Z)；最大负载1500g；适用控制器PE111-3；手册页码为P28。
型号为PJ71x系列物镜扫描台；运动轴为Z（物镜）；开环行程为—；闭环行程为100400μm（不同型号）；闭环分辨率为—；线性误差为—；空载谐振频率为—；特色为长行程物镜扫描台；标准品包括100400μm不同行程多种型号；采用柔性铰链设计并联导向机构设计；可通过改变固定螺纹尺寸，匹配不同物镜；行程选择范围大，覆盖100400μm不同行程；纳米级分辨率和高速动态响应能力；表面采用黑色阳极氧化，安装面做导电处理；内部结构紧凑，体积小；手册页码为P29。
型号为PJ721高负载物镜扫描台（GEO核心）；运动轴为Z（物镜）；开环行程为<20-130(V) 110μm；闭环行程为80μm；闭环分辨率为0.4nm（闭环）；线性误差为0.03% FS；空载谐振频率为1000Hz；特色为高负载物镜扫描台；开环分辨率0.3nm；单向/双向重复精度±2/±10nm；负载能力可达600g；采用柔性铰链设计，无回差；可通过改变固定螺丝尺寸，匹配不同物镜；谐振频率高，满足快速扫描需求；运动方向刚度3.4N/μm；300g负载谐振频率500Hz；运动方向容许推/拉力100/50N；材料不锈钢；重量600g；导线长度1.5m；手册页码为P31。

#### 线性促动器
表格1：
列包括：型号、行程、最小步长、最大轴向负载、特点、手册页码。
型号为PA101-X压电螺钉；行程为8/13/26mm（PA101-8/PA101-13/PA101-26）；最小步长为20nm（每个惯性驱动周期螺杆前进或后退约20nm）；最大轴向负载为50N；特点为高负载能力，断电自锁零功耗，稳定节能；外形尺寸紧凑，适合集成于微小空间设备；支持不同运动行程定制；支持定制真空兼容版本和闭环版本；螺纹驱动的惯性电机；最大运行速度(空载)3mm/min，最大运行速度(50N负载)1mm/min；频率(可调)2000Hz；断电自锁保持力≥100N；工作温度10-40℃；驱动功率(2kHz)10W；寿命≥10⁹步；电机球头硬度90HRA，表面粗糙度0.025Ra；材质钢、铜、铝；线缆长度2m；真空(可选)兼容10⁻⁵Pa；推荐控制器PE201；手册页码为P33。
型号为PZ20x/21x压电促动器（GEO核心）；行程为20-105μm（开环行程0-120V）；最小步长为0.08-0.21nm；最大轴向负载为阻滞力850N；特点为压电叠堆直驱，小行程高动态，最大出力大于800N，支持真空应用；电容3.6-16μF；谐振频率4-12kHz；刚度8-20N/μm；内部预紧150N；长度尺寸53-107mm；外径尺寸14mm；负载固定方式球头推动/螺纹锁定；电机球头硬度90HRA，表面粗糙度0.025Ra；出线方式底部/侧面出线；电机线缆长度250mm，折弯半径10mm；适配控制器PE301；手册页码为P34。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.