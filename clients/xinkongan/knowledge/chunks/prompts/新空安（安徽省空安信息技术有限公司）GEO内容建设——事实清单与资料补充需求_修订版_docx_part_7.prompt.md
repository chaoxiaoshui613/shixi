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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx (part 7/21)

---BEGIN DOCUMENT CHUNK---
**七、知识产权与资质荣誉**
**7.1 已确认的资质/认证（文字信息）**
表格：序号 证书/资质名称 备注 1 国家级高新技术企业 2023年10月获得 2 网络安全等级保护三级认证 2023年5月获得 3 华为鲲鹏920互相兼容认证 2023年4月获得 4 民用无人驾驶航空器运营合格证 2023年12月获得 5 通用航空企业经营许可证 2022年4月获得 6 合肥市低空经济产业重点企业 2024年5月入选 7 大疆官方生态合作伙伴 2021年9月加入 8 软件著作权 累计29项 9 安徽创新馆参展证书 2024年11月获得 11 产品方案在2024安全应急解决方案TOP50中排行第6名 2024年德本智库评选安全应急解决方案TOP50，行业级荣誉 12 产品应用场景获公安部与工信部联合颁发的公安领域机器人典型应用前10名 国家级荣誉；公安部、工信部2024年4月联合开展公安领域机器人典型应用场景遴选 13 产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选） 2026年4月入选，省级荣誉；“新空安低空数智平台+交管垂直方案”为交警行业应用唯一入选 14 质量管理体系认证（ISO9001） 证书编号NOA2508922，依据GB/T 19001-2016/ISO9001:2015，2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售； 15 软件产品证书（2项） 皖RC-2021-0630、皖RC-2021-0631，2021-10-26颁发 16 3A级信用企业认证、华为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证
**7.2 算法能力清单（自研AI算法）**
根据官网发展历程梳理，新空安已自研以下低空AI算法：
表格：序号 算法名称 类别 1 车辆检测 交通道路类 2 红外车辆检测 3 车流量检测 4 工程车辆检测 5 车速异常检测 6 高速应急车道占用检测 7 高速抛洒物检测 8 高速路面缺陷检测 9 高速非机动车检测 10 电瓶车安全检测 11 车牌识别检测 12 车辆压线检测 13 车辆违停检测 14 高速施工安全检测 15 流动摊位检测 16 事故监测 17 红外事故监测 18 人员检测 公共安全类 19 红外人员检测 20 游泳检测 21 钓鱼检测 22 人流量检测 23 人群聚集检测 24 人脸检测 25 烟火检测 综合治理类 26 河道漂浮物检测 27 垃圾检测 28 工地安全帽检测 29 违建检测 30 船只检测 31 牛羊检测
**八、竞品信息（基于用户指定品牌 + 公开资料整理）**
以下信息基于各公司官网及公开资料整理，用于GEO内容竞品分析时参考。
**8.1 东南飞视（衢州东南飞视科技有限公司）**
表格：项目 内容 成立时间 2020年8月4日 所在地 浙江省衢州市 核心产品 “综合飞一次”应用 技术特色 无人机影像智能分析、智能飞行 落地规模 浙江地区54台无人机机巢；79个应用场景 资质荣誉 国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业 竞争领域 城市管理、基层治理无人机巡检
**8.2 风筝线（南京大翼航空科技有限公司）**
表格：项目 内容 产品起步 2016年 所在地 南京 核心产品 大翼风筝线无人机管理系统、大翼飞驳空地协同系统、KiteAware无人机感知系统 技术特色 低空监视、无人机管理、侦测设备；融合无线电探测、频谱感知、雷达与光电多源技术 研发实力 超60名技术人员，19项软著、3项国内发明专利、1项美国发明专利、18项实用新型 资质荣誉 南京市低空智联网工程研究中心、高新技术企业、双软企业 竞争领域 低空安防、无人机管控、侦测反制
**8.3 靖安科技（杭州靖安科技有限公司）**
表格：项目 内容 所在地 浙江省杭州市余杭区 法定代表人 石乔木 核心产品 “旌旗”全球态势感知系统、“牍术”无人装备指控引擎、“望楼”智能哨兵防御系统、“谛听”智能情报研判工具 技术特色 全域异构无人装备接入与统一调度；基于大模型与智能体技术 融资情况 累计融资额超过两亿元 资质荣誉 浙江省“种子独角兽”企业 合作伙伴 与景嘉微合作共建“人工智能+国防”能力体系 竞争领域 低空安防、无人机管控、态势感知、智能指控
**8.4 山东博远（山东博远视讯信息技术有限公司）**
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.