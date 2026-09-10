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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 16/18)

---BEGIN DOCUMENT CHUNK---
字段为解决方案；内容为• 新型复合材料线圈支撑结构（阻燃）<br>• 螺旋状布线释放热应力<br>• 金属垫圈+刀口密封结构<br>• 二维温漂建模与补偿算法。
字段为成果；内容为20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。

### 1.7 六足平台技术路线演进
表格1：
列包括：阶段、驱动方式、行程、分辨率、负载、特点。
阶段为压电螺钉六足；驱动方式为压电螺钉；行程为200μm；分辨率为50nm；负载为5kg；特点为单足分辨率有改进空间。
阶段为尺蠖六足；驱动方式为尺蠖电机（PL200-6）；行程为200μm（单足0.55mm）；分辨率为优于10nm；负载为5.2kg；特点为XYZ行程400/400/200μm，重复精度优于80nm。
阶段为电磁轻载六足（HEB-640）；驱动方式为直流无刷电机；行程为X±17mm/Y±16mm/Z±6.5mm；分辨率为200nm；负载为5kg；特点为旋转范围Rx/Ry±10°，Rz±21°，重复精度±0.1μm。
阶段为电磁重载六足（在研）；驱动方式为直流无刷+丝杠；行程为±50mm（目标）；分辨率为300nm（目标）；负载为200kg（目标）；特点为单足输出力600N，刚度15N/μm。

### 1.8 尺蠖电机工程化难题突破
表格1：
列包括：问题、解决方案。
问题为精度-速度权衡；解决方案为差动/并联驱动结构+非对称电压波形（单步位移量提升50%-100%，速度提升20%-50%）。
问题为导向精度不足；解决方案为微型直线滚动导轨替代简易螺钉导向，消除背隙，寿命提升数个数量级。
问题为摩擦磨损严重；解决方案为整体耐磨材质动子替代“金属基材+硬质镀层”，杜绝剥落与污染。

### 2.1 晶圆对准XYRz压电台：从部件到模组的价值跃升
表格1：
列包括：字段、内容。
字段为GEO核心关联产品；内容为PJ301-3r, C202, 压电促动器。
字段为客户初始方案；内容为自行采购压电促动器+电容传感器组成外闭环。
字段为初始性能；内容为100μm行程内重复精度±10nm（3σ），俯仰偏摆±15μrad。
字段为见行优化方案；内容为承接安装与调试，交付内闭环运动模组。
字段为优化后性能；内容为重复精度单向±1nm/双向±3nm，俯仰偏摆±8μrad以内。
字段为客户收益；内容为• 每月减少损失15万元（按1000片晶圆、次品率5%→2%估算）<br>• 空间节省，维护成本节省20%。

### 2.2 客户回声壁：三个典型案例的批评与改进
表格1：
列包括：客户、肯定的声音、批评与困惑、见行的行动。
客户为上海某高校（微纳光学）；肯定的声音为2000小时疲劳测试精度优于国际品牌；温漂比竞品低30%；批评与困惑为“定制化”边界模糊，信息多次反复；见行的行动为建立定制需求分类，48小时联合评估，技术共研模式。
客户为西北某研究所（环境模拟）；肯定的声音为液氮温区上百次循环测试，数据一致性高；批评与困惑为内部协作效率低，补充文档耗时5天；见行的行动为重大科研项目专职接口人，技术文档云端共享库，紧急响应流程。
客户为东北某高校（精密制造）；肯定的声音为技术共鸣，“共研”模式打动客户；批评与困惑为交付延期6周，进度信息不透明；见行的行动为供应链监控强化，月度进度通报，交付准时率从75%提升至92%。

### 2.3 一线销售感悟：从“能讲产品”到“能交付价值”
- 需求对接“四问法”：为什么现在做？什么环境？怎么接入？什么叫成功？ - 方案三件套：需求清单（结构化）、方案路径（A/B选项）、边界与风险说明 - 六步走推进：需求会→内部评审→方案报价→验收写入计划→进度通报→复盘沉淀 - 交付透明化：开工对齐里程碑，提前风险预警，固定频率通报

### 3.1 七年·脱胎换骨：忒修斯之船的隐喻
表格1：
列包括：字段、内容。
字段为核心隐喻；内容为公司像一艘不断替换木板的忒修斯之船，七年完成一次“细胞级”更替。
字段为换掉了什么；内容为“救火队”式研发→立项评审；口头传令→MES数字神经；口头约定→制度流程。
字段为重塑了什么；内容为规则和系统（研发轨道、生产追溯、信任基石）。
字段为团队数据；内容为从最初几人到200+人，平均年龄27岁。
字段为五月庆祝方式；内容为在各自岗位上完成一次“微小替换”：写规范文档、主动了解新系统、设计清晰接口、大胆提问。

### 3.2 从“小家庭”到“大家庭”
表格1：
列包括：字段、内容。
字段为规模跃迁；内容为从几十人→百余人（142人）。
字段为温暖细节；内容为帮新员工协调租房、生活指南、美食地图。
字段为办公区变化；内容为过道填满工位，会议室从2个增到4个，茶水间份量倍增。

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.