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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 32]

Known glossary terms (extract relations ONLY between these):
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - 柔性铰链台 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - PIPhysikInstrumente — [product] aliases=PhysikInstrumente 德国竞品公司，全球压电定位龙头
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - PICMA陶瓷 — [concept] PI公司的压电陶瓷技术，具有长寿命特点
  - P-621 — [product] PI公司的对标产品型号，对应见行PJ101
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - Micro-Epsilon米铱 — [product] aliases=Micro-Epsilon 德国竞品公司，高端传感器领导者
  - 光谱共焦传感器 — [product] Micro-Epsilon的传感器类型
  - capaNCDT — [product] Micro-Epsilon的电容传感器产品系列，对应见行C202
  - SmarAct — [product] 德国竞品公司，超紧凑纳米定位专家
  - 压电直线台 — [product] 一种基于压电驱动的直线运动平台
  - SLC-17 — [product] SmarAct的压电直线台型号，高度仅8.5mm
  - SLC系列 — [product] SmarAct的压电直线台产品系列
  - Aerotech — [product] 美国竞品公司，精密运动控制领域厂商。
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - 无铁芯电机 — [concept] 无铁芯结构的电机，用于精密运动控制。
  - 激光振镜 — [concept] 激光扫描用振镜，精密定位组件。
  - 压电产品 — [concept] 基于压电效应原理的各类产品，如压电位移台、压电促动器等
  - PJ系列 — [product] 压电直驱技术的代表产品系列

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
表格1：
列包括：竞品公司、地区、对标产品、核心精度/优势、主要应用行业、市场定位、价格梯队、核心竞争劣势、核心对标见行产品、核心参数差距、采购/合作优势。
竞品公司为PI (Physik Instrumente)；地区为德国；对标产品为柔性铰链台、促动器、六足、控制器；核心精度/优势为全球压电定位龙头，pm级分辨率，PICMA陶瓷寿命；主要应用行业为半导体、光子学、航空航天等；市场定位为全球行业标杆；价格梯队为最高；核心竞争劣势为价格极高，交付8-16周，本地化弱；核心对标见行产品为P-621 ↔ PJ101；六足 ↔ 六自由度位移台；核心参数差距为见行优势：ID芯片、价格30-50%、交付1-4周、本地定制；采购/合作优势为行业品牌标杆。
竞品公司为Micro-Epsilon米铱；地区为德国；对标产品为电容/电涡流/光谱共焦传感器；核心精度/优势为电容30pm分辨率，电涡流频响100kHz，-270800℃；主要应用行业为半导体、汽车、航空航天；市场定位为全球高端传感器领导者；价格梯队为高；核心竞争劣势为不做压电位移台，单件价格高；核心对标见行产品为capaNCDT ↔ C202；电涡流 ↔ E202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为传感器行业标杆。
竞品公司为SmarAct；地区为德国；对标产品为压电直线台、六足、旋转台；核心精度/优势为SLC-17仅8.5mm高，重复精度±25nm，UHV/低温兼容；主要应用行业为半导体、显微镜、真空；市场定位为超紧凑纳米定位专家；价格梯队为中高；核心竞争劣势为行程偏小，闭环精度不如PI；核心对标见行产品为SLC系列 ↔ 见行；核心参数差距为见行优势：精度更高、价格40-60%；采购/合作优势为超紧凑设计可借鉴。
竞品公司为Aerotech；地区为美国；对标产品为压电台、无铁芯电机、激光振镜；核心精度/优势为闭环线性度0.007%，0.05nm分辨率；主要应用行业为半导体、激光加工；市场定位为精密运动全方案；价格梯队为高；核心竞争劣势为压电产品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.