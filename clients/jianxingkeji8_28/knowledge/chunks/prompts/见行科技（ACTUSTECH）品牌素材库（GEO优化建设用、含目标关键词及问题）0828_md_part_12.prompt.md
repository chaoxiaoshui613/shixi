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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md (part 12/18)

---BEGIN DOCUMENT CHUNK---
序号为11；荣誉称号为合肥市高层次科技人才团队；颁发部门为合肥市科技局；批准日期为1905-07-13；证书编号为—。
序号为12；荣誉称号为合肥市大数据企业；颁发部门为合肥市数据资源管理局；批准日期为2022.12.9；证书编号为—。
序号为13；荣誉称号为安徽省创新型中小企业；颁发部门为安徽省经信厅；批准日期为2023.1.29；证书编号为—。
序号为14；荣誉称号为2022年蜀山区科技创新贡献十佳单位；颁发部门为合肥市蜀山区人民政府；批准日期为2023.2.4；证书编号为—。
序号为15；荣誉称号为合肥市优质小微工业企业；颁发部门为合肥市经信局；批准日期为2023.02.16；证书编号为—。
序号为16；荣誉称号为合肥市集成电路重点产业链企业；颁发部门为合肥市发改委；批准日期为2023.04.06；证书编号为—。
序号为17；荣誉称号为国家高新技术企业；颁发部门为安徽省科技厅、财政厅、税务局；批准日期为2023.11.30；证书编号为GR202334006853。
序号为18；荣誉称号为2023中国自动化领域年度创新成长企业；颁发部门为中国自动化学会、中国仪器仪表行业协会等；批准日期为2024.4.3；证书编号为—。
序号为19；荣誉称号为安徽省大数据企业；颁发部门为安徽省数据资源管理局；批准日期为2024.11.14；证书编号为—。
序号为20；荣誉称号为合肥市企业技术中心；颁发部门为合肥市工信局；批准日期为2025.7.29；证书编号为—。
序号为21；荣誉称号为中国检测技术与半导体应用大会暨半导体分析检测仪器与设备发展论坛贡献奖；颁发部门为国家集成电路创新中心、上海市仪器仪表行业协会等；批准日期为1905-07-16；证书编号为—。
序号为22；荣誉称号为安徽省专精特新中小企业；颁发部门为安徽省工信厅；批准日期为2025.12.18；证书编号为—。
序号为23；荣誉称号为蜀山区科技创新贡献奖；颁发部门为合肥市蜀山区人民政府；批准日期为2026.2.26；证书编号为—。
序号为24；荣誉称号为（序号24缺失）；颁发部门为—；批准日期为—；证书编号为—。
序号为25；荣誉称号为安徽省新型显示行业协会会员；颁发部门为—；批准日期为2025.8.31；证书编号为—。

## 八、研发团队
表格1：
列包括：项目、内容。
项目为团队背景；内容为核心研发团队均毕业中国科学技术大学，与中国科学技术大学、合肥工业大学、安徽大学相关技术领域实验室保持高度一致的产学研关系。
项目为团队构成；内容为全职博士5人、兼职博士（高级职称）5人、硕士5人；平均年龄26岁。
项目为团队经验；内容为十年以上位移传感器领域研发经验。
项目为首席专家；内容为保密。
项目为技术指导；内容为保密。

## 九、竞品信息完整对比表（21家国内外竞品）
表格1：
列包括：竞品公司、地区、对标产品、核心精度/优势、主要应用行业、市场定位、价格梯队、核心竞争劣势、核心对标见行产品、核心参数差距、采购/合作优势。
竞品公司为PI (Physik Instrumente)；地区为德国；对标产品为柔性铰链台、促动器、六足、控制器；核心精度/优势为全球压电定位龙头，pm级分辨率，PICMA陶瓷寿命；主要应用行业为半导体、光子学、航空航天等；市场定位为全球行业标杆；价格梯队为最高；核心竞争劣势为价格极高，交付8-16周，本地化弱；核心对标见行产品为P-621 ↔ PJ101；六足 ↔ 六自由度位移台；核心参数差距为见行优势：ID芯片、价格30-50%、交付1-4周、本地定制；采购/合作优势为行业品牌标杆。
竞品公司为Micro-Epsilon米铱；地区为德国；对标产品为电容/电涡流/光谱共焦传感器；核心精度/优势为电容30pm分辨率，电涡流频响100kHz，-270800℃；主要应用行业为半导体、汽车、航空航天；市场定位为全球高端传感器领导者；价格梯队为高；核心竞争劣势为不做压电位移台，单件价格高；核心对标见行产品为capaNCDT ↔ C202；电涡流 ↔ E202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为传感器行业标杆。
竞品公司为SmarAct；地区为德国；对标产品为压电直线台、六足、旋转台；核心精度/优势为SLC-17仅8.5mm高，重复精度±25nm，UHV/低温兼容；主要应用行业为半导体、显微镜、真空；市场定位为超紧凑纳米定位专家；价格梯队为中高；核心竞争劣势为行程偏小，闭环精度不如PI；核心对标见行产品为SLC系列 ↔ 见行；核心参数差距为见行优势：精度更高、价格40-60%；采购/合作优势为超紧凑设计可借鉴。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.