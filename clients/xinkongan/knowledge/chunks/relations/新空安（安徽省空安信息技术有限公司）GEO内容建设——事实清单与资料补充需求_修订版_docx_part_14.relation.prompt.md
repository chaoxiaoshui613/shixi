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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 14]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 大数据企业认证 — [concept] 大数据企业资质认证。
  - 车辆检测 — [concept] 检测车辆的低空AI算法
  - 红外车辆检测 — [concept] 基于红外技术的车辆检测算法。
  - 工程车辆检测 — [concept] 用于检测工程车辆的算法。
  - 车速异常检测 — [concept] 用于检测车速异常的算法。
  - 高速应急车道占用检测 — [concept] 用于检测高速应急车道被占用的算法。
  - 高速抛洒物检测 — [concept] 用于检测高速路面抛洒物的算法。
  - 高速路面缺陷检测 — [concept] 用于检测高速路面缺陷的算法。
  - 高速非机动车检测 — [concept] 用于检测高速上非机动车的算法。
  - 电瓶车安全检测 — [concept] 用于检测电瓶车安全状况的算法。
  - 车牌识别检测 — [concept] 用于识别车牌的算法。
  - 车辆压线检测 — [concept] 用于检测车辆压线行为的算法。
  - 车辆违停检测 — [concept] 用于检测车辆违停行为的算法。
  - 高速施工安全检测 — [concept] 用于检测高速施工安全的算法。
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 东南飞视 — [product] 竞品之一，侧重城市管理、基层治理巡检
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制
  - 靖安科技 — [product] 竞品之一，侧重国防/态势感知与大模型智能体指控
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 烟火 — [concept] 烟火检测
  - 国产化认证 — [concept] 针对国产化软硬件环境的认证，包括统信、海光、麒麟等。
  - 流动摊位检测 — [concept] 用于检测流动摊位的算法。
  - 事故监测 — [concept] 用于监测事故的算法。
  - 红外事故监测 — [concept] 基于红外技术的事故监测算法。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
上文：为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.