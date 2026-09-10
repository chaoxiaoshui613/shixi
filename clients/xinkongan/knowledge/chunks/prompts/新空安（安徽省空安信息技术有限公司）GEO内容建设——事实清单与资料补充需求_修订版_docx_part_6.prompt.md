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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 6/21)

---BEGIN DOCUMENT CHUNK---
表格：时间 事件 2021年 2021年2月 安徽省空安信息技术有限公司正式成立 2021年3月 新空安平台「风云」、「雷电」、「磐石」三大系统发布 2021年9月 加入大疆生态企业，成为首批测试平台 2022年 2022年3月 《智能巡查取证系统》全国上线 2022年4月 获民航局颁发《通用航空企业经营许可证》 2022年5月 全国首家无人机机场接处警全自动侦察系统上线 2022年9月 新空安风云系统全新升级——多部门多设备跨区域“联合行动系统” 2022年11月 推出大疆机场智能巡检·智飞系统 2023年 2023年1月 推出大疆机场智能巡检·智飞系统 2023年4月 全网首发大疆机场远程控制功能 2023年4月 获得华为鲲鹏920互相兼容认证 2023年5月 获得网络安全等级保护三级认证 2023年6月 伊春森工带岭林业局启用9台大疆机场及新空安智能巡检平台 2023年6月 斑马音乐节保障 2023年9月 新空安无人机管理系统全新改版，三大模块融合无人机应用场景 2023年9月 融合系统上线 2023年10月 公司乔迁至高新区天智路27号独栋小楼 2023年10月 新空安成为国家级高新技术企业 2023年10月 大疆机场2发布，新空安系统已适配 2023年11月 参加“警校无人机教科研建设与发展论坛”，展示多场景解决方案 2023年12月 深圳市无人机协会会长杨金才到访新空安 2023年12月 获得民用无人驾驶航空器运营合格证 2024年 2024年1月 合肥市发改委一行领导调研新空安，将新空安作为重点服务对象 2024年1月 全网首发大疆运载机FC30吊载大疆机场2执飞教程 2024年2月 新增人流量算法 2024年3月 太和县联合新空安开辟智慧城市管理新模式 2024年3月 阜阳启用首台无人机机场，以智慧化建设赋能城市管理 2024年3月 阜阳特警和新空安联合空中保障2024阜阳斑马音乐节 2024年3月 汉中油菜花节保障 2024年4月 新增低空车流量算法 2024年5月 入选合肥市低空经济产业重点企业 2024年5月 参展2024第八届世界无人机大会暨国际低空经济与无人系统博览会 2024年5月 新增低空牛羊识别算法 2024年6月 长春市各部局调研团考察新空安 2024年6月 新增低空算法：车速检测 2024年6月 新空安在政务综合飞行中的案例获得大疆行业应用推荐 2024年7月 央视报道合肥交警和新空安研发的无人机交通快处新模式 2024年7月 吴江经济技术开发区调研新空安低空应用场景 2024年7月 新增交通事故检测算法 2024年7月 合肥市应急协会“道路桥梁灾害预警研讨”在新空安成功举行 2024年8月 新增低空人群聚集算法 2024年8月 新增低空船舶识别算法 2024年8月 新空安的巢湖防汛案例获得大疆行业应用推荐 2024年8月 新空安为小岗村乡镇综合安全治理带来低空数字化应用场景 2024年9月 惠州市发展和改革局调研新空安 2024年9月 新空安无人机管理平台融合反制设备，一套系统融合“矛”与“盾” 2024年9月 铜川市耀州区林业局使用新空安无人机管理系统实现林场全覆盖常态化巡查 2024年9月 新增低空安全帽巡查算法 2024年9月 新空安无人机管理平台在大型安保活动的案例获得大疆行业应用推荐 2024年9月 新增航点喊话功能 2024年9月 郴州高速警察使用新空安接警侦查系统处理事故 2024年10月 新增低空水体物检测算法 2024年10月 新增低空违建对比检测算法 2024年10月 新增地面垃圾检测算法 2024年10月 湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式 2024年11月 河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造天罗系统 2024年11月 新空安创新成果亮相安徽创新馆，荣获2024参展证书 2024年12月 平度市城市开发集团有限公司调研新空安 2024年12月 联合创始人 黄超超、顾正海 荣任长三角低空经济专家智库专业领域专家 2025年 2025年1月 适配大疆首台具有机载算力无人机M4系列，发布自研算法 2025年1月 增加挖掘机算法 2025年1月 推出航道航标自动化巡检 2025年2月 新空安适配大疆机场3 2025年3月 推出交通执法、事故绘制应用场景功能 2025年3月 参加大疆新品推介会，并发布行业应用解决方案主题演讲 2025年3月 新增河道漂浮物检测算法、流动摊贩检测算法、垃圾检测算法、落水人员检测算法 2025年4月 合肥交警联合新空安打造“空中之翼” 2025年4月 新增低空算法：高速应急车道、抛洒物、锥桶等检测 2025年5月 全国首家创新高速公路巡处分离的机群协同应用方案 2025年5月 新增机载算法：水体异常、烟火 2025年5月 新空安受邀参展2025警博会，并在大疆展台上发表主题演讲 2025年5月 参展2025世界无人机大会，在警用创新、县域低空应用的专项论坛上获得嘉宾肯定 2025年6月 推出第三代低空数智平台 2025年7月 北京航空航天大学济南干部班一行考察公司 2025年8月 湖南交管总队一行探访新空安 2025年8月 合肥上线“一网统飞”平台，打造全国低空政务飞行改革样板 2025年9月 进行中国电信低空经济生态合作伙伴战略签约 2025年10月 新空安亮相道路交通安全论坛 2025年11月 推出交通警务无人机应用“新空安云警系统” 2025年11月 国家发改委中宏创新研究部考察 2025年12月 继4月“空中之翼”探索后，与合肥交警在全国率先打造“无人机+高速管理”示范场景 2026年 2026年2月 两项发明专利：基于无人机的高速公路智能巡检及异常状态处理方法、一种基于无人机协同交通安全智能化引导方法 2026年4月 产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选） 2026年4月 携“云警系统+大疆机场”空地一体化交管执法方案亮相南京第十六届交博会 2026年5月 “新空安云警系统”软件著作权
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.