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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 8/18)

---BEGIN DOCUMENT CHUNK---
型号为LEB-Z-26.HL；行程为26mm；最小位移增量为20nm（空载）；单/双向重复精度为±0.15μm/±0.2μm；负载为20kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴Z向电机；电机内部集成驱动、通信模块，无需额外控制器；速度20mm/s；内置速度和位置控制；非接触式光栅传感器直接测量平台位移，减小传动误差；直流无刷电机配合丝杆具有高寿命特点，内置光电开关限位，提高可靠性；支持使用专用指令集，方便二次开发；断电保持力100N；允许X/Y轴侧向力100N/50N；Rx/Ry/Rz方向允许力矩40N.m/80N.m/80N.m；工作电压24V；材料不锈钢和铝；手册页码为P53。
型号为LEB-X-50.P；行程为50mm；最小位移增量为20nm；单/双向重复精度为±0.15μm/±0.3μm；负载为10kg；驱动为直流无刷电机+滚珠丝杠，集成驱动；特点为大负载单轴X向电机；电机内部集成驱动、通信模块，不需要额外控制器；速度40mm/s(空载)；内置位置和速度控制；非接触式光栅传感器直接测量平台位移，减小传动误差；采用交叉滚子导轨，实现高精度运动和大负载能力；X方向驱动力100N；俯仰(绕Y轴)/偏摆(绕Z轴)角度误差±50μrad；Y/Z向上的直线度误差±2μm；Y/Z向允许推力250N/500N；Rx/Ry/Rz方向允许力矩60N.m/30N.m/30N.m；工作电压24V；质量3kg；手册页码为P54。
型号为ES-50；行程为50150mm；最小位移增量为0.02μm（设计分辨率）；单/双向重复精度为0.51μm（单向）；负载为200N推力，50N推力（电机）；驱动为两相步进电机；特点为高精度的一维X向纳米运动平台；采用两相步进电机驱动，输出转矩大、稳定性高；丝杆端部配有滚花手轮，实现在线与离线调节；一体化主体材质铝合金，表面黑色阳极氧化；采用精密滚珠丝杆传动、交叉滚子导轨导向；内置直线光栅尺，实现高定位精度与重复定位精度；配合光电限位开关工作，闭环最大速度40mm/s；最小运动量0.10.2μm；角度串扰(pitch/yaw)±200μrad(每100mm)；最大速度2040mm/s；螺杆导程12mm；支持叠加X向与Y向；手册页码为P55。
型号为L-130（新增）；行程为130mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为8kg（最大负载）；驱动为无铁芯三相直线电机；特点为运行行程可达130mm；采用无铁芯直线电机驱动，无齿槽效应；采用交叉滚柱导轨，支持定制防蠕动交叉滚柱导轨；支持定制不同分辨率的光栅尺，达到低速高精定位相关应用；平台尺寸设计紧凑；运动速度可达200mm/s（空载，取决于编码器分辨率和频率）；编码器反馈信号支持定制；可叠加组合XY二维台；光栅尺分辨率(支持定制)4.8μm；导轨交叉滚柱导轨；集成传感器增量式线性编码器，反馈信号(支持定制)/信号周期A/B正交RS-422/20μm；最小运动增量0.02μm；最大速度200mm/s(空载)；直线度/平面度±2μm/±2μm；俯仰/偏摆±100μrad/±50μrad；平台质量5.9Kg；接口D-sub 26(母头)电机端 D-sub 15(公头)传感器端；外观尺寸290mm160mm51.5mm；平台材料铝，阳极氧化；手册页码为P56。
型号为L-90S（新增）；行程为90mm；最小位移增量为0.02μm；单/双向重复精度为±0.1μm/±0.25μm；负载为2kg（最大负载）；驱动为无铁芯三相直线电机；特点为薄型一维运动平台，总厚度26.5mm；高动态响应与微米级定位精度；采用高刚性交叉滚柱导轨（可定制防蠕动型号）；无铁芯直线电机直驱，运动无齿槽效应；光栅尺分辨率支持定制(4.8μm)；最大速度150mm/s(空载)；直线度/平面度±4μm/±4μm；俯仰/偏摆±100μrad；平台质量1.5Kg(含线)；线缆长度1.5m；外观尺寸215mm97mm26.5mm；平台材料铝，阳极氧化；手册页码为P10(电磁手册)。

#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等

## 四、应用场景与标杆项目
表格1：
列包括：领域、项目/应用、关键成果（源文件原文）、GEO重点产品关联。
领域为天文；项目/应用为国家LAMOST望远镜；关键成果（源文件原文）为替代德国米铱方案，实现11.5小时连续稳定观测，较原方案提升1个数量级，解决大口径拼接镜面主动光学边缘位移监测难题；GEO重点产品关联为E202 / E302（注：E302已停产/删除，实际应用可指向E202差动配置）。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.