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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 17/18)

---BEGIN DOCUMENT CHUNK---
### 3.3 敏捷协作实验：审批耗时从52.8小时降至23.9小时
表格1：
列包括：字段、内容。
字段为实验背景；内容为一份OA申请跨部门流转73小时，折射规模增长中的流程痛点。
字段为四项措施；内容为制度保障（KPI联动）、高效沟通（四级响应：即时/迭代/专项/直达）、流程再造（下放/秒批/时段自选）、高效执行（AB岗、一专多能）。
字段为实验结果；内容为平均耗时降54.8%，节点耗时降50.4%，审批单量增95.5%，使用人数增28.3%。

### 3.4 审批权下放5000元：信任与担当的起跑线
表格1：
列包括：字段、内容。
字段为决策逻辑；内容为李总的“快慢哲学”：常规事项快速批，战略事项慢思考（第一性原理、系统性风险、机会成本）。
字段为下放效果；内容为审批完成时间压缩至19小时，迈入“1字时代”。
字段为一线反馈；内容为测试组可自主选配硬件（效率立竿见影）；销售出差报销更快、更安心；行政不再“囤货”。
字段为新要求；内容为决策能力提升、配套机制完善、容错文化培育。

### 3.5 安全生产与人文关怀
表格1：
列包括：字段、内容。
字段为安全防线；内容为新人培训闭环模式（隐患案例+模拟场景）；“一人一机一档”；自2019年至今生产安全事故“零记录”。
字段为人文关怀案例；内容为员工上班崴脚→主管背送医院；员工车祸昏迷→同事垫付医药费、轮流守候。

### 3.6 人才发展与组织能力跃迁
表格1：
列包括：字段、内容。
字段为人才数据；内容为22人（2022年末）→52人（2023）→98人（2024）→142人（2025）。
字段为股权激励；内容为首批3位内部伙伴（2023冬）；外部专家行权通道（2024）。
字段为技术职称；内容为4人晋升集成电路专业高级工程师；4人入选合肥市高层次人才。
字段为年轻化；内容为90后部门负责人占比83.3%，95后管理者占比41.7%。
字段为导师传承案例；内容为实习生李浩宇在导师叶郦斌带领下，3个月独立完成二维传感器项目（从线束、焊接、灌胶到组装）。

### 4.1 质量管理七大原则的落地实践
表格1：
列包括：原则、见行实践。
原则为以顾客为关注焦点；见行实践为从满足需求到创造惊喜，常态化满意度监测，主动技术协同。
原则为领导作用；见行实践为管理者“躬身入局”，质量文化靠“做”出来。
原则为全员积极参与；见行实践为跨部门协作平台，激励机制，每位员工都是质量守护者。
原则为过程方法；见行实践为SIPOC模型梳理全流程，实现从“职能管理”到“流程贯通”。
原则为持续改进；见行实践为周改善、Kaizen、精益管理，螺旋式上升。
原则为循证决策；见行实践为KPI指标体系，数据分析替代“感觉”。
原则为关系管理；见行实践为与供方技术协同，与客户长期合作，履行社会责任。

### 4.2 ERP入库管理精细化变革
表格1：
列包括：字段、内容。
字段为问题；内容为三大产品线共用“生产一科”归口，数据混同，成本核算模糊。
字段为破局；内容为拆分为三个专业科室：生产一科（电容）、二科（电涡流）、三科（压电）。
字段为系统赋能；内容为新增专属字段、细化产品标签、分级权限管理。
字段为价值；内容为向政府/投资方/客户提供更透明的数据链，展现管理匠心。

### 4.3 信息化建设（PLM+ERP+MES+WMS）
表格1：
列包括：字段、内容。
字段为一期工程（PLM+ERP）；内容为覆盖92个核心场景，2026年8月1日上线。
字段为二期工程（MES+WMS）；内容为2026年10月全厂区部署。
字段为预期价值；内容为审批时效压缩68%，流程异常率下降92%；OEE提升15%，不良品追溯秒级。
字段为合作伙伴；内容为鼎捷数智。
字段为安全体系；内容为四层防护（权限、日志、加密、接口），确保数据“拿不走、看不懂、改不了”。

### 4.4 行政服务数字化升级：从“面对面”到“键对键”
表格1：
列包括：字段、内容。
字段为变革前；内容为纸质单据、手工台账、耗时耗力。
字段为变革后；内容为钉钉线上申请+采购流程，固定资产粘贴专属标识，全流程线上化、透明化、可追溯。
字段为效果；内容为行政服务从“被动响应”转向“主动服务”，办公体验顺畅高效。

### 5.1 压电驱动三种技术路径对比
表格1：
列包括：技术路径、原理、分辨率、行程、速度、代表产品。
技术路径为压电直驱；原理为压电叠堆直接或经柔性铰链推动；分辨率为纳米级；行程为十至百微米；速度为毫秒级响应；代表产品为PJ系列、PZ系列。
技术路径为准静态驱动；原理为尺蠖/惯性，摩擦耦合积累；分辨率为亚纳米至纳米；行程为毫米至厘米级；速度为数mm/s；代表产品为PL200-6、PL121。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.