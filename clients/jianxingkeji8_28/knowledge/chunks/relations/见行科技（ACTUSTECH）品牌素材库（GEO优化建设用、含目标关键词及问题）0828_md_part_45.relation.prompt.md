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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 45]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 压电叠堆直驱 — [concept] aliases=压电直驱 采用压电叠堆直接驱动的技术
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 忒修斯之船 — [concept] 一个哲学隐喻，用于比喻公司通过不断替换部件实现整体更新。
  - 敏捷协作实验 — [concept] 一项关于审批流程优化的实验名称
  - 审批权下放 — [concept] 将审批权限下放到更低层级的管理概念
  - 质量管理七大原则 — [concept] 质量管理体系中的七项基本原则
  - ERP — [acronym] aliases=企业资源计划 企业资源计划系统
  - PLM — [acronym] aliases=产品生命周期管理 产品生命周期管理
  - MES — [acronym] aliases=制造执行系统 制造执行系统
  - 准静态驱动 — [concept] 一种压电驱动技术路径
  - PJ系列 — [product] 压电直驱技术的代表产品系列
  - 谐振式驱动 — [concept] 一种驱动技术路径，利用谐振原理驱动电机运转
  - 高频正弦波 — [concept] 用于激发定子振动的高频正弦波形信号
  - 微弧度级 — [concept] 描述分辨率达到微弧度级别的精度指标
  - PR210 — [product] 见行科技的一款代表产品型号
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性
  - 探头线圈电阻值 — [concept] 电涡流传感器中探头线圈的电阻参数
  - 低温漂运放 — [concept] 具有低温漂特性的运算放大器
  - 温补晶振 — [concept] 具有温度补偿功能的晶体振荡器
  - 液氧泵 — [concept] 用于输送液氧的泵类设备，此处作为极端应用案例
  - 压电驱动技术 — [concept] 利用压电效应进行驱动的技术
  - 晶圆对准模组 — [concept] 用于晶圆对准的模组设备
  - 客户回声壁 — [concept] 指收集客户批评意见的机制或案例
  - TSI项目 — [concept] 一个具体的项目名称
  - 移相器 — [concept] 一种电子器件，用于调整信号相位
  - ERP精细化 — [concept] 对企业资源计划系统进行精细化管理
  - 双面人生系列 — [concept] 团队故事素材系列名称
  - 深夜实验室 — [concept] 团队故事素材，指深夜在实验室工作的场景
  - 师徒传承 — [concept] 团队故事中关于师徒关系的传承主题
  - 行政服务数字化 — [concept] 将行政服务进行数字化改造
  - 技术销售工具包 — [concept] 为技术销售提供的工具集合
  - 官网:www.actustech.com — [contact] aliases=官网 公开联系方式：官网=www.actustech.com

---BEGIN DOCUMENT---
### 5.1 压电驱动三种技术路径对比
表格1：
列包括：技术路径、原理、分辨率、行程、速度、代表产品。
技术路径为压电直驱；原理为压电叠堆直接或经柔性铰链推动；分辨率为纳米级；行程为十至百微米；速度为毫秒级响应；代表产品为PJ系列、PZ系列。
技术路径为准静态驱动；原理为尺蠖/惯性，摩擦耦合积累；分辨率为亚纳米至纳米；行程为毫米至厘米级；速度为数mm/s；代表产品为PL200-6、PL121。
技术路径为谐振式驱动；原理为高频正弦波激发定子振动；分辨率为微弧度级；行程为连续旋转；速度为数百°/s；代表产品为PR210。
### 5.2 电涡流传感器“低温漂”技术原理
- 核心原理：利用探头线圈电阻值（R）与温度（T）的强相关性，实时监测R值反演温度变化，对原始测量信号（基于电感L）进行动态补偿。 - 电路优化：精选低温漂运放、温补晶振，优化滤波与信号处理。 - 制造保障：精密绕线、特殊封装、环境控制。 - 液氧泵极端案例：20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。
## 六、可用于GEO内容生成的关键素材索引
表格1：
列包括：内容类型、推荐素材、应用场景。
内容类型为品牌精神与创业故事；推荐素材为0.1纳米征程、忒修斯之船、LAMOST项目；应用场景为公司介绍、品牌宣传、融资新闻。
内容类型为技术深度文章；推荐素材为电涡流低温漂原理、尺蠖电机工程难题、压电驱动技术路径分析、液氧泵传感器；应用场景为技术博客、白皮书、知乎回答。
内容类型为客户案例；推荐素材为晶圆对准模组价值提升、客户回声壁（三个批评案例）、TSI项目、移相器；应用场景为官网案例、销售资料、招投标。
内容类型为管理文化；推荐素材为敏捷协作实验、审批权下放、质量管理七大原则、ERP精细化；应用场景为招聘宣传、企业文化展示、管理分享。
内容类型为团队故事；推荐素材为双面人生系列、深夜实验室、师徒传承（李浩宇）；应用场景为招聘文案、文化墙、员工手册。
内容类型为数字化转型；推荐素材为PLM/ERP/MES建设、行政服务数字化；应用场景为政府申报、投资方尽调、行业会议。
内容类型为一线声音；推荐素材为销售“四问法”、技术销售工具包、客户回声壁改进措施；应用场景为内部培训、销售赋能材料。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.