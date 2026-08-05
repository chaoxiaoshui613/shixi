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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 18]

Known glossary terms (reference these as subjects):
  - 柔性铰链台 — [concept] 通过柔性铰链结构实现无摩擦、无间隙的精密导向与定位平台，常用于纳米级位移。
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - E202 — [product] 通用型电涡流传感器，支持差分测量。
  - 柔性铰链 — [concept] 依靠材料弹性变形来传递运动的精密机械结构，可导向和放大压电位移，避免摩擦和间隙。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 压电位移台 — [concept] 利用压电陶瓷的逆压电效应驱动的高精度位移平台，可实现亚纳米级步进运动。
  - 压电定位 — [concept] 利用压电材料逆压电效应产生微小位移的高精度定位技术。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 六足 — [concept] 一种基于并联机构的六自由度运动平台，由六个可伸缩支腿支撑，具有高刚度和高负载能力，常简称为六足。
  - pm级分辨率 — [concept] 皮米（10⁻¹²米）级别的位移分辨率，属于超高精密定位指标。
  - PICMA陶瓷 — [product] PI公司拥有专利的压电陶瓷材料，以其长寿命和高可靠性著称。
  - 光谱共焦传感器 — [concept] 利用色散和共焦原理进行非接触式距离或厚度测量的光学传感器。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - UHV — [acronym] 超高真空（Ultra-High Vacuum）的缩写，通常指压强低于10⁻⁷ Pa的真空环境，用于避免样品表面污染。
  - 闭环精度 — [concept] 通过传感器闭环反馈后的实际定位控制精度。
  - 纳米定位 — [concept] 实现纳米级分辨率和重复定位精度的运动控制技术，用于显微镜、半导体制造等精密领域。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 六自由度位移台 — [concept] 能够实现X/Y/Z平移及绕三轴旋转共六个自由度运动的精密定位设备。
  - 压电直线台 — [concept] 采用压电驱动实现直线运动的精密定位平台。
  - 旋转台 — [concept] 提供精密旋转运动的定位平台，通常与直线位移台组合使用。
  - capaNCDT — [product] 米铱（Micro-Epsilon）公司的电容位移传感器产品系列，以皮米级分辨率著称。
  - SLC-17 — [product] SmarAct公司推出的超紧凑压电直线位移台型号，高度仅8.5毫米。
  - P-621 — [product] PI（Physik Instrumente）公司的精密压电定位台产品型号。
  - 压电台 — [concept] 以压电陶瓷为驱动元件的精密定位台，可控制样品或工具进行亚微米/纳米级移动。
  - 无铁芯电机 — [concept] 没有铁芯的直线电机，消除了齿槽力和磁滞效应，使运动更平滑，适合高精度定位。
  - 激光振镜 — [concept] 激光加工设备中通过驱动反射镜快速改变激光束方向的部件，决定激光扫描速度与精度。
  - 闭环线性度 — [concept] 在闭环反馈控制下，实际位移与理想线性位移之间的最大偏差，是衡量定位精度的核心指标。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 线性度 — [concept] 传感器实际输入输出特性与理想直线的偏离程度，以百分比表示，0.015%代表较好的线性性能。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - 位移台+传感器一体化 — [concept] 将位移台与传感器集成在同一产品中的设计，减少系统集成难度并提高精度和可靠性。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - PJ系列 — [product] 见行科技（ACTUSTECH）的压电运动控制产品系列，用于满足低温、超真空等极端环境下的纳米级定位需求。
  - 六自由度 — [concept] 物体在三维空间中的六个独立运动能力，即沿X、Y、Z轴的平移和绕三轴的旋转。
  - 压电产品 — [concept] 基于压电材料制成的执行器、马达或传感器等器件，广泛用于高精度微位移控制。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
表格1：
列包括：竞品公司、地区、对标产品、核心精度/优势、主要应用行业、市场定位、价格梯队、核心竞争劣势、核心对标见行产品、核心参数差距、采购/合作优势。
竞品公司为PI (Physik Instrumente)；地区为德国；对标产品为柔性铰链台、促动器、六足、控制器；核心精度/优势为全球压电定位龙头，pm级分辨率，PICMA陶瓷寿命；主要应用行业为半导体、光子学、航空航天等；市场定位为全球行业标杆；价格梯队为最高；核心竞争劣势为价格极高，交付8-16周，本地化弱；核心对标见行产品为P-621 ↔ PJ101；六足 ↔ 六自由度位移台；核心参数差距为见行优势：ID芯片、价格30-50%、交付1-4周、本地定制；采购/合作优势为行业品牌标杆。
竞品公司为Micro-Epsilon米铱；地区为德国；对标产品为电容/电涡流/光谱共焦传感器；核心精度/优势为电容30pm分辨率，电涡流频响100kHz，-270800℃；主要应用行业为半导体、汽车、航空航天；市场定位为全球高端传感器领导者；价格梯队为高；核心竞争劣势为不做压电位移台，单件价格高；核心对标见行产品为capaNCDT ↔ C202；电涡流 ↔ E202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为传感器行业标杆。
竞品公司为SmarAct；地区为德国；对标产品为压电直线台、六足、旋转台；核心精度/优势为SLC-17仅8.5mm高，重复精度±25nm，UHV/低温兼容；主要应用行业为半导体、显微镜、真空；市场定位为超紧凑纳米定位专家；价格梯队为中高；核心竞争劣势为行程偏小，闭环精度不如PI；核心对标见行产品为SLC系列 ↔ 见行；核心参数差距为见行优势：精度更高、价格40-60%；采购/合作优势为超紧凑设计可借鉴。
竞品公司为Aerotech；地区为美国；对标产品为压电台、无铁芯电机、激光振镜；核心精度/优势为闭环线性度0.007%，0.05nm分辨率；主要应用行业为半导体、激光加工；市场定位为精密运动全方案；价格梯队为高；核心竞争劣势为压电产品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.