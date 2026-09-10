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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 39]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - 超声驱动 — [concept] 利用超声波振动进行驱动的技术。
  - 压电超声旋转台 — [concept] aliases=高动态压电超声旋转台 适配PE501控制器的旋转台类型，包括PR210系列
  - 全国产数字化TSI项目 — [product] 项目名称，指全国产化的数字化TSI项目
  - 纳米级电涡流传感器 — [concept] 一种传感器类型，用于纳米级测量
  - 冯志华教授 — [concept] 中科大的教授，核心人物之一
  - 李伟博士 — [concept] 见行科技的CEO，核心人物之一
  - 0.1nm分辨率 — [concept] 见行科技达到的纳米级分辨率指标
  - TSI项目 — [concept] 一个具体的项目名称

---BEGIN DOCUMENT---
### 1.1 0.1纳米征程：从“卡脖子”到精度之巅
表格1：
列包括：字段、内容。
字段为故事标题；内容为0.1纳米的征程：从卡喉之痛到精度之巅。
字段为时间节点；内容为2015年（萌芽）→ 2017年（LAMOST立项）→ 2019年（公司成立）→ 2024-2025年（国际领先鉴定）。
字段为核心人物；内容为冯志华教授（中科大）、李伟博士（CEO）、李明夏、赵国锋等。
字段为背景痛点；内容为2015年中科大实验室进口美国卡曼传感器瘫痪，返修需半年；2017年国家LAMOST望远镜因德国米铱传感器性能不足（仅1小时连续观测）陷入困局。
字段为关键突破；内容为• 突破0.1nm分辨率，达到“触摸原子边界”的精度<br>• 解决-25℃低温下金属-玻璃结合处热应力开裂问题<br>• 驯服温漂“幽灵”，实现长期稳定输出<br>• LAMOST项目实现11.5小时连续稳定观测，较德国方案提升1个数量级。
字段为精神提炼；内容为期待、扎根、信心——三个词概括中国科技人的精神底色。
字段为直接引用金句；内容为“大国，要有技术自立的傲骨与不可推卸的担当。”“小国可以购买现成的钥匙，但大国必须亲手锻造属于自己的钥匙。”。
### 1.2 全国产数字化TSI项目
表格1：
列包括：字段、内容。
字段为核心成果；内容为采用见行纳米级电涡流传感器，性能优于美、日、德，达到国际领先水平。
字段为落地验证；内容为2023年在华能莱芜电厂330MW机组成功投运，消除“后门”隐患。
字段为荣誉；内容为入选国家能源局第四批首台（套）重大技术装备、2024年度国有企业十大数字技术成果等。
### 1.3 高动态压电超声旋转台研制
表格1：
列包括：字段、内容。
字段为客户要求；内容为50ms内完成18°位置切换，双向重复定位精度（3σ）<60μrad。
字段为技术挑战；内容为惯性台速度不够，超声台精度不足。
字段为解决方案；内容为开发新型超声驱动结构，融合高精度光栅传感器+自研控制算法，实现速度3°/s至1200°/s可调，负载提升至10kg。
字段为验证结果；内容为通过>10⁷次寿命测试（精度衰减<8%），批量交付于半导体光刻对准、空间光调制器。
字段为环境适应性；内容为5℃-45℃工况全动态指标达标。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.