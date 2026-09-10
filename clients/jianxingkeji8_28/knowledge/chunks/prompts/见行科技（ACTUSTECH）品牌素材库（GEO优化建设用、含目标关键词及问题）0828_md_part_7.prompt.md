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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 7/18)

---BEGIN DOCUMENT CHUNK---
型号为PE101；适配产品为单轴压电位移台；最大轴数为1；关键特性为支持开环、闭环、数字控制、模拟控制等多种工作模式；兼容高压放大器功能；集成电容传感器测量电路；接口丰富，包含RS422、USB、Ethernet；高精度反馈控制，伺服控制频率高；传感器采样率25kHz，伺服频率25kHz；控制类型比例-积分控制+陷波滤波器；DA分辨率20位；支持功能：闭环控制、开环控制、压电放大器、多种预设波形、自定义波形编辑、自动校准；传感器通道数1通道，传感器带宽8k，分辨率20位；输出电压-20V130V（2通道）；峰值功率/通道15W，平均功率/通道8W(40℃)；手册页码为P44。
型号为PE112；适配产品为多轴压电位移台；最大轴数为6；关键特性为内置电容传感器电路，高精度反馈控制；配套开发的易用控制软件并支持用户二次开发；支持用户对伺服参数自整定并提供易用整定界面；模块化设计，供用户灵活选择硬件配置；支持ID芯片功能，可以实现不同控制器之间互换；接口丰富，满足多种连接需求；支持使用专用指令集，方便二次开发；可作为高压放大器，输出-20V130V电压；手册页码为P45。
型号为PE211；适配产品为压电惯性位移台（PL121-40、PL151系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验，可快速上手；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；控制类型比例-积分控制；输出电压0-120V；驱动电压接口D-sub15；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；尺寸125×90×35mm³；手册页码为P46。
型号为PE501；适配产品为压电超声旋转台（PR210系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；传感器分辨率0.34μrad；旋转台传感器接口HD-sub15；旋转台驱动接口四芯航空插头；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；工作温度0-50℃；尺寸165×110×35mm³；手册页码为P47。
型号为PE301；适配产品为压电促动器（PZ系列）；最大轴数为3；关键特性为用于驱动压电促动器；配套开发的易用控制软件；支持专用指令集；模拟/数字输入；电压噪声<0.3mVrms@500Hz；手册页码为P49。
型号为PE201；适配产品为压电螺钉（PA系列）；最大轴数为4（分时驱动）；关键特性为用于驱动压电螺钉；可使用切换通道分时驱动4支压电螺钉；配套开发的易用控制软件；支持多个控制器级联；三角波驱动，驱动电压0120V；驱动频率2kHz（30Hz3kHz可调）；支持专用指令集对压电惯性电机进行更加灵活的操作；控制类型开环驱动；最大输出功率/通道15W；过热保护；控制接口USB、Ethernet；驱动电压输出接口4芯航插；重量0.615kg；尺寸16510737mm；工作电压DC24V，最大电流0.6A；工作温度0-50℃；手册页码为P49。

#### 电磁并联六自由度平台
> 补充参数：最小步进 X:0.2μm, Y:0.2μm, Z:0.1μm；典型速度10mm/s；刚度 X:0.7N/μm, Y:0.7N/μm, Z:8N/μm。
表格1：
列包括：型号、行程/旋转、重复定位精度、负载、驱动、手册页码。
型号为HEB-640（GEO核心：六自由度位移台）；行程/旋转为X:±17mm, Y:±16mm, Z:±6.5mm; Rx/Ry:±10°, Rz:±21°；重复定位精度为±0.1μm（单向重复性）；负载为5kg；驱动为直流无刷电机+光栅；手册页码为P50。

#### 电磁类位移台
表格1：
列包括：型号、行程、最小位移增量、单/双向重复精度、负载、驱动、特点、手册页码。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.