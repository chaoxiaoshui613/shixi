You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 24]

Known glossary terms (reference these as subjects):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - TSI — [acronym] 汽轮机安全监控系统（Turbine Supervisory Instrumentation），用于实时监测汽轮机运行状态并保障安全。
  - 重复定位精度 — [concept] 多次向同一位置移动后实际位置的一致程度，常用3σ或±值表示，是衡量运动台性能的关键指标。
  - 光栅传感器 — [concept] 利用光栅衍射或莫尔条纹原理测量位移的精密传感器，常用于高端装备的闭环位置反馈。
  - 旋转台 — [concept] 提供精密旋转运动的定位平台，通常与直线位移台组合使用。
  - 定位精度 — [concept] 运动平台实际到达位置与目标位置之间的偏差程度，是精密定位设备的重要性能指标。
  - LAMOST — [concept] 大天区面积多目标光纤光谱望远镜，又称郭守敬望远镜，是我国自主研制的大型天文观测设备。
  - 3σ — [concept] 三倍标准差，用于衡量测量或定位数据的统计集中程度，精密行业中常以±3σ作为重复精度的置信范围。
  - 卡脖子 — [jargon] 指关键技术或设备受制于人、被外部封锁的困境，常用于描述技术自主可控问题。
  - 首台（套） — [concept] 指国内首次研制、具有重大技术突破的重大技术装备，可获国家政策支持。
  - 光刻对准 — [concept] 半导体制造中使掩模与晶圆上图案精确对准的工艺步骤，对定位精度要求极高。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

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

Extract fact cards. Return ONLY valid JSON per the schema.