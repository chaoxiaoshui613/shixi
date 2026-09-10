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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 2/18)

---BEGIN DOCUMENT CHUNK---
- 超高分辨率、超低温漂、低噪声电路 - 内置温度补偿模块 - 支持ID芯片即插即用功能 - 支持真空/高真空兼容、极端环境定制

### 3.3 控制精度
- 可达±0.2 nm

#### 电涡流传感器
> 电涡流探头型号定义：固定为E + 探头类型（U=unshielded非屏蔽 / S=shielded屏蔽）+ 量程(mm) + 金属杆类型（05=0.5mm / B=光杆）。探头的量程、形状、材料、导线长度可以定制。所有探头系列均可应用于电涡流测量系统。在使用过程中保持探头表面和被测目标之间不存在金属异物。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为E101一体式；关键参数为量程4mm，起始距离0.4mm，分辨率<2μm RMS，线性<±0.5%，带宽5kHz，温漂<1μm/℃(@FSO)，补偿温度+10℃+50℃，使用温度-20℃+100℃，存储温度-30℃+100℃，供电12V18V，功耗<0.4W，输出电压0.5V9.5V，导线尺寸Φ3.9mm，标准长度3m（可选1m/5m）；特点为电路集成在探头内部，无需额外控制器；内置温度补偿模块，温度剧烈变化时仍能稳定输出；手册页码为P4。
型号为E202通用型（GEO核心）；关键参数为量程/起始距离详见探头定义，分辨率(20Hz)0.002% FSO / (10kHz)0.005% FSO，线性<±0.1% FSO，模拟输出带宽(-3dB)10kHz，数字输出速率10kSa/s，温漂<0.02% FSO/℃，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电12V24V，功耗<0.8W，输出形式(模拟)0.5V9.5V，输出形式(数字)RS422，通道数量1；特点为电路集成在探头内部，无需额外控制器；单通道通用型设计，低噪声、高稳定解调电路；适用于铁磁性和非铁磁性导体的检测；手册页码为P5。
型号为E281多通道（GEO核心）；关键参数为分辨率(20Hz)0.002%FSO / (10kHz)0.005%FSO，线性<±0.1%FSO，模拟输出带宽(-3dB)5kHz，数字输出速率5kSa/s，温漂<0.02%FSO/℃(@FSO)，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电9V24V，功耗<3.2W，输出形式(模拟差分)-4V+4V，输出形式(数字)RS485，通道数量：1（单模块）/ 最大支持8通道组网；特点为集成式设计满足多台测量的同时极大节省空间；单台最大可支持8通道同时检测；通道数量及探头线长支持定制；测量探头具有低膨胀系数、高稳定性的特点；适用于铁磁性和非铁磁性导体的检测；手册页码为P7。

#### 电容传感器
> 型号说明：CT3001并非独立产品型号，而是见行科技产品手册中标注的3台C202级联方案编号。
> 电容探头使用注意事项：探头的量程、形状、材料、导线长度可提供定制。所有探头系列均可适配所有电容测量系统。探头表面有三层结构，由内到外分别为测量电极、屏蔽电极、屏蔽地。在使用过程中要保持电极面和被测目标面的整洁，电极间存在任何杂物都会影响测量。被测目标面的尺寸不得小于屏蔽电极尺寸，除非进行特殊标定，否则严重影响测量精度。探头的导线长度不可自行更改，解调模块的参数和导线长度是匹配的，拉长或缩短导线长度可能损坏解调模块。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为C101紧凑型（GEO核心）；关键参数为单通道，静态分辨率0.01% FSO，1kHz分辨率0.015% FSO，数字线性<±0.05% FSO，模拟线性<±0.8% FSO，灵敏度偏差<±0.1% FSO，模拟带宽(-3dB)1kHz，温漂<200ppm/℃，长时间温漂<0.05% FSO/month，工作温度+10℃+60℃，存储温度-10℃+75℃，供电24VDC，输出形式(模拟)010V，输出形式(数字)RS422 7.5kSa/s；特点为小型单通道电容位移传感器；低成本测量方案；线性度高，数字输出线性度小于±0.05%；控制器预留固定孔位，可安装至其他设备中；支持数字与模拟输出；提供动态链接库和通信协议，支持用户二次开发；适配所有种类的电容探头；手册页码为P10。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.