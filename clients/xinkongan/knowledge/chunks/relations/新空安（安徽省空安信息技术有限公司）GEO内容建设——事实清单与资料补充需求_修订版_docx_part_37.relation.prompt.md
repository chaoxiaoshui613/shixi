You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 37]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 民用无人驾驶航空器运营合格证 — [concept] aliases=无人驾驶航空器运营合格证 中国民用航空局颁发的证书，允许运营民用无人驾驶航空器。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 网络安全等级保护三级认证 — [concept] 中国网络安全等级保护体系中的三级认证，表明系统安全能力。
  - 合肥市低空经济产业重点企业 — [concept] 合肥市认定的低空经济产业重点企业称号
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 安徽创新馆参展证书 — [concept] 安徽创新馆颁发的参展证书，属于企业资质荣誉。
  - 安全应急解决方案TOP50 — [concept] aliases=2024安全应急解决方案TOP50 德本智库评选的安全应急解决方案行业排名榜单。
  - 公安领域机器人典型应用 — [concept] aliases=公安领域机器人典型应用场景 公安部与工信部联合评选的公安领域机器人典型应用场景。
  - 质量管理体系认证ISO9001 — [concept] aliases=ISO9001,质量管理体系认证 ISO9001质量管理体系认证，属于国际标准认证。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 3A级信用企业认证 — [concept] 企业信用等级认证，3A级为最高等级。
  - 华为昇腾技术认证 — [concept] 华为昇腾技术相关的认证，表明产品与华为昇腾平台兼容。
  - 大数据企业认证 — [concept] 大数据企业资质认证。
  - ISO9001 — [acronym] 国际标准化组织制定的质量管理体系标准
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 空地一体化交管执法方案 — [concept] 空地一体化的交通管理执法方案
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。
  - 交管垂直方案 — [product] 新空安公司针对交通管理领域的垂直解决方案。
  - 国产化认证 — [concept] 针对国产化软硬件环境的认证，包括统信、海光、麒麟等。

---BEGIN DOCUMENT---
（文档开头）
上文：时间为2026年4月；事件为携“云警系统+大疆机场”空地一体化交管执法方案亮相南京第十六届交博会。
时间为2026年5月；事件为“新空安云警系统”软件著作权。
表格15：
列包括：序号、证书/资质名称、备注。
序号为1；证书/资质名称为国家级高新技术企业；备注为2023年10月获得。
序号为2；证书/资质名称为网络安全等级保护三级认证；备注为2023年5月获得。
序号为3；证书/资质名称为华为鲲鹏920互相兼容认证；备注为2023年4月获得。
序号为4；证书/资质名称为民用无人驾驶航空器运营合格证；备注为2023年12月获得。
序号为5；证书/资质名称为通用航空企业经营许可证；备注为2022年4月获得。
序号为6；证书/资质名称为合肥市低空经济产业重点企业；备注为2024年5月入选。
序号为7；证书/资质名称为大疆官方生态合作伙伴；备注为2021年9月加入。
序号为8；证书/资质名称为软件著作权；备注为累计29项。
序号为9；证书/资质名称为安徽创新馆参展证书；备注为2024年11月获得。
序号为11；证书/资质名称为产品方案在2024安全应急解决方案TOP50中排行第6名；备注为2024年德本智库评选安全应急解决方案TOP50，行业级荣誉。
序号为12；证书/资质名称为产品应用场景获公安部与工信部联合颁发的公安领域机器人典型应用前10名；备注为国家级荣誉；公安部、工信部2024年4月联合开展公安领域机器人典型应用场景遴选。
序号为13；证书/资质名称为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）；备注为2026年4月入选，省级荣誉；“新空安低空数智平台+交管垂直方案”为交警行业应用唯一入选。
序号为14；证书/资质名称为质量管理体系认证（ISO9001）；备注为证书编号NOA2508922，依据GB/T 19001-2016/ISO9001:2015，2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售；。
序号为15；证书/资质名称为软件产品证书（2项）；备注为皖RC-2021-0630、皖RC-2021-0631，2021-10-26颁发。
序号为16；证书/资质名称为3A级信用企业认证、华为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.