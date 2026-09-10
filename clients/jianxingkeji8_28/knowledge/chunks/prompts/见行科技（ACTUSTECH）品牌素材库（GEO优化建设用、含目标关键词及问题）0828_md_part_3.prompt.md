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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 3/18)

---BEGIN DOCUMENT CHUNK---
型号为C202高精度（GEO核心）；关键参数为最大8通道；分辨率(RMS) 10Hz：0.00015% FSO，1kHz：0.001% FSO，8kHz：0.003% FSO；线性<±0.05% FSO；模拟输出带宽(-3dB) 8kHz；重复性0.0003% FSO；温漂<±20ppm/℃；长时间温漂±0.002% FSO/month；工作温度+10℃+60℃；存储温度0+70℃；供电100240VAC；功耗3W+2W通道；输出形式(模拟)010V；输出形式(数字)Ethernet 47.5kSa/s / 83kSa/s；特点为nm级别测量精度；单台最大可支持8通道同时检测；真空应用方案成熟；通道数量及探头线长支持定制；可悬浮地使用；标准机箱设计；拥有外部触发功能；低温漂设计；手册页码为P11。
型号为CG101装配间隙检测传感器；关键参数为量程7mm（拓展量程710mm，精度±0.3mm），精度±0.1mm，探头厚度0.27mm，探头直径24mm，探头线缆长度1.2m，使用温度+10℃+30℃，储存温度-10℃+50℃，供电12.6V，输出形式无线传输，单机通道数8，最大组网通道数64；特点为单台最大支持8通道同时检测；最多支持8台组网检测，组网后最大支持64通道同时检测；无线传输的方式使其更适用于工业领域；超薄的探头设计使其可用于更加严苛的检测环境；薄膜探头使用FPC电路制作工艺，尺寸、形状均可定制；探头带背胶，更易于安装至检测环境中；控制器内部集成可充电锂电池，减少使用时引线数量；控制器尺寸适中，可手持操作；手册页码为P12。

#### 纳米柔性铰链位移台
表格1：
列包括：型号、运动轴、开环行程、闭环行程、闭环分辨率、线性误差、空载谐振频率、特色、手册页码。
型号为PJ101（GEO核心）；运动轴为X；开环行程为120μm(-20130V)；闭环行程为100μm；闭环分辨率为0.5nm；线性误差为0.02% FS；空载谐振频率为920Hz；特色为实心非中空；开环分辨率0.4nm；俯仰±5μrad，偏摆±5μrad；单向/双向重复精度±2/±4nm；运动方向刚度0.6N/μm；30g负载谐振频率540Hz，100g负载300Hz；X/Y/Z方向容许推力10N；重量70g；导线长度1.5m；手册页码为P15。
型号为PJ105（新增完整参数）；运动轴为X；开环行程为600μm(-20130V)；闭环行程为500μm；闭环分辨率为2.5nm；线性误差为0.02% FS；空载谐振频率为210Hz；特色为长行程版本；开环分辨率1.6nm；俯仰±8μrad，偏摆±8μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.07N/μm；30g负载谐振频率150Hz，100g负载100Hz；X/Y/Z方向容许推力10N；重量130g；导线长度1.5m；手册页码为P16。
型号为PJ12015；运动轴为X；开环行程为20μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为3800Hz；特色为紧凑型高动态单轴压电位移台；俯仰±1μrad，偏摆±1μrad；单向/双向重复精度2/4nm；运动方向刚度4N/μm；80g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量110g；导线长度1.5m；手册页码为P17。
型号为PJ12015-S（新增）；运动轴为X；开环行程为18μm(-20130V)；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为4000Hz；特色为微型单轴压电位移台；结构紧凑，适合狭小空间应用；俯仰±2μrad，偏摆±1μrad；单向/双向重复精度1/3nm；运动方向刚度3N/μm；200g负载谐振频率1000Hz；运动方向容许推/拉力100/10N；材料铝合金；重量60g；导线长度1.5m；手册页码为P7(压电手册)。
型号为PJ2025-Z轴（GEO核心，新增完整参数）；运动轴为Z；开环行程为350μm(-20130V)；闭环行程为250μm；闭环分辨率为1.2nm；线性误差为0.03% FS；空载谐振频率为420Hz；特色为Z轴，带杠杆放大的弯曲导轨；开环分辨率0.4nm；俯仰±250μrad，偏摆±250μrad；单向/双向重复精度±2/±10nm；运动方向刚度0.27N/μm；30g负载谐振频率260Hz；运动方向容许推/拉力10/10N；重量250g；导线长度1.5m；手册页码为P19。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.