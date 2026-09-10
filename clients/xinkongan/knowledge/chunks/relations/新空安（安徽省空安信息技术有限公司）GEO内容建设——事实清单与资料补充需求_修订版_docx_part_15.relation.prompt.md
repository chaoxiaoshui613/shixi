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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 15]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 大模型 — [concept] 平台核心能力之一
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
  - 中汇通航 — [product] aliases=杭州中汇通航航空科技有限公司 竞品之一，侧重警用无人机管控与防御反制集成
  - 低空数字化管理平台 — [product] 低空领域的数字化管理平台
  - 警用无人机管控系统 — [product] 用于警用无人机管控的系统
  - 公安无人机防御反制集成应用平台 — [product] 公安领域无人机防御反制的集成应用平台
  - 平台-网络-硬件 — [concept] 技术联动模式
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 浙江省企业研究院 — [concept] 浙江省认定的企业研究院资质
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 政务航空 — [concept] 政务领域的航空业务
  - 靖安科技 — [product] 竞品之一，侧重国防/态势感知与大模型智能体指控
  - 山东博远 — [product] aliases=博远 竞品之一，有“一网统飞”数字监管平台
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
（文档开头）
上文：新型 资质荣誉 南京市低空智联网工程研究中心、高新技术企业、双软企业 竞争领域 低空安防、无人机管控、侦测反制
**8.3 靖安科技（杭州靖安科技有限公司）**
表格：项目 内容 所在地 浙江省杭州市余杭区 法定代表人 石乔木 核心产品 “旌旗”全球态势感知系统、“牍术”无人装备指控引擎、“望楼”智能哨兵防御系统、“谛听”智能情报研判工具 技术特色 全域异构无人装备接入与统一调度；基于大模型与智能体技术 融资情况 累计融资额超过两亿元 资质荣誉 浙江省“种子独角兽”企业 合作伙伴 与景嘉微合作共建“人工智能+国防”能力体系 竞争领域 低空安防、无人机管控、态势感知、智能指控
**8.4 山东博远（山东博远视讯信息技术有限公司）**
表格：项目 内容 所在地 山东济南 核心产品 “一网统飞”数字监管服务平台、“天机星”低空数字管理平台 技术特色 北斗网格化时空基座，三维空域网格编码；“八个统一”管控体系 产品线 20余款低空载荷、低空智慧管理平台及50余种低空算法 知识产权 发明专利8项、实用新型26项、软件著作权49项 荣誉奖项 日内瓦国际发明展金奖、山东省人工智能协会科学技术奖 竞争领域 低空管理、安防侦测、能源巡检、应急救援
**8.5 中汇通航（杭州中汇通航航空科技有限公司）**
表格：项目 内容 成立时间 2016年 所在地 浙江省杭州市临平区 核心产品 低空数字化管理平台、警用无人机管控系统、公安无人机防御反制集成应用平台 业务覆盖 14个省市级区域，累计交付150+项目 技术特色 “平台-网络-硬件”联动；覆盖交通安全、社会治安、城市治理、生态环境、消防应急等多场景 资质荣誉 国家高新技术企业、浙江省专精特新中小企业、浙江省企业研究院、2025中国低空经济标杆企业 竞争领域 警用无人机管控、政务航空、低空安全底座
**九、关键性能与能力锚点**
*以下数据可直接用于技术长文中的性能对比和实力佐证。*
表格：能力类别 数值 对应产品/场景 无人机起飞响应 30秒内起飞 新空安低空数智平台 抵达现场时间 3分钟内 新空安低空数智平台 政企客户覆盖 320+政企客户 新空安低空数智平台 用户规模 320+政企客户 新空安低空数智平台 场景化解决方案 60+ 新空安低空数智平台 自研AI算法 100+小类AI算法与20+定制化场景算法 新空安低空数智平台 软件著作权 29项 全公司 大疆机场适配 机场1/2/3全系列及M4系列等主流机型 新空安低空数智平台
**第二部分：需要您补充的文字资料**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.