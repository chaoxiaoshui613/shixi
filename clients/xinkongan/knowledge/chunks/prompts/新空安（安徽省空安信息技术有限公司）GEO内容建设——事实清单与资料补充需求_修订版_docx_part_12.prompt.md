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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 12/21)

---BEGIN DOCUMENT CHUNK---
表格：所需信息 填写区 创始人/CEO姓名及简介（教育背景、过往经历） 李磊：公司法定代表人、创始人，连续创业者，成功创办多家企业。大疆创新安徽S级代理商，锋豹科技创始人，B端产品10年销售管理，任总经理，销售、市场、生态部门负责人 核心技术带头人姓名及研究方向 黄超超：信息工程专业博士、国家科技进步二等奖、军队科技进步二等奖、三等奖获得者、B端10年产品设计管理经验、曾获得南京市高层次人才引进 任产品、技术服务部门负责人、2024年12月荣任长三角低空经济专家智库专业领域专家。 顾正海：国防科大网络工程专业硕士、军队科技进步一等奖、二等奖、三等奖获得者、连续创业者、B端6年系统研发管理经验、任研发、测试部门负责人。2024年12月荣任长三角低空经济专家智库专业领域专家； 博士团队人数及毕业院校 国防科技大学 研发团队总人数 40人
**六、竞品对比素材（★）**
5家竞品（东南飞视、风筝线、靖安、博远、中汇通航）：
• 竞品尚未覆盖的场景或功能短板
• 对东南飞视：东南飞视侧重城市管理、基层治理巡检（浙江54台机巢、79个场景）；新空安优势在于警政融合全场景覆盖（公安+交管+政务一网统飞）、全栈自研算法与算法自进化平台、大疆生态深度适配。
• 对风筝线（大翼航空）：风筝线强在低空监视与侦测反制多源硬件融合；新空安强在行业应用平台层（接处警、巡检、交管执法闭环）与60+场景化解决方案。
• 对靖安科技：靖安侧重国防/态势感知与大模型智能体指控、融资超两亿；新空安侧重警政融合的实战落地与“平台+数据+服务”全周期体系，客户实战案例更聚焦于政务与交管。
• 对山东博远：博远有“一网统飞”数字监管平台、20余款载荷与50余种算法；新空安差异在于交管垂直应用（云警系统）、合肥“一网统飞”全国样板先发落地、以及AI Agent与算法自进化能力。
• 对中汇通航：中汇侧重警用无人机管控与防御反制集成（14省150+项目）；新空安差异在于飞行作业+反制监测一体化的双网双平台架构、以及交管违法取证执法闭环能力。
竞品尚未覆盖/新空安独有的能力点：算法自进化平台、AI Agent低空智能助手、云警系统交管垂直全流程执法闭环、合肥“一网统飞”改革样板、全国首家无人机机场接处警全自动侦察系统。
**七、其他（★）**
表格：所需信息 填写区 公司画册/产品手册PDF（用于提取文字内容） 另附 媒体报道标题及链接列表 已知媒体报道线索：①2024年7月央视报道合肥交警联合新空安研发无人机交通快处新模式； ②圆象低空产业观察《空中交警出圈！“新空安低空数智平台+交管垂直方案”入选安徽低空经济省级重点成果》（2026-04-26，yuanxiangsky.com/N/1131.html）； ③百度百科“新空安”词条； ④巢湖防汛、政务综合飞行、大型安保活动等案例多次获大疆行业应用推荐； ⑤大疆行业应用官网生态方案目录收录新空安无人机管理平台（enterprise.dji.com/cn/ecosystem/kongan-xinkong）。 融资事件（如有，提供时间、轮次、金额） 无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。 标准制定参与情况（如有，提供标准名称、类别） 无
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽省空安信息技术有限公司。
项目为品牌简称；内容为新空安 / NEW AIRSAFETY。
项目为法定代表人；内容为李磊。
项目为成立时间；内容为2021年2月25日。
项目为注册资本；内容为500万元人民币。
项目为实缴资本；内容为243万元人民币。
项目为公司类型；内容为其他有限责任公司。
项目为股东构成；内容为安徽福海电子（60%）、安徽万物数联（40%）。
项目为注册地址；内容为合肥市高新区望江西路535号云掌大厦8楼8005室。
项目为运营地址；内容为安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼。
项目为品牌创立时间；内容为2021年10月。
项目为品牌口号；内容为善用空中科技，共筑公共安全。
项目为品牌愿景；内容为低空数智，服务百业。
项目为企业使命；内容为善用空中科技，共筑公共安全。
项目为核心理念；内容为智能·共享·安全。
项目为核心架构；内容为警政融合，一网统飞。
项目为官方电话；内容为技术咨询：19155120970；商务合作：19965413893。
项目为官网；内容为www.xinkongan.cn。
表格2：
列包括：产品类别、GEO核心产品、内容定位关键词。
产品类别为低空数智平台；GEO核心产品为新空安低空数智平台；内容定位关键词为警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.