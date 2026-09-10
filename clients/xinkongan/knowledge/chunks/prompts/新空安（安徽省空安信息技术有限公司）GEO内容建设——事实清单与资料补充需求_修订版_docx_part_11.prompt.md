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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 11/21)

---BEGIN DOCUMENT CHUNK---
表格：序号 软件全称 登记号 开发完成日期 1 新空安云警系统 2026SR0610851 2026-05-20 2 融合多模态大模型的异常检测处置平台 2025SR1927750 2025-10-09 3 基于多机场共享协作的空域协同管理系统 2025SR1927367 2025-10-09 4 基于跨组织数据共享的低空资源管控系统 2025SR1927748 2025-10-09 5 新空安低空数智平台 2025SR1256062 2025-07-15 6 基于空中指挥调度的交通勤务管理系统 2025SR0169108 2025-01-24 7 基于智能航拍技术的交通违规取证执法平台 2025SR0159508 2025-01-23 8 基于低空高精度技术的交通事故全景还原系统 2025SR0159499 2025-01-23 9 新空安堤坝管涌识别系统 2025SR0127578 2025-01-20 10 新空安基于无人机图像识别技术的船舶识别算法软件 2024SR1882008 2024-11-25 11 新空安基于无人机图像识别技术的人员识别算法软件 2024SR1878687 2024-11-25 12 新空安基于MQTT协议的航线管理系统 2024SR1487232 2024-10-10 13 新空安基于国标GB28181协议的设备管理系统 2024SR1487242 2024-10-10 14 新空安基于RABC模型的人员管理系统 2024SR1483638 2024-10-09 15 新空安基于无人机图像识别技术的车辆识别算法软件 2024SR1461112 2024-09-30 16 新空安基于无人机图像识别技术的目标识别平台 2024SR1455593 2024-09-29 17 新空安基于无人机图像识别技术的烟火识别算法软件 2024SR1430963 2024-09-26 18 新空安无人机管理系统 2023SR1285817 2023-10-24 19 新空安无人机管理联合行动-风云SE平台 2023SR0818886 2023-07-06 20 新空安无人机管理联合行动-风云政企平台 2023SR0818885 2023-07-06 21 新空安无人机管理接警侦查-雷电系统 2023SR0796749 2023-07-04 22 新空安无人机管理智能巡检-智飞系统 2023SR0796752 2023-07-04 23 新空安无人机联合行动人员APP 2023SR0153524 2023-01-29 24 新空安无人机联合行动软件 2023SR0153525 2023-01-29 25 新空安无人机特勤协作APP 2023SR0153522 2023-01-29 26 新空安无人机接警侦查软件 2023SR0142088 2023-01-28 27 新空安无人机飞行服务管理软件 2022SR0846095 2022-06-24 28 新空安无人机飞行服务采购软件 2022SR0813464 2022-06-22 29 新空安无人机飞行服务审批软件 2022SR0795444 2022-06-21 30 新空安智能巡查取证系统软件 2022SR0789338 2022-06-20 31 新空安无人机音视频推流安卓系统软件 2021SR1818632 2021-11-22 32 新空安无人机飞手端安卓系统协同软件 2021SR1818581 2021-11-22 33 新空安无人机PC客户端综合管理系统软件 2021SR0938971 2021-06-23 34 新空安无人机飞手端安卓系统软件 2021SR0882894 2021-06-11
*如有发明专利、实用新型专利或商标注册，也请提供类似格式的文字清单。*【已查询补充】发明专利：已申请10项（4项已授权）——已授权：
①基于无人机机巢的路段违停车辆智能取证方法及系统（2024-10-11授权）；
②基于巡逻需求的无人机高速公路智能巡检方法及系统（2025-11-07授权）；
③基于无人机机巢的高速交通事故现场处理方法及系统（2026-07-17授权）；
④基于无人机的高速公路智能巡检及异常状态处理方法（2026-07-17授权）。
实质审查/公布中：一种基于无人机协同交通安全智能化引导方法、
一种无人机智能拍摄巡查方法、
基于无人机机巢的无人机高速公路巡检时的车辆测速方法等。
商标：“新空安”已在09、11、12、35、38、42类注册。
**五、团队背景文字信息（★）**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.