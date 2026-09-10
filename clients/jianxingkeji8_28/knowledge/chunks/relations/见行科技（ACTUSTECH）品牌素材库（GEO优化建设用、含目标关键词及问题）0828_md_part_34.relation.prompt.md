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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 34]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - TSI — [acronym] 电涡流位移传感器应用场景相关的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 哈尔滨芯明天 — [product] 中国竞品公司，国产压电纳米定位龙头。
  - 无锡厚德 — [product] 中国竞品公司，旋转机械监测厂商。
  - 天津善测 — [product] 中国竞品公司，高端装备在线监测厂商。
  - 多场低温科技 — [product] 中国竞品公司，极端环境纳米运动控制方案商。
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - TSI仪表 — [concept] 汽轮机监测仪表，用于旋转机械。
  - 叶尖间隙系统 — [concept] 测量叶片尖端间隙的系统。
  - 低温压电 — [concept] 适用于低温环境的压电产品
  - PJ系列 — [product] 压电直驱技术的代表产品系列

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：偏重显微镜；核心对标见行产品为SP系列 ↔ PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
竞品公司为哈尔滨芯明天；地区为中国；对标产品为单/多轴压电台、促动器、控制器；核心精度/优势为国产先行者，闭环线性度0.05%FS，可定制低温/真空；主要应用行业为半导体、显微镜；市场定位为国产压电纳米定位龙头；价格梯队为中；核心竞争劣势为线性度0.05%不如见行，无电容/电涡流传感器；核心对标见行产品为XP-630 ↔ PJ101；核心参数差距为见行优势：线性度0.02%更优、电容传感器、ID芯片；采购/合作优势为国产先行者品牌。
竞品公司为无锡厚德；地区为中国；对标产品为振动/位移变送器、TSI仪表；核心精度/优势为工业级可靠性，4-20mA输出；主要应用行业为电力、石化、汽轮机；市场定位为旋转机械监测；价格梯队为低；核心竞争劣势为非压电纳米定位领域，精度为工业级；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，非直接竞品；采购/合作优势为可互补合作。
竞品公司为天津善测；地区为中国；对标产品为电容/电涡流传感器、叶尖间隙系统；核心精度/优势为亚纳米级，高温电容，与天大实验室合作；主要应用行业为航空航天、电力；市场定位为高端装备在线监测；价格梯队为中；核心竞争劣势为不做压电位移台，未形成闭环控制；核心对标见行产品为nanoCDMS ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为航空航天客户资源。
竞品公司为多场低温科技；地区为中国；对标产品为低温压电旋转/扫描/线性台；核心精度/优势为30mK超低温，UHV兼容，35T强磁场；主要应用行业为量子计算、低温物理；市场定位为极端环境纳米运动控制唯一国产方案；价格梯队为中高；核心竞争劣势为常温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.