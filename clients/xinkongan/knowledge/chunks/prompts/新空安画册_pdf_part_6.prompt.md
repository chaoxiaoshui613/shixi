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

Document: 新空安画册.pdf (part 6/7)

---BEGIN DOCUMENT CHUNK---
实时展示无人机 SN、飞行高度、位置等关键信息，支持定向打击、宽频打击（指定频段范围）与GNSS 诱骗等多种处置模式，按需启动反制措施。
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。

## 黑、白名单智能管理
支持将合规无人机、单位/个人登记信息纳入白名单，系统自动放行，保障正常作业不受影响。将违规高风险目标纳入黑名单，触发自动告警，目标出现即启动分级响应，实现精准防控。

## 联合行动协同处置
联合行动可直接关联反制设备，在行动指挥页面中展示设备状态、覆盖范围与目标信息，并支持现场一键发起反制，实现空地协同作战。

## 警务合规 - 双网双平台
为满足公安体系严格的网络安全与数据合规要求，平台创新构建 “公安网 + 移动警务网” 双网双平台架构 ，通过安全网闸实现物理隔离、数据同步与指令转发，在保障安全合规的前提下，实现 “一套体系、两网运行、业务协同”，彻底解决传统方案 “两套系统、数据割裂、无法联动”的痛点。

## 移动作业平台
对接无人机与智能机场，实现设备管理、实时图传、航线下发、AI 识别、直播推流、电子围栏等前端作业能力。

## 算法中台与数据平台
支撑前端 AI 识别、数据采集与回传，为公安网侧提供现场数据支撑。

## 指挥调度中心
负责全平台任务规划、空域管理、航迹监控、告警处置与远程控制，实现对无人机的统一指挥调度。

## 综合管控与数据中台
整合航迹、空域、任务、告警等全维度数据，支撑公安业务闭环管理；同时提供第三方系统接入能力，无缝对接接处警、GIS 平台等业务系统。

## 应急管理·空地一体救援
面向自然灾害、事故灾难等突发事件的应急救援场景，新空安提供"侦察—通信—投送—评估"全流程的应急无人机解决方案。灾害发生后，无人机可快速飞抵灾区上空，实时回传灾情影像，辅助指挥部门制定救援方案。在通信中断的情况下，无人机可搭载通信中继设备，快速恢复灾区通信网络。此外，无人机还可执行物资投送、搜救定位等任务，极大提升应急救援效率和成功率。
在消防灭火场景中，红外热成像无人机可穿透烟雾，精准定位火源位置和蔓延方向，实时监测火势发展态势，为消防指挥员制定灭火方案提供关键数据支撑。在化工泄漏等危险品事故中，无人机可替代人员进入危险区域进行侦察，确保人员安全的同时获取第一手现场信息。

## 城市管理·精细化治理助手
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。

## 高速公路·千里通途守护者
通过每隔约10公里布设机场，覆盖区域路段，由指挥端统一管理，实现无人化、自动化、智能化巡检，提升隐患识别率覆盖高速道路设施 / 路面隐患巡检、事故处置、交通流量巡检、交通违法巡查等场景，实现隐患发现、取证、处置等功能。

## 农业农村·乡村振兴空中力量
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。

## 生态环保·绿水青山守护者
新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力。
在大气监测方面，无人机搭载气体传感器，可对PM2.5、SO2、NOx等污染物进行空间分布监测，精准定位污染源。在水体监测方面，通过多光谱成像技术，可识别水体富营养化、蓝藻水华、排污口异常等问题。在森林防火方面，红外热成像无人机可实现大范围、高频次的火情监测，实现"打早、打小、打了"。

## 山林草原·生态火情巡护尖兵
解决森林火灾频发、非法砍伐盗猎、林地变化监测难等问题，应用于森林火灾智能巡检、自然灾害应急救援、林地变化监测、违法行为监查、林区管理宣传警示，提升林草管理效率与安全性。

## 水利水务·江河安澜空中眼
新空安为水利部门提供覆盖河道巡检、排污口识别、非法采砂监测、防汛巡查等场景的无人机解决方案。通过定期自动飞行和高清影像采集，系统可建立河道三维数字档案，实现从"平面管理"到"立体管控"的升级。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.