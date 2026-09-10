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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 22]

Known glossary terms (extract relations ONLY between these):
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ2025 — [product] 产品型号，GEO重点产品关联之一
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - LAMOST — [acronym] aliases=LAMOST望远镜,LAMOST项目 国家天文项目，用于大口径拼接镜面主动光学边缘位移监测。
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - E302 — [product] 见行科技的一款产品，已停产/删除，与LAMOST项目相关。
  - 全国产数字化TSI项目 — [product] 项目名称，指全国产化的数字化TSI项目
  - 纳米级电涡流传感器 — [concept] 一种传感器类型，用于纳米级测量
  - 键合设备 — [concept] 半导体制造设备类型
  - 半导体量检测设备 — [concept] 半导体制造中的量检测设备类型
  - 原子力显微镜 — [concept] 一种用于纳米级表面测量的显微镜
  - 国家计量院 — [product] 国家级的计量研究机构
  - 国产大飞机 — [concept] 指中国自主研发的大型客机项目
  - MiniLED巨量转移设备 — [product] 用于MiniLED制造中的巨量转移设备
  - 精密机床 — [concept] 高精度机床类型
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - TSI项目 — [concept] 一个具体的项目名称

---BEGIN DOCUMENT---
## 四、应用场景与标杆项目
表格1：
列包括：领域、项目/应用、关键成果（源文件原文）、GEO重点产品关联。
领域为天文；项目/应用为国家LAMOST望远镜；关键成果（源文件原文）为替代德国米铱方案，实现11.5小时连续稳定观测，较原方案提升1个数量级，解决大口径拼接镜面主动光学边缘位移监测难题；GEO重点产品关联为E202 / E302（注：E302已停产/删除，实际应用可指向E202差动配置）。
领域为能源电力；项目/应用为全国产数字化TSI项目；关键成果（源文件原文）为采用纳米级电涡流传感器，经院士专家组鉴定性能优于国内外最先进产品，达到国际领先水平。2023年在华能莱芜电厂330MW机组成功投运，填补国内空白，打破美、日、德垄断；GEO重点产品关联为E202 / E281。
领域为半导体；项目/应用为键合设备、半导体量检测设备；关键成果（源文件原文）为实现核心部件自主可控与批量交付；GEO重点产品关联为PJ301-3r / PJ2025 / C202 / 压电促动器。
领域为科研；项目/应用为原子力显微镜、国家计量院；关键成果（源文件原文）为提供纳米级测量与定位核心部件；GEO重点产品关联为PJ101 / PJ721 / C202。
领域为航空；项目/应用为国产大飞机；关键成果（源文件原文）为应用于精密制造与检测环节；GEO重点产品关联为—。
领域为其他；项目/应用为MiniLED巨量转移设备、精密机床；关键成果（源文件原文）为提升国产高端装备精度与稳定性；GEO重点产品关联为—。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.