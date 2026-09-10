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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 2/21)

---BEGIN DOCUMENT CHUNK---
表格：产品名称 定位 核心功能 新空安低空数智平台 警政融合一网统飞底座 作为第三代低空数智系统，构建“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式；集成设备管理、任务调度、数据采集、算法调用、智能分析全流程闭环；覆盖公安、交通、消防、应急、林业、水利、环保、城管等60+场景化解决方案 新空安云警系统 交警交管垂直应用 聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测四大场景；20+交管专属算法，全栈自研，符合GA/T49-2019事故绘图标准 算法自进化平台 AI算法自进化能力 打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景
**2.4 新空安云警系统（交管垂直领域）**
聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，构建覆盖交通违法稽查、交通事故处置、交通隐患发现、交通拥堵管控的全流程智能交管体系，破解警力不足、巡检低效、执法闭环缺失等痛点，助力交通治理从经验驱动转向数据驱动。
**6大核心优势**：
1. 全场景智能感知：全栈自研算法，主动AI识别+人工远程取证双模式
2. 全流程自动执法：违停自动取证闭环、事故快处快撤
3. 空地一体可视化指挥：全局态势一屏掌控，多机同屏轮巡
4. 网格化自动巡控：机巢协同无缝覆盖，全天候执勤
5. 数据驱动治理：隐患热力图指导专项整治，全流程可追溯
6. 大疆生态级深度适配：私有化部署，标准化开放API接口
响应能力：秒级响应，分钟级到场——平台自动唤醒无人机，30秒内起飞，3分钟内抵达指定点位；警情秒级下发，人机协同处置，数据大屏实时可视化管控全局。
**三、核心应用模块**
表格：模块名称 核心功能 技术亮点 智能接警侦察 警情一键接收、自动派发与闭环处置；低空目标智能识别与轨迹追踪 适配公安110接警体系，警情与低空任务自动联动 低空智能巡检作业 固定/自定义航线全自主巡检；异常自动识别与告警 7×24小时不间断巡检，多机型统一调度 多部门协同指挥 跨警种跨部门资源统一调度；实时态势共享与多端协同 打破部门数据壁垒，多端同步指挥 二三维空间数字建模 低空航测数据自动处理生成高精度二三维模型 倾斜摄影/LiDAR多源融合，厘米级精度 智能低空算法 目标识别、行为分析、异常告警等AI算法库 适配低空复杂场景，支持边缘端/云端部署 多网段安全适配 跨网段跨网络部署；适配公安双网双平台架构 独创跨网数据安全交换技术，符合公安等保三级要求 低空侦测反制设备融合 空域侦测、反制设备联动，黑飞目标自动识别与反制 多厂商多类型设备统一接入、统一管控 低空智能Agent助手 基于大模型的智能对话助手，支持业务咨询、任务规划 深度适配低空警务、交管业务场景 多端设备统一接入管理 多品牌多机型无人机、地面终端统一接入 兼容大疆主流机型，设备全生命周期管理 原生共享底座 统一用户权限、组织架构、数据字典、流程引擎底座 云原生架构，多租户，支持区县到省市规模部署 低空侦测反制融合 空域侦测、反制设备联动，黑飞目标自动识别与反制；构建探测-识别-评估-处置-存证全链路可视化防控体系 多厂商多类型设备统一接入、统一管控；支持白名单自动放行、黑名单分级响应、定向打击/宽频打击/GNSS诱骗等多种处置模式
**四、行业应用场景**
表格：行业领域 核心场景 技术支撑 一网统飞（政务低空治理） 政府主导的统一化、智能化无人机管理体系；跨部门政务飞行统一建设、统一调度，“化零为整、一网管控”；一网多用、一机多用、一飞多用、多元共享；城市精细化治理低空数字底座 统一服务/统一智能分析/统一飞行控制/统一时空信息/统一数据管理五大系统；适配政务外网、视频专网、系统内网多网络环境，分级权限与数据隔离；60+低空智能场景方案、100+小类AI算法与30+定制化场景算法 公安警务 治安巡逻、接警侦查、联合抓捕、大型活动安保 高空视角、红外热成像、AI人员识别 交通管理 违法巡查、事故勘查、拥堵监测、高速公路巡检 AI违停识别、动态目标追踪、车速检测 消防救援 火情侦察、应急指挥 热成像、自动航线、实时图传 应急管理 突发事件处置、灾害评估 快速响应、三维建模 水利水务 河道巡查、水利监测、堤坝监测 定期巡检、数据上报 生态环保 排污监测、空气质量检测 多光谱感知、数据自动上报 城市管理 违建巡查、市容监控 自动识别、取证存档 林业巡护 森林防火、资源巡查 烟雾识别、火点检测
**五、已收录标杆项目与落地案例**
**5.1 完整案例（已有详细描述）**
**案例一：杭州萧山区城市综合联动管理新模式**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.