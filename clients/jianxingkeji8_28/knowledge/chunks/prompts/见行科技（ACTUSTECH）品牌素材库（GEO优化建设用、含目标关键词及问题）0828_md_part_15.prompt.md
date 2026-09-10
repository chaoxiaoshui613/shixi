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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 15/18)

---BEGIN DOCUMENT CHUNK---
参数类别为最大行程（长行程台）；典型值为±25mm（总行程50mm）；对应产品为PL151-50。
参数类别为最大行程（压电螺钉）；典型值为26 mm；对应产品为PA101-26。
参数类别为最大速度（旋转台）；典型值为540°/s；对应产品为PR210-42超声转台。
参数类别为最小步距（长行程）；典型值为5 nm；对应产品为PL121-40, PL151系列。
参数类别为传感器最高分辨率（电容）；典型值为10Hz：0.00015% FSO / 1kHz：0.001% FSO / 8kHz：0.003% FSO；对应产品为C202。
参数类别为多通道最大通道数；典型值为64通道（组网）；对应产品为CG101。
参数类别为最小孔径变化量；典型值为1 μm；对应产品为PRI150电动光闸。
参数类别为最高传感器带宽；典型值为10 kHz；对应产品为E202/E281电涡流传感器。
参数类别为最大推力（促动器）；典型值为850 N（阻滞力）；对应产品为PZ系列。

### 1.1 0.1纳米征程：从“卡脖子”到精度之巅
表格1：
列包括：字段、内容。
字段为故事标题；内容为0.1纳米的征程：从卡喉之痛到精度之巅。
字段为时间节点；内容为2015年（萌芽）→ 2017年（LAMOST立项）→ 2019年（公司成立）→ 2024-2025年（国际领先鉴定）。
字段为核心人物；内容为冯志华教授（中科大）、李伟博士（CEO）、李明夏、赵国锋等。
字段为背景痛点；内容为2015年中科大实验室进口美国卡曼传感器瘫痪，返修需半年；2017年国家LAMOST望远镜因德国米铱传感器性能不足（仅1小时连续观测）陷入困局。
字段为关键突破；内容为• 突破0.1nm分辨率，达到“触摸原子边界”的精度<br>• 解决-25℃低温下金属-玻璃结合处热应力开裂问题<br>• 驯服温漂“幽灵”，实现长期稳定输出<br>• LAMOST项目实现11.5小时连续稳定观测，较德国方案提升1个数量级。
字段为精神提炼；内容为期待、扎根、信心——三个词概括中国科技人的精神底色。
字段为直接引用金句；内容为“大国，要有技术自立的傲骨与不可推卸的担当。”“小国可以购买现成的钥匙，但大国必须亲手锻造属于自己的钥匙。”。

### 1.2 全国产数字化TSI项目
表格1：
列包括：字段、内容。
字段为核心成果；内容为采用见行纳米级电涡流传感器，性能优于美、日、德，达到国际领先水平。
字段为落地验证；内容为2023年在华能莱芜电厂330MW机组成功投运，消除“后门”隐患。
字段为荣誉；内容为入选国家能源局第四批首台（套）重大技术装备、2024年度国有企业十大数字技术成果等。

### 1.3 高动态压电超声旋转台研制
表格1：
列包括：字段、内容。
字段为客户要求；内容为50ms内完成18°位置切换，双向重复定位精度（3σ）<60μrad。
字段为技术挑战；内容为惯性台速度不够，超声台精度不足。
字段为解决方案；内容为开发新型超声驱动结构，融合高精度光栅传感器+自研控制算法，实现速度3°/s至1200°/s可调，负载提升至10kg。
字段为验证结果；内容为通过>10⁷次寿命测试（精度衰减<8%），批量交付于半导体光刻对准、空间光调制器。
字段为环境适应性；内容为5℃-45℃工况全动态指标达标。

### 1.4 高精度移相器：菲索干涉仪的核心引擎
表格1：
列包括：字段、内容。
字段为应用场景；内容为菲索平面/球面激光干涉仪（光学表面形貌检测）。
字段为技术突破；内容为• 移相精度≤0.2nm<br>• 1kHz采样率下闭环位移峰峰值噪声<0.5nm<br>• 负载15kg下所有性能达标<br>• 兼容10⁻⁶ Pa高真空<br>• 500万次老化测试后位移残差<0.4nm<br>• 线缆长度>20米，支持远距离安装。
字段为客户价值；内容为驱动整机设备性能跨越式提升，达到国际顶尖水平。

### 1.5 压电螺钉：小螺钉驱动大创新
表格1：
列包括：字段、内容。
字段为核心技术；内容为惯性驱动（锯齿波→压电堆微变形→静摩擦推进）。
字段为驱动力跃升；内容为从25N提升至50N（材料、结构、驱动方法三大协同创新）。
字段为真空适应性；内容为实现超高真空（UHV）兼容，突破材料、工艺、高温等多重难关。
字段为应用；内容为精密定位台、光学调整镜架、真空设备光路调节。

### 1.6 液氧泵专用电涡流传感器
表格1：
列包括：字段、内容。
字段为极端环境；内容为液氧（-183℃）、强氧化性、高压（数MPa）。
字段为三大难题；内容为强氧化性阻燃材料、极低温抑制温漂、高压密封。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.