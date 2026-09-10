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

Document: 环卫超脑V1.4.txt

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指物物相连的互联网
  - 行为AI — [concept] 技术领域，指分析人类行为的人工智能
  - 垃圾转运 — [concept] aliases=垃圾运输 业务领域，指垃圾转运环节
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 传感器 — [concept] 用于检测的装置，此处指垃圾桶上的传感器。
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 作业质量 — [concept] 作业质量的监控指标
  - 轨迹 — [concept] 指车辆行驶的轨迹。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象
  - 中国智慧环卫 — [concept] 中国环卫行业向智能化发展的概念或领域。
  - 中科院 — [jargon] 中国科学院，参与环卫超脑研发的机构。
  - 中科大 — [jargon] 中国科学技术大学，参与环卫超脑研发的机构。
  - 安大 — [jargon] 安徽大学，参与环卫超脑研发的机构。
  - 上海交大 — [jargon] 上海交通大学，参与环卫超脑研发的机构。
  - 算法模型 — [concept] 基于环卫作业场景建立的算法模型。
  - 环卫监管 — [concept] 对环卫作业进行监督管理的概念。
  - 路面清扫 — [concept] 对路面进行清扫的作业类型。
  - 洒水作业 — [concept] 对路面进行洒水的作业类型。
  - 生活垃圾分类 — [concept] 对生活垃圾进行分类的概念。
  - 分类运输 — [concept] 对垃圾分类后进行运输的作业。
  - 分类处理 — [concept] 对垃圾分类后进行处理的作业。
  - 垃圾减量化 — [concept] 减少垃圾产生量的概念。
  - 资源化 — [concept] 将垃圾转化为资源的概念。
  - 无害化 — [concept] 对垃圾进行无害处理的概念。
  - 超级AI算法 — [concept] 环卫超脑使用的先进AI算法。
  - 空间信息 — [concept] 与空间位置相关的信息技术。
  - 云存储 — [concept] 基于云的数据存储技术。
  - 图像识别 — [concept] 识别图像内容的技术。

---BEGIN DOCUMENT---
# 环卫超脑V1.4
人工智能将为环卫带来什么？垃圾正在不断侵蚀人类的生存空间。中国年产生活垃圾2.6亿吨，造成损失超500亿，中国环卫产业升级迫在眉睫。随着中国经济不断高速发展，城市消费日益活跃，城市环境压力与日俱增，环卫工作面临巨大挑战。每一个清晨、每一个角落、每一份付出、每一次坚持，都蕴藏着环卫人的信念与执着，中国环卫正向现代化不断迈进，环卫超导走在中国智慧环卫的前端与环卫产业。一同感知人工智能的力量环卫超脑。中国智慧环卫人工智能引领者会同中科院、中科大、安大、上海交大等互联网大数据AI超脑专家，基于城市各种环卫作业场景建立算法模型，运用人工智能尖端技术，极大提升环卫监管的准确性、高效性，大幅降低环卫智慧化成本。让各地环卫监管全面升级成为可能。城市环卫管理更智慧、更简单，环卫超脑及时掌握环卫工人作业情况，实时核查路面清扫、洒水作业质量。居民可以通过环卫超脑提交环卫问题，还可以为环卫工评分点赞。环卫超脑生成5星排名，奖励优秀环卫工人环卫超脑。江浙区生活垃圾分类数据与垃圾运输进行算法同步，实现垃圾转运、分类运输、分类处理，推动落实垃圾减量化、资源化、无害化。环卫超脑运用超级AI算法，垃圾桶不装传感器，人工智能学习3周即可实时掌握全域垃圾桶收运状态。环卫超脑打造人工智能、空间信息、物联网、云存储、图像识别、行为AI等多维技术矩阵，精确识别垃圾混装、跨区作业、偷拉偷盗、低效务工、沿途漏洒等各种违规作业情况。在环卫超脑AI协助下，环卫管理可以做到更多，不用执法，累死累活并行，处理事故更快不用亡羊补牢，事前预警始终快人一步更好不用。人工查轨迹，自动证据链报告更贴心更省，不用高投入，低成本，见效快，政府更省钱，科技赋能，助力环卫产业提速增效，智能高效、精准务实，这就是未来的中国智慧环卫，环卫超脑，中国智慧环卫人工智能引领者。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.