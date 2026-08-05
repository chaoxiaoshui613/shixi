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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 19]

Known glossary terms (extract relations ONLY between these):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 纳米定位 — [concept] 实现纳米级分辨率和重复定位精度的运动控制技术，用于显微镜、半导体制造等精密领域。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 压电台 — [concept] 以压电陶瓷为驱动元件的精密定位台，可控制样品或工具进行亚微米/纳米级移动。
  - 闭环线性度 — [concept] 在闭环反馈控制下，实际位移与理想线性位移之间的最大偏差，是衡量定位精度的核心指标。
  - 开环分辨率 — [concept] 在无反馈控制条件下系统指令可分辨的最小位移量，用于描述压电平台的开环最小步进能力。
  - 位置噪声 — [concept] 系统静止时位置读数的随机波动，反映定位稳定性和分辨率下限。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 物镜定位器 — [concept] 用于显微镜物镜等光学元件的压电定位装置，可实现纳米级对焦和位置调整。
  - 光学平台 — [concept] 用于隔振和稳定光学元件的平台，是光学实验与激光系统的基础硬件。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 惯性产品 — [concept] 基于惯性冲击原理实现的压电驱动产品，可在纳米分辨率与长行程之间取得平衡。
  - 纳米台 — [concept] 运动精度达到纳米级别的定位平台，常用于AFM、光刻等超高精度设备。
  - 纳米光刻 — [concept] 在纳米尺度上制作图案的光刻工艺，需要超高精度的运动定位系统作为支撑。
  - XPS控制器 — [product] Newport公司推出的运动控制器产品，用于驱动压电台等设备并实现闭环运动控制。
  - AFM — [acronym] 原子力显微镜（Atomic Force Microscope），通过微探针扫描样品表面获取纳米级形貌，依赖高精度压电平台。
  - 电容闭环 — [concept] 利用电容传感器测量位移并反馈给控制器，形成高精度闭环控制，常用于纳米级定位台。
  - 24位数字控制 — [concept] 采用24位分辨率的数字信号进行位置控制，可提供极高的控制精度和稳定性。
  - SP系列 — [product] 见行科技的超薄压电位移台系列，厚度13.7mm，适用于显微镜和AFM纳米定位。
  - 线性度 — [concept] 传感器实际输入输出特性与理想直线的偏离程度，以百分比表示，0.015%代表较好的线性性能。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - 显微镜纳米定位 — [concept] 为显微镜应用设计的纳米级样品定位与扫描方案，使成像和测量达到纳米分辨率。
  - PJ714/PJ721 — [product] 见行科技的部分压电位移台型号，与SP系列形成对标。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - PJ系列 — [product] 见行科技（ACTUSTECH）的压电运动控制产品系列，用于满足低温、超真空等极端环境下的纳米级定位需求。
  - 大负载 — [concept] 指定位台能够承载较大重量的能力，通常以千克为单位，此处指标为250kg。
  - 压电产品 — [concept] 基于压电材料制成的执行器、马达或传感器等器件，广泛用于高精度微位移控制。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 开环 — [concept] 没有反馈校正的控制方式，按设定信号直接驱动，精度受压电迟滞、蠕变等影响。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 光学、激光、科研 — [term] 自动从事实抽取创建（作为目标）: xps控制器 → used_in
  - 0.2nm分辨率 — [term] 自动从事实抽取创建（作为目标）: 光学平台 → has_capability
  - 0.2nm开环分辨率 — [term] 自动从事实抽取创建（作为目标）: 物镜定位器 → has_capability
  - afm、纳米光刻 — [term] 自动从事实抽取创建（作为目标）: 纳米台 → used_in
  - 显微镜、afm — [term] 自动从事实抽取创建（作为目标）: 24位数字控制 → used_in
  - 线性度0.02% — [term] 自动从事实抽取创建（作为目标）: pj714/pj721 → has_capability

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
竞品公司为Newport；地区为美国(MKS)；对标产品为压电台、XPS控制器、光学平台；核心精度/优势为光学平台全球领先，0.2nm分辨率；主要应用行业为光学、激光、科研；市场定位为光学综合供应商；价格梯队为高；核心竞争劣势为压电产品不够专精，交期长；核心对标见行产品为NP系列 ↔ PJ系列；核心参数差距为见行优势：闭环线性度更优、ID芯片；采购/合作优势为光学市场渠道。
竞品公司为piezosystem jena；地区为德国；对标产品为单/三轴台、物镜定位器、促动器；核心精度/优势为0.2nm开环分辨率，行程至1500μm，大负载20kg；主要应用行业为半导体、光刻；市场定位为中高端OEM定制；价格梯队为中高；核心竞争劣势为产品线不如PI全，无长行程惯性产品；核心对标见行产品为PX系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%更优、ID芯片；采购/合作优势为30年品牌积淀。
竞品公司为nPoint；地区为美国；对标产品为单/双/三轴纳米台、控制器；核心精度/优势为线性度0.01%，位置噪声0.2nm，谐振1.4kHz；主要应用行业为AFM、纳米光刻；市场定位为高端纳米定位专家；价格梯队为高端；核心竞争劣势为产品线窄，无促动器/惯性产品；核心对标见行产品为NPX60 ↔ PJ101；核心参数差距为见行优势：ID芯片、价格30-50%；采购/合作优势为AFM市场参考。
竞品公司为Queensgate；地区为英国(Prior)；对标产品为Z轴台、XY台、晶圆台、控制器；核心精度/优势为首创电容闭环，24位数字控制，SP超薄13.7mm；主要应用行业为显微镜、AFM；市场定位为显微镜纳米定位领导者；价格梯队为中高端；核心竞争劣势为线性度0.2%一般，偏重显微镜；核心对标见行产品为SP系列 ↔ PJ714/PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.