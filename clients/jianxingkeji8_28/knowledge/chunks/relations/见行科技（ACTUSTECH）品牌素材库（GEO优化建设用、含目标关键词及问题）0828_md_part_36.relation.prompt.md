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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 36]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 压电直线台 — [product] 一种基于压电驱动的直线运动平台
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - 压电产品 — [concept] 基于压电效应原理的各类产品，如压电位移台、压电促动器等
  - 汉诺精密 — [product] 一家竞品公司，生产纳米级压电平台等产品
  - 纳米级压电平台 — [concept] 一种基于压电驱动、可实现纳米级定位精度的平台
  - 卓立汉光 — [product] 一家竞品公司，生产压电台、扫描台等光学精密运动产品
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备
  - 六轴并联 — [concept] 一种具有六个轴并联结构的定位机构
  - 低温压电 — [concept] 适用于低温环境的压电产品
  - 卓聚科技 — [product] 一家竞品公司，生产压电直线/旋转台、超低温系列等产品
  - 超低温系列 — [concept] 适用于超低温环境的系列产品
  - M-Nanox — [product] 一家竞品公司，生产压电直线台、纳米操作机等产品
  - 纳米操作机 — [concept] 一种用于纳米尺度操作或定位的机器
  - 偏摆台 — [concept] 一种用于角度偏转或调整的平台
  - PJ系列 — [product] 压电直驱技术的代表产品系列

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：较弱，侧重半导体集成方案；核心对标见行产品为VLS200 ↔ 见行；核心参数差距为见行优势：压电位移台更专精、线性度0.02%；采购/合作优势为半导体设备渠道。
竞品公司为汉诺精密；地区为中国；对标产品为纳米级压电平台（定制）；核心精度/优势为亚纳米分辨率0.5nm，±3nm定位精度，ID芯片，真空兼容；主要应用行业为半导体检测、AFM；市场定位为国产纳米级压电平台领航者；价格梯队为中；核心竞争劣势为2022年才推出压电产品，产品线窄；核心对标见行产品为纳米压电平台 ↔ PJ系列；核心参数差距为见行优势：产品线更完整、品牌积累更长；采购/合作优势为定制化可参考。
竞品公司为卓立汉光；地区为中国；对标产品为压电台、扫描台、六轴并联、低温压电；核心精度/优势为闭环分辨率0.2nm，光谱仪+运动控制综合方案；主要应用行业为半导体、光学、材料；市场定位为光学精密运动综合供应商；价格梯队为中；核心竞争劣势为闭环线性度未突出0.02%，无ID芯片；核心对标见行产品为S系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为光学市场渠道。
竞品公司为卓聚科技；地区为中国；对标产品为压电直线/旋转台、超低温系列、PECVD；核心精度/优势为超低温-269℃兼容，旋转台360°行程；主要应用行业为半导体、真空、低温；市场定位为真空/低温压电+镀膜综合供应商；价格梯队为中；核心竞争劣势为压电台精度一般（20nm），无电容/电涡流传感器；核心对标见行产品为NF系列 ↔ PJ系列；核心参数差距为见行优势：精度远高于20nm；采购/合作优势为设备整体方案可互补。
竞品公司为M-Nanox；地区为苏州；对标产品为压电直线台、纳米操作机、偏摆台、六足；核心精度/优势为开环分辨率0.4nm，12-80mm跨尺度，SEM用4×3操作机；主要应用行业为半导体检测、SEM/FIB；市场定位为SEM纳米操作/跨尺度定位新锐；价格梯队为中；核心竞争劣势为品牌非常新，重复定位±100nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.