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

Document: 新空安画册.pdf (part 2/7)

---BEGIN DOCUMENT CHUNK---
构建感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合，实现复杂场景自主响应。 
支持任务动态调度与路径优化，可根据现场情况自动调整执行策略，提升任务效率与精准度。 
提供场景化决策辅助，将识别结果转化为可落地的处置建议，助力一线快速判断与行动。

## 共享
打造清晰的资源共享体系，让机场、设备等资源在多部门、多层级间按需流转，实现价值最大化。 
适配多样化建设模式，无论是集中统筹还是多方共建，都能实现资源高效复用，避免重复投入。 
推动数据成果跨场景复用，一次采集的数据可支撑多类业务需求。

## 安全
构建覆盖系统、数据、飞行的全维度安全防护体系，从架构到业务流程，均满足政务场景合规要求。 
实现权限与数据精细化管控，不同主体的使用边界清晰，数据流转全程可追溯、可审计。 
兼顾飞行合规与数据安全，既保障空域内规范执行，也为敏感信息提供可靠防护支撑。

## 易用
以一线业务场景为核心设计操作流程，贴合用户习惯，降低学习使用成本，可快速上手。 
支持功能灵活组合与配置，用户可根据自身业务需求搭建专属工作流，避免冗余功能干扰。 
简化任务执行全流程操作，从触发到成果输出实现轻量化处理，让系统真正服务于业务效率提升。

## 一网多用
基于新空安低空数智平台，提供符合各政府部门低空飞行业务场景的服务和应用，整合各部门的优势资源，实现多种政务服务的整合与共享，提供跨部门、跨层级的综合性服务，打破信息孤岛，实现跨部门的信息互联互通。
公安部门
交通部门
环保部门
公安算法应用
水利部门
一网统飞服务器
公安业务系统
交管算法应用
低空数智算法工厂
环保算法应用
水利算法应用
交通业务系统
智能化多元应用场景
环保业务系统
水利业务系统

## 一飞多用
当多场景需求集中在一个区域时，在单次飞行任务航线中划分不同场景任务航段，根据需求，在不同航段设置相应航点动作，配置不同AI算法，提升设备使用效能。
一次飞行，多项需求数据全采，各取所需
车流量监测
高速异常巡查
应急车道占用
市容整治
秸秆焚烧
森林防火
车辆违法监测
道路隐患排查
消防通道占用
人员聚集检测
工地监管
河堤养护
防盗巡查
防溺水巡查
河道污染巡查

## 一机多用
7:00 - 9:00
车流量检测 事故检测与处置
9:00 - 12:00
12:00 - 17:00
漂浮物检测 安全帽佩戴检测
17:00 - 22:00
违停算法违建算法
22:00 - 3:00
使用场景
人流量算法事故检测
烟火算法、工程车辆算法、高速安全算法
同一机场
河道环保巡检、违建巡检、工地施工巡检
车辆违停巡逻、消防通道巡检、数字城市建模
夜晚高速巡检、夜晚渣土车巡检、夜晚防火巡逻
交警部门
环保、城管、水利部门
交警、资源、消防部门
交警、特警部门
城管、林业、消防部门

## 一机多用
公安部门
交管部门
计划任务下发
环保部门
任务列表/设备状态
水利部门
临时调用设备
任务重新安排/跳过/告警
各部门设备多样化接入，任务计划与设备状态公开，各部门统筹分配设备，避免资源浪费和资源不足。
设备接入部门拥有设备的运维控制权，其他部门在设备空闲时间可按需申请使用。
应急飞行任务可临时调用空闲设备，系统自动计算并重新安排/直接跳过冲突任务，同时通知到任务单位。

## AI 智能算法仓库
新空安自研30+AI识别算法，覆盖交通、安防、环保等多领域，支持机载端实时识别和云端深度分析，并在不断持续扩展中……

## 公共安全类
人员检测
红外人员检测
船舶检测
红外车辆检测
车辆检测
烟火检测
钓鱼人员检测
水面人员检测
人流量计数
人员聚集检测
交通管理类
……
工地安全监测
佩戴头盔检测
非机动车检测
车速检测
高速应急车道占用检测
抛洒物检测
路面缺陷检测
红外事故检测
红外车速检测
车流量计数
道路事故检测
综合治理类
流动摊位检测
垃圾检测
工程车辆检测
牲畜检测
红外码流算法
大模型算法
可见光码流算法
水体异常检测
请简单描述想要搜索目标的特征，多个目标用“；”隔开
……
目标搜索
推荐
漂浮物检测
……

## 多模态大模型算法接入
平台深度接入大模型算法，在直播监控与远程控制界面支持自定义算法识别目标，无需提前固化配置；
可依托实时直播画面，根据现场实战需求灵活调整识别规则，实现边看边调、边调边识别，快速适配临时警情、突发巡检等个性化研判场景，让算法识别精准匹配一线实战需求。
依托大模型对算法自动识别的异常结果进行二次复核与智能研判，精准过滤误报、核验真实隐患，大幅提升异常识别准确率，避免无效告警。

## 算法自进化平台
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.