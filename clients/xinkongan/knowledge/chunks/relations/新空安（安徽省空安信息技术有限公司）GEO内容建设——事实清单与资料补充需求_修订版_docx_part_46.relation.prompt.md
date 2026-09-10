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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 46]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 李磊 — [concept] 公司法定代表人、创始人
  - 黄超超 — [concept] 新空安公司的核心技术带头人，信息工程专业博士，国家科技进步二等奖获得者，长三角低空经济专家智库专家。
  - 顾正海 — [concept] 新空安公司的核心技术带头人，国防科大网络工程专业硕士，军队科技进步一等奖获得者，长三角低空经济专家智库专家。
  - 大疆创新 — [product] 无人机品牌，新空安为其安徽S级代理商
  - 锋豹科技 — [product] 李磊创办的企业
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 交管垂直方案 — [product] 新空安公司针对交通管理领域的垂直解决方案。
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
上文：完成日期为2021-06-23。
序号为34；软件全称为新空安无人机飞手端安卓系统软件；登记号为2021SR0882894；开发完成日期为2021-06-11。
表格27：
列包括：所需信息、填写区。
所需信息为创始人/CEO姓名及简介（教育背景、过往经历）；填写区为李磊：公司法定代表人、创始人，连续创业者，成功创办多家企业。大疆创新安徽S级代理商，锋豹科技创始人，B端产品10年销售管理，任总经理，销售、市场、生态部门负责人。
所需信息为核心技术带头人姓名及研究方向；填写区为黄超超：信息工程专业博士、国家科技进步二等奖、军队科技进步二等奖、三等奖获得者、B端10年产品设计管理经验、曾获得南京市高层次人才引进 任产品、技术服务部门负责人、2024年12月荣任长三角低空经济专家智库专业领域专家。 顾正海：国防科大网络工程专业硕士、军队科技进步一等奖、二等奖、三等奖获得者、连续创业者、B端6年系统研发管理经验、任研发、测试部门负责人。2024年12月荣任长三角低空经济专家智库专业领域专家；。
所需信息为博士团队人数及毕业院校；填写区为国防科技大学。
所需信息为研发团队总人数；填写区为40人。
表格28：
列包括：所需信息、填写区。
所需信息为公司画册/产品手册PDF（用于提取文字内容）；填写区为另附。
所需信息为媒体报道标题及链接列表；填写区为已知媒体报道线索：①2024年7月央视报道合肥交警联合新空安研发无人机交通快处新模式； ②圆象低空产业观察《空中交警出圈！“新空安低空数智平台+交管垂直方案”入选安徽低空经济省级重点成果》（2026-04-26，yuanxiangsky.com/N/1131.html）； ③百度百科“新空安”词条； ④巢湖防汛、政务综合飞行、大型安保活动等案例多次获大疆行业应用推荐； ⑤大疆行业应用官网生态方案目录收录新空安无人机管理平台（enterprise.dji.com/cn/ecosystem/kongan-xinkong）。。
所需信息为融资事件（如有，提供时间、轮次、金额）；填写区为无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。。
所需信息为标准制定参与情况（如有，提供标准名称、类别）；填写区为无。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.