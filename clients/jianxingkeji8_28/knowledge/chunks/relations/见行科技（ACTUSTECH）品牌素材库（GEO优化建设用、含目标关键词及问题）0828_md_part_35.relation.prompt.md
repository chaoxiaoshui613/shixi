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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 35]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 六自由度位移台 — [product] aliases=六自由度定位台 一种具有六个自由度运动能力的定位平台
  - 阿米精控 — [product] 中国竞品公司，皮米级电容传感器新锐。
  - 主轴误差分析仪 — [concept] 分析主轴回转误差的仪器。
  - 赛米精密 — [product] 一家竞品公司，生产六自由度定位台等精密定位产品
  - 三英精控 — [product] 一家竞品公司，生产纳米定位台、电容传感器等超精密运动控制产品
  - 纳米定位台 — [concept] 一种能够实现纳米级定位精度的定位平台
  - 偏摆镜 — [concept] 一种用于光束偏转或角度调整的镜片装置
  - 气浮平台 — [concept] 一种利用气体悬浮原理实现高精度运动或隔振的平台
  - 隐冠半导体 — [product] 一家竞品公司，生产精密运动台、压电产品等半导体装备精密运动系统
  - 精密运动台 — [concept] 一种用于精密定位和运动控制的平台设备
  - 压电产品 — [concept] 基于压电效应原理的各类产品，如压电位移台、压电促动器等
  - 特种电机 — [concept] 具有特殊性能或用途的电机
  - PJ系列 — [product] 压电直驱技术的代表产品系列

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
竞品公司为阿米精控；地区为中国；对标产品为电容传感器、主轴误差分析仪；核心精度/优势为分辨率0.02nm，线性度0.015%，带宽2kHz；主要应用行业为压电微位移、电子显微镜；市场定位为皮米级电容传感器国产新锐；价格梯队为中高；核心竞争劣势为仅传感器无位移台，产品线极窄；核心对标见行产品为PC06 ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为可作传感器供应商。
竞品公司为赛米精密；地区为中国；对标产品为六自由度定位台；核心精度/优势为设计分辨率2.5nm，250kg大负载，行程100mm/60°；主要应用行业为半导体、精密光学；市场定位为六自由度大负载定位平台；价格梯队为中；核心竞争劣势为分辨率2.5nm较粗糙，品牌知名度低；核心对标见行产品为SH-660 ↔ 见行无六足；核心参数差距为见行优势：纳米级精度远超2.5nm；采购/合作优势为六足大负载可互补。
竞品公司为三英精控；地区为中国；对标产品为纳米定位台、电容传感器、偏摆镜、气浮平台；核心精度/优势为国家级专精特新小巨人，闭环分辨率0.1nm，自研电容传感器；主要应用行业为半导体、大科学装置；市场定位为国产超精密运动控制标杆；价格梯队为中；核心竞争劣势为闭环线性度未公开0.02%级别，无ID芯片；核心对标见行产品为NS系列 ↔ 见行；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为国家标准制定者。
竞品公司为隐冠半导体；地区为中国；对标产品为精密运动台、压电产品、特种电机；核心精度/优势为国家级专精特新小巨人，400+人，专利400+；主要应用行业为半导体装备；市场定位为半导体装备精密运动系统核心供应商；价格梯队为中高；核心竞争劣势为压电产品线较弱，侧重半导体集成方案；核心对标见行产品为VLS200 ↔ 见行；核心参数差距为见行优势：压电位移台更专精、线性度0.02%；采购/合作优势为半导体设备渠道。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.