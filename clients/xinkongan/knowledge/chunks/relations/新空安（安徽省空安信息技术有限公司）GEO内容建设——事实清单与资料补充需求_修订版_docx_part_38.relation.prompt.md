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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 38]

Known glossary terms (extract relations ONLY between these):
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 3A级信用企业认证 — [concept] 企业信用等级认证，3A级为最高等级。
  - 华为昇腾技术认证 — [concept] 华为昇腾技术相关的认证，表明产品与华为昇腾平台兼容。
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
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 烟火 — [concept] 烟火检测
  - 国产化认证 — [concept] 针对国产化软硬件环境的认证，包括统信、海光、麒麟等。
  - 流动摊位检测 — [concept] 用于检测流动摊位的算法。
  - 事故监测 — [concept] 用于监测事故的算法。
  - 红外事故监测 — [concept] 基于红外技术的事故监测算法。

---BEGIN DOCUMENT---
（文档开头）
上文：2021-0631，2021-10-26颁发。
序号为16；证书/资质名称为3A级信用企业认证、华为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证。
表格16：
列包括：序号、算法名称、类别。
序号为1；算法名称为车辆检测；类别为交通道路类。
序号为2；算法名称为红外车辆检测。
序号为3；算法名称为车流量检测。
序号为4；算法名称为工程车辆检测。
序号为5；算法名称为车速异常检测。
序号为6；算法名称为高速应急车道占用检测。
序号为7；算法名称为高速抛洒物检测。
序号为8；算法名称为高速路面缺陷检测。
序号为9；算法名称为高速非机动车检测。
序号为10；算法名称为电瓶车安全检测。
序号为11；算法名称为车牌识别检测。
序号为12；算法名称为车辆压线检测。
序号为13；算法名称为车辆违停检测。
序号为14；算法名称为高速施工安全检测。
序号为15；算法名称为流动摊位检测。
序号为16；算法名称为事故监测。
序号为17；算法名称为红外事故监测。
序号为18；算法名称为人员检测；类别为公共安全类。
序号为19；算法名称为红外人员检测。
序号为20；算法名称为游泳检测。
序号为21；算法名称为钓鱼检测。
序号为22；算法名称为人流量检测。
序号为23；算法名称为人群聚集检测。
序号为24；算法名称为人脸检测。
序号为25；算法名称为烟火检测；类别为综合治理类。
序号为26；算法名称为河道漂浮物检测。
序号为27；算法名称为垃圾检测。
序号为28；算法名称为工地安全帽检测。
序号为29；算法名称为违建检测。
序号为30；算法名称为船只检测。
序号为31；算法名称为牛羊检测。
表格17：
列包括：项目、内容。
项目为成立时间；内容为2020年8月4日。
项目为所在地；内容为浙江省衢州市。
项目为核心产品；内容为“综合飞一次”应用。
项目为技术特色；内容为无人机影像智能分析、智能飞行。
项目为落地规模；内容为浙江地区54台无人机机巢；79个应用场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业。
项目为竞争领域；内容为城市管理、基层治理无人机巡检。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.