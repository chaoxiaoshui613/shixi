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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 39]

Known glossary terms (extract relations ONLY between these):
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 大模型 — [concept] 平台核心能力之一
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 天机星 — [product] aliases=天机星低空数字管理平台 低空数字管理平台名称
  - 北斗网格化时空基座 — [concept] 基于北斗的网格化时空技术底座
  - 三维空域网格编码 — [concept] 对三维空域进行网格化编码的技术
  - 八个统一 — [concept] aliases=八个统一管控体系 管控体系名称
  - 低空载荷 — [product] 低空设备所搭载的载荷产品
  - 低空智慧管理平台 — [product] 低空领域的智慧管理平台
  - 低空管理 — [concept] 低空领域的管理业务
  - 安防侦测 — [concept] 安全防范与侦测业务
  - 能源巡检 — [concept] 能源领域的巡检业务
  - 应急救援 — [concept] 应急情况下的救援业务
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制

---BEGIN DOCUMENT---
（文档开头）
上文：；79个应用场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业。
项目为竞争领域；内容为城市管理、基层治理无人机巡检。
表格18：
列包括：项目、内容。
项目为产品起步；内容为2016年。
项目为所在地；内容为南京。
项目为核心产品；内容为大翼风筝线无人机管理系统、大翼飞驳空地协同系统、KiteAware无人机感知系统。
项目为技术特色；内容为低空监视、无人机管理、侦测设备；融合无线电探测、频谱感知、雷达与光电多源技术。
项目为研发实力；内容为超60名技术人员，19项软著、3项国内发明专利、1项美国发明专利、18项实用新型。
项目为资质荣誉；内容为南京市低空智联网工程研究中心、高新技术企业、双软企业。
项目为竞争领域；内容为低空安防、无人机管控、侦测反制。
表格19：
列包括：项目、内容。
项目为所在地；内容为浙江省杭州市余杭区。
项目为法定代表人；内容为石乔木。
项目为核心产品；内容为“旌旗”全球态势感知系统、“牍术”无人装备指控引擎、“望楼”智能哨兵防御系统、“谛听”智能情报研判工具。
项目为技术特色；内容为全域异构无人装备接入与统一调度；基于大模型与智能体技术。
项目为融资情况；内容为累计融资额超过两亿元。
项目为资质荣誉；内容为浙江省“种子独角兽”企业。
项目为合作伙伴；内容为与景嘉微合作共建“人工智能+国防”能力体系。
项目为竞争领域；内容为低空安防、无人机管控、态势感知、智能指控。
表格20：
列包括：项目、内容。
项目为所在地；内容为山东济南。
项目为核心产品；内容为“一网统飞”数字监管服务平台、“天机星”低空数字管理平台。
项目为技术特色；内容为北斗网格化时空基座，三维空域网格编码；“八个统一”管控体系。
项目为产品线；内容为20余款低空载荷、低空智慧管理平台及50余种低空算法。
项目为知识产权；内容为发明专利8项、实用新型26项、软件著作权49项。
项目为荣誉奖项；内容为日内瓦国际发明展金奖、山东省人工智能协会科学技术奖。
项目为竞争领域；内容为低空管理、安防侦测、能源巡检、应急救援。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.