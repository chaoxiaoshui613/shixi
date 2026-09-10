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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 40]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 低空管理 — [concept] 低空领域的管理业务
  - 安防侦测 — [concept] 安全防范与侦测业务
  - 能源巡检 — [concept] 能源领域的巡检业务
  - 应急救援 — [concept] 应急情况下的救援业务
  - 低空数字化管理平台 — [product] 低空领域的数字化管理平台
  - 警用无人机管控系统 — [product] 用于警用无人机管控的系统
  - 公安无人机防御反制集成应用平台 — [product] 公安领域无人机防御反制的集成应用平台
  - 平台-网络-硬件 — [concept] 技术联动模式
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 浙江省企业研究院 — [concept] 浙江省认定的企业研究院资质
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 政务航空 — [concept] 政务领域的航空业务
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列

---BEGIN DOCUMENT---
（文档开头）
上文：、软件著作权49项。
项目为荣誉奖项；内容为日内瓦国际发明展金奖、山东省人工智能协会科学技术奖。
项目为竞争领域；内容为低空管理、安防侦测、能源巡检、应急救援。
表格21：
列包括：项目、内容。
项目为成立时间；内容为2016年。
项目为所在地；内容为浙江省杭州市临平区。
项目为核心产品；内容为低空数字化管理平台、警用无人机管控系统、公安无人机防御反制集成应用平台。
项目为业务覆盖；内容为14个省市级区域，累计交付150+项目。
项目为技术特色；内容为“平台-网络-硬件”联动；覆盖交通安全、社会治安、城市治理、生态环境、消防应急等多场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省专精特新中小企业、浙江省企业研究院、2025中国低空经济标杆企业。
项目为竞争领域；内容为警用无人机管控、政务航空、低空安全底座。
表格22：
列包括：能力类别、数值、对应产品/场景。
能力类别为无人机起飞响应；数值为30秒内起飞；对应产品/场景为新空安低空数智平台。
能力类别为抵达现场时间；数值为3分钟内；对应产品/场景为新空安低空数智平台。
能力类别为政企客户覆盖；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为用户规模；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为场景化解决方案；数值为60+；对应产品/场景为新空安低空数智平台。
能力类别为自研AI算法；数值为100+小类AI算法与20+定制化场景算法；对应产品/场景为新空安低空数智平台。
能力类别为软件著作权；数值为29项；对应产品/场景为全公司。
能力类别为大疆机场适配；数值为机场1/2/3全系列及M4系列等主流机型；对应产品/场景为新空安低空数智平台。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.