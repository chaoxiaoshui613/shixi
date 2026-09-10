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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 33]

Known glossary terms (extract relations ONLY between these):
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 开环分辨率 — [concept] 开环控制下的最小分辨能力
  - 数字控制 — [concept] 控制器支持的一种工作模式，采用数字信号
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - Newport — [product] 美国竞品公司，光学综合供应商。
  - piezosystemjena — [product] 德国竞品公司，中高端OEM定制厂商。
  - nPoint — [product] 美国竞品公司，高端纳米定位专家。
  - Queensgate — [product] 英国竞品公司，显微镜纳米定位领导者。
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - XPS控制器 — [product] Newport的控制器产品，用于运动控制。
  - 光学平台 — [concept] 光学实验用隔振平台，精密支撑设备。
  - 物镜定位器 — [concept] 用于物镜精密定位的装置。
  - Z轴台 — [concept] Z轴方向纳米定位平台。
  - XY台 — [concept] XY平面纳米定位平台。
  - 晶圆台 — [concept] 用于晶圆定位的精密平台。
  - 压电产品 — [concept] 基于压电效应原理的各类产品，如压电位移台、压电促动器等
  - PJ系列 — [product] 压电直驱技术的代表产品系列

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
竞品公司为Newport；地区为美国(MKS)；对标产品为压电台、XPS控制器、光学平台；核心精度/优势为光学平台全球领先，0.2nm分辨率；主要应用行业为光学、激光、科研；市场定位为光学综合供应商；价格梯队为高；核心竞争劣势为压电产品不够专精，交期长；核心对标见行产品为NP系列 ↔ PJ系列；核心参数差距为见行优势：闭环线性度更优、ID芯片；采购/合作优势为光学市场渠道。
竞品公司为piezosystem jena；地区为德国；对标产品为单/三轴台、物镜定位器、促动器；核心精度/优势为0.2nm开环分辨率，行程至1500μm，大负载20kg；主要应用行业为半导体、光刻；市场定位为中高端OEM定制；价格梯队为中高；核心竞争劣势为产品线不如PI全，无长行程惯性产品；核心对标见行产品为PX系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%更优、ID芯片；采购/合作优势为30年品牌积淀。
竞品公司为nPoint；地区为美国；对标产品为单/双/三轴纳米台、控制器；核心精度/优势为线性度0.01%，位置噪声0.2nm，谐振1.4kHz；主要应用行业为AFM、纳米光刻；市场定位为高端纳米定位专家；价格梯队为高端；核心竞争劣势为产品线窄，无促动器/惯性产品；核心对标见行产品为NPX60 ↔ PJ101；核心参数差距为见行优势：ID芯片、价格30-50%；采购/合作优势为AFM市场参考。
竞品公司为Queensgate；地区为英国(Prior)；对标产品为Z轴台、XY台、晶圆台、控制器；核心精度/优势为首创电容闭环，24位数字控制，SP超薄13.7mm；主要应用行业为显微镜、AFM；市场定位为显微镜纳米定位领导者；价格梯队为中高端；核心竞争劣势为线性度0.2%一般，偏重显微镜；核心对标见行产品为SP系列 ↔ PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.