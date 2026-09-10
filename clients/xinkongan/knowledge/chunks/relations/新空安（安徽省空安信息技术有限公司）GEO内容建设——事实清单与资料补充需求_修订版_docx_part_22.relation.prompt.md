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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 22]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 中汇通航 — [product] aliases=杭州中汇通航航空科技有限公司 竞品之一，侧重警用无人机管控与防御反制集成
  - 李磊 — [concept] 公司法定代表人、创始人
  - 黄超超 — [concept] 新空安公司的核心技术带头人，信息工程专业博士，国家科技进步二等奖获得者，长三角低空经济专家智库专家。
  - 顾正海 — [concept] 新空安公司的核心技术带头人，国防科大网络工程专业硕士，军队科技进步一等奖获得者，长三角低空经济专家智库专家。
  - 大疆创新 — [product] 无人机品牌，新空安为其安徽S级代理商
  - 锋豹科技 — [product] 李磊创办的企业
  - 东南飞视 — [product] 竞品之一，侧重城市管理、基层治理巡检
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制
  - 山东博远 — [product] aliases=博远 竞品之一，有“一网统飞”数字监管平台
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 基于无人机的高速公路智能巡检及异常状态处理方法 — [concept] 一项发明专利，涉及无人机高速公路巡检
  - 一种基于无人机协同交通安全智能化引导方法 — [concept] 一项发明专利，涉及无人机协同交通安全引导
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
（文档开头）
上文：客户端综合管理系统软件 2021SR0938971 2021-06-23 34 新空安无人机飞手端安卓系统软件 2021SR0882894 2021-06-11
*如有发明专利、实用新型专利或商标注册，也请提供类似格式的文字清单。*【已查询补充】发明专利：已申请10项（4项已授权）——已授权：
①基于无人机机巢的路段违停车辆智能取证方法及系统（2024-10-11授权）；
②基于巡逻需求的无人机高速公路智能巡检方法及系统（2025-11-07授权）；
③基于无人机机巢的高速交通事故现场处理方法及系统（2026-07-17授权）；
④基于无人机的高速公路智能巡检及异常状态处理方法（2026-07-17授权）。
实质审查/公布中：一种基于无人机协同交通安全智能化引导方法、
一种无人机智能拍摄巡查方法、
基于无人机机巢的无人机高速公路巡检时的车辆测速方法等。
商标：“新空安”已在09、11、12、35、38、42类注册。
**五、团队背景文字信息（★）**
表格：所需信息 填写区 创始人/CEO姓名及简介（教育背景、过往经历） 李磊：公司法定代表人、创始人，连续创业者，成功创办多家企业。大疆创新安徽S级代理商，锋豹科技创始人，B端产品10年销售管理，任总经理，销售、市场、生态部门负责人 核心技术带头人姓名及研究方向 黄超超：信息工程专业博士、国家科技进步二等奖、军队科技进步二等奖、三等奖获得者、B端10年产品设计管理经验、曾获得南京市高层次人才引进 任产品、技术服务部门负责人、2024年12月荣任长三角低空经济专家智库专业领域专家。 顾正海：国防科大网络工程专业硕士、军队科技进步一等奖、二等奖、三等奖获得者、连续创业者、B端6年系统研发管理经验、任研发、测试部门负责人。2024年12月荣任长三角低空经济专家智库专业领域专家； 博士团队人数及毕业院校 国防科技大学 研发团队总人数 40人
**六、竞品对比素材（★）**
5家竞品（东南飞视、风筝线、靖安、博远、中汇通航）：
• 竞品尚未覆盖的场景或功能短板
• 对东南飞视：东南飞视侧重城市管理、基层治理巡检（浙江54台机巢、79个场景）；新空安优势在于警政融合全场景覆盖（公安+交管+政务一网统飞）、全栈自研算法与算法自进化平台、大疆生态深度适配。
• 对风筝线（大翼航空）：风筝线强在低空监视与侦测反制多源硬件融合；新空安强在行业应用平台层（接处警、巡检、交管执法闭环）与60+场景化解决方案。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.