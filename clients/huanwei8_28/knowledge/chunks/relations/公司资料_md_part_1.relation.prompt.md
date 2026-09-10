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

Document: 公司资料.md [part 1]

Known glossary terms (extract relations ONLY between these):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 安徽环城科技有限公司 — [product] aliases=HuanchengTechnology,环城科技 公司全称，专注于城乡人居环境治理的大数据应用服务商
  - 城乡人居环境治理 — [concept] 公司业务领域，指对城乡人居环境进行综合管理
  - 大数据应用服务商 — [concept] 公司定位，指提供大数据应用服务的供应商
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指物物相连的互联网
  - 机器学习 — [concept] 技术领域，指让计算机自动学习的技术
  - 云计算 — [concept] 技术领域，指通过网络提供计算服务
  - 行为AI — [concept] 技术领域，指分析人类行为的人工智能
  - 城市管家 — [product] 产品/服务，指城市综合管理解决方案
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 垃圾收转运 — [concept] 业务领域，指垃圾收集和转运
  - 垃圾转运 — [concept] aliases=垃圾运输 业务领域，指垃圾转运环节
  - 农环农厕管理 — [concept] 业务领域，指农村环境和农厕管理
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象
  - 算法模型 — [concept] 基于环卫作业场景建立的算法模型。

---BEGIN DOCUMENT---
# 安徽环城科技有限公司 — 官网企业资料
> 数据来源：http://www.cnhctek.com（2026-08-28 采集）
## 企业概况
企业概况 Huancheng Technology 安徽环城科技有限公司 环城科技是一家专注于城乡人居环境治理的大数据应用服务商。公司一直致力于城乡人居环境综合管理场景，建立算法模型，深度融合人工智能、物联网、机器学习、云计算、行为AI 等多维技术矩阵，实现城乡人居环境管理数据应用覆盖，包含城市管家、道路保洁、垃圾收转运、垃圾转运、农环农厕管理等。
## 企业文化
企业文化 数据部名师培训
## 联系我们
联系我们 HOTLINE 400-6060-729（转3号线） E-mail jinbuzhang@cnhctek.com PHONE NUMBER 13355517987 (金部长) ADRESS 合肥高新区创新产业园G4幢C座
## 网站首页
降本增效CCS 方案与资料库 欢迎访问环城科技资源中心。在这里，您可以直接在线查阅我们的核心落地方案、系统操作演示，以及来自一线环卫管理的实操经验。我们拒绝空洞的理论，只提供能帮您省钱、提效的实用工具。 1. 《环卫企业“零投资”降本方案》 内容简介： 详细拆解清扫保洁与垃圾清运业务中人员、车辆、油耗的核心成本项，并为您算清“效益分享”模式下，企业如何在不花一分钱硬件投入的情况下，实现利润增长。没有生涩难懂的技术词汇，全是一线能用得上的算账逻辑。 👉 [点击在线阅读完整方案] 📥 [获取 PDF 打印版] 2. “环卫超脑”系统实操与产品手册 内容简介： 告别枯燥的说明书！通过直观的图文和视频，带您了解“环卫超脑”后台到底长什么样。看看我们的系统是如何精确定位每一辆车、监控每一滴油、核实每一位保洁员出勤情况的。 ▶️ [观看系统后台操作演示视频] 📖 [在线查看图文版产品手册] 👷‍♂️ 3. 一线数字化实操指南与前沿动态 内容简介： 专为基层车队长、调度员以及一线管理者准备的“大白话”操作指南。在这里，您不仅能看到行业最新的数字化趋势，还能看到一线环卫工人与管理者是如何利用工具改变传统作业模式的真实故事。 🌐 [浏览行业动态与一线故事]
## 加入我们
招聘信息 收藏本站网站地图会员注册 触屏版 浏览手机站
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.