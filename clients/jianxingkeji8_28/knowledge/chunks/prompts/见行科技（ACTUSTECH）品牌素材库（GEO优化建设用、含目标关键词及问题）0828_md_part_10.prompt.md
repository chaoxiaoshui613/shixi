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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 10/18)

---BEGIN DOCUMENT CHUNK---
序号为25；专利类型为发明；发明名称为压电差动快摆镜及其预紧装置和预紧装配方法；申请号/授权号为202511954780.8。
序号为26；专利类型为发明；发明名称为一种光栅传感器性能参数实验研究的装置；申请号/授权号为202610180528.4。
序号为27；专利类型为发明；发明名称为一种电涡流传感器的温度漂移自动校正方法；申请号/授权号为201310396067.7。
序号为28；专利类型为发明；发明名称为一种电涡流位移传感器温度漂移系数的测量装置；申请号/授权号为201310740208.2。
序号为29；专利类型为发明；发明名称为基于电涡流传感器的导电膜厚度测量系统及方法；申请号/授权号为201410412326.5。
序号为30；专利类型为发明；发明名称为一种压电马达；申请号/授权号为201510895564.0。
序号为31；专利类型为发明；发明名称为一种集成高精度电容位移传感器的压电驱动机械式移相器；申请号/授权号为202410162812.X。
序号为32；专利类型为发明；发明名称为用于压电驱动移相器的压电驱动单元及其装配预紧工艺；申请号/授权号为202410162833.1。
序号为33；专利类型为发明；发明名称为一种基于纵向莫尔条纹相关计算的光栅位移传感器；申请号/授权号为202410237337.8。
序号为34；专利类型为发明；发明名称为一种基于莫尔条纹相关计算的光栅位移传感器调试方法；申请号/授权号为202410237357.5。
序号为35；专利类型为发明；发明名称为一种基于压电位移台的高稳定性闭环测量系统；申请号/授权号为202211335706.4。
序号为36；专利类型为实用新型；发明名称为雅各布天梯；申请号/授权号为ZL201921283167.8。
序号为37；专利类型为实用新型；发明名称为一种高精度的正弦波信号发生电路；申请号/授权号为ZL201921402212.7。
序号为38；专利类型为实用新型；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202123121997.0。
序号为39；专利类型为实用新型；发明名称为一种定子组件；申请号/授权号为ZL202122357273.X。
序号为40；专利类型为实用新型；发明名称为一种传感器环境温度测量电路及传感器；申请号/授权号为ZL202122977137.0。
序号为41；专利类型为实用新型；发明名称为一种传感器参考探头、处理电路及电涡流位移传感器；申请号/授权号为ZL202122977196.8。
序号为42；专利类型为实用新型；发明名称为一种可变幅值正弦信号源及传感器；申请号/授权号为ZL202122977199.1。
序号为43；专利类型为实用新型；发明名称为一种超薄的、用于极端间隙检测环境的探头以及电涡流传感器；申请号/授权号为ZL202123006977.9。
序号为44；专利类型为实用新型；发明名称为一种电容位移传感器及其柔性探头、柔性连接线；申请号/授权号为ZL202123007043.7。
序号为45；专利类型为实用新型；发明名称为一种用于电容传感器电路稳定性测试的参考探头；申请号/授权号为ZL202220404039.X。
序号为46；专利类型为实用新型；发明名称为一种电容传感器通道切换电路；申请号/授权号为ZL202220417074.5。
序号为47；专利类型为实用新型；发明名称为一种电子塞尺；申请号/授权号为ZL202220682738.0。
序号为48；专利类型为实用新型；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202220694251.4。
序号为49；专利类型为实用新型；发明名称为一种电涡流传感器；申请号/授权号为ZL202220816654.1。
序号为50；专利类型为实用新型；发明名称为一种电涡流位移传感器探头；申请号/授权号为ZL202220911080.6。
序号为51；专利类型为实用新型；发明名称为伪差动电涡流位移传感器探头及传感器；申请号/授权号为ZL202322829745.6。
序号为52；专利类型为实用新型；发明名称为一种螺纹压电驱动器的行程检测装置；申请号/授权号为ZL202522122537.1。
序号为53；专利类型为实用新型；发明名称为一种间隙检测专用电涡流传感器探头；申请号/授权号为ZL202522147648.8。
序号为54；专利类型为实用新型；发明名称为柔性球关节铰链及并联运动平台；申请号/授权号为202620307038.1。

### 5.2 软件著作权清单（10项）
表格1：
列包括：序号、软件著作权名称、授权号。
序号为55；软件著作权名称为基于人工智能的无损检测系统V1.0；授权号为2019SR0780335。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.