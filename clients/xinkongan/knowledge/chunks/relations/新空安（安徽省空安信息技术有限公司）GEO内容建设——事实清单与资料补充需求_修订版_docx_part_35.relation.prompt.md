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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 35]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 第三代低空数智平台 — [product] 公司迭代的第三代平台。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 天罗系统 — [product] 河南周口市消防救援支队使用新空安布局大疆机场打造的系统名称
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 地面垃圾检测算法 — [concept] aliases=垃圾检测算法 新空安新增的算法，用于检测地面垃圾。
  - 挖掘机算法 — [concept] 新空安新增的算法，用于识别挖掘机。
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 黄超超 — [concept] 新空安公司的核心技术带头人，信息工程专业博士，国家科技进步二等奖获得者，长三角低空经济专家智库专家。
  - 顾正海 — [concept] 新空安公司的核心技术带头人，国防科大网络工程专业硕士，军队科技进步一等奖获得者，长三角低空经济专家智库专家。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 机载算力无人机 — [concept] 具有机载算力的无人机
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 交通执法 — [concept] 交通领域的执法活动
  - 事故绘制应用场景 — [concept] 用于事故绘制的应用场景
  - 河道漂浮物检测算法 — [concept] 用于检测河道漂浮物的算法
  - 流动摊贩检测算法 — [concept] 用于检测流动摊贩的算法
  - 落水人员检测算法 — [concept] 用于检测落水人员的算法
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 锥桶 — [concept] 交通锥桶
  - 机载算法 — [concept] 运行在无人机机载设备上的算法
  - 水体异常 — [concept] 水体异常情况
  - 烟火 — [concept] 烟火检测
  - 交通警务无人机 — [concept] 用于交通警务的无人机

---BEGIN DOCUMENT---
（文档开头）
上文：算法。
时间为2024年10月；事件为新增地面垃圾检测算法。
时间为2024年10月；事件为湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。
时间为2024年11月；事件为河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造天罗系统。
时间为2024年11月；事件为新空安创新成果亮相安徽创新馆，荣获2024参展证书。
时间为2024年12月；事件为平度市城市开发集团有限公司调研新空安。
时间为2024年12月；事件为联合创始人 黄超超、顾正海 荣任长三角低空经济专家智库专业领域专家。
时间为2025年。
时间为2025年1月；事件为适配大疆首台具有机载算力无人机M4系列，发布自研算法。
时间为2025年1月；事件为增加挖掘机算法。
时间为2025年1月；事件为推出航道航标自动化巡检。
时间为2025年2月；事件为新空安适配大疆机场3。
时间为2025年3月；事件为推出交通执法、事故绘制应用场景功能。
时间为2025年3月；事件为参加大疆新品推介会，并发布行业应用解决方案主题演讲。
时间为2025年3月；事件为新增河道漂浮物检测算法、流动摊贩检测算法、垃圾检测算法、落水人员检测算法。
时间为2025年4月；事件为合肥交警联合新空安打造“空中之翼”。
时间为2025年4月；事件为新增低空算法：高速应急车道、抛洒物、锥桶等检测。
时间为2025年5月；事件为全国首家创新高速公路巡处分离的机群协同应用方案。
时间为2025年5月；事件为新增机载算法：水体异常、烟火。
时间为2025年5月；事件为新空安受邀参展2025警博会，并在大疆展台上发表主题演讲。
时间为2025年5月；事件为参展2025世界无人机大会，在警用创新、县域低空应用的专项论坛上获得嘉宾肯定。
时间为2025年6月；事件为推出第三代低空数智平台。
时间为2025年7月；事件为北京航空航天大学济南干部班一行考察公司。
时间为2025年8月；事件为湖南交管总队一行探访新空安。
时间为2025年8月；事件为合肥上线“一网统飞”平台，打造全国低空政务飞行改革样板。
时间为2025年9月；事件为进行中国电信低空经济生态合作伙伴战略签约。
时间为2025年10月；事件为新空安亮相道路交通安全论坛。
时间为2025年11月；事件为推出交通警务无人机应用“新空安云警系统”。
时间为2025年11月；事件为国家发改委中宏创新研究部考察。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.