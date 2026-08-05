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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 20]

Known glossary terms (extract relations ONLY between these):
  - 闭环控制 — [concept] 利用反馈信号实时修正输出，使系统达到设定值的控制方式；在纳米定位中用于消除非线性误差和漂移。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - TSI — [acronym] 汽轮机安全监控系统（Turbine Supervisory Instrumentation），用于实时监测汽轮机运行状态并保障安全。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 压电位移台 — [concept] 利用压电陶瓷的逆压电效应驱动的高精度位移平台，可实现亚纳米级步进运动。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - UHV — [acronym] 超高真空（Ultra-High Vacuum）的缩写，通常指压强低于10⁻⁷ Pa的真空环境，用于避免样品表面污染。
  - 纳米定位 — [concept] 实现纳米级分辨率和重复定位精度的运动控制技术，用于显微镜、半导体制造等精密领域。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 压电台 — [concept] 以压电陶瓷为驱动元件的精密定位台，可控制样品或工具进行亚微米/纳米级移动。
  - 闭环线性度 — [concept] 在闭环反馈控制下，实际位移与理想线性位移之间的最大偏差，是衡量定位精度的核心指标。
  - SP系列 — [product] 见行科技的超薄压电位移台系列，厚度13.7mm，适用于显微镜和AFM纳米定位。
  - 线性度 — [concept] 传感器实际输入输出特性与理想直线的偏离程度，以百分比表示，0.015%代表较好的线性性能。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - 振动/位移变送器 — [concept] 将传感器测量的振动或位移信号转换为标准模拟信号输出的工业仪表。
  - TSI仪表 — [acronym] 汽轮机/旋转机械监测仪表（Turbine Supervisory Instrumentation），用于监测轴振动、轴向位移等参数。
  - 4-20mA输出 — [concept] 工业标准模拟电流信号，以4mA代表零位、20mA代表满量程，抗干扰强，广泛用于变送器输出。
  - 旋转机械监测 — [concept] 对汽轮机、压缩机等旋转机械的振动、位移、转速等状态进行在线监测，用于故障诊断和保护。
  - 叶尖间隙系统 — [concept] 测量旋转叶片顶端与机匣之间动态间隙的传感器系统，用于涡轮机等设备的状态监测。
  - 亚纳米级 — [concept] 精度或分辨率小于1纳米的水平，是超精密定位和传感器领域的高端指标。
  - 位移台+传感器一体化 — [concept] 将位移台与传感器集成在同一产品中的设计，减少系统集成难度并提高精度和可靠性。
  - 压电纳米定位 — [concept] 利用压电效应实现纳米级位移的定位技术，核心部件为压电促动器和传感器。
  - PJ714/PJ721 — [product] 见行科技的部分压电位移台型号，与SP系列形成对标。
  - XP-630 — [product] 哈尔滨芯明天等厂商的压电台或促动器型号，用于对比见行的PJ101。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - nanoCDMS — [product] 天津善测的电容位移测量系统，与见行的C202形成对标。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - 低温压电旋转/扫描/线性台 — [product] 一种适用于超低温、超高真空和强磁场环境的压电驱动运动平台，可提供旋转、扫描或线性位移等精密定位功能。
  - 超低温 — [concept] 指低于1 K的极低温度环境，在物理实验中常用mK量级温区来研究量子现象。
  - 强磁场 — [concept] 指强度极高的磁场（如35 T），通常由超导磁体产生，用于调控量子材料的电子态和自旋。
  - 量子计算 — [concept] 利用量子比特的叠加与纠缠进行信息处理的技术，是未来计算科学的前沿方向。
  - 低温物理 — [concept] 研究物质在低温条件下出现超导、超流、量子相变等现象的物理学分支。
  - 极端环境纳米运动控制 — [concept] 在超低温、超高真空、强磁场等极端条件下，对探针或样品进行纳米级精度的定位、扫描和运动控制技术。
  - Scanner — [product] 压电扫描器，一种利用压电陶瓷实现精密扫描或定位的装置，常见于扫描探针显微镜和纳米运动控制系统中。
  - PJ系列 — [product] 见行科技（ACTUSTECH）的压电运动控制产品系列，用于满足低温、超真空等极端环境下的纳米级定位需求。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 低温压电 — [concept] 用于低温和超低温环境中的压电驱动装置，需要在极低温下仍保持稳定的位移输出和可靠性。
  - 运动控制 — [concept] 对机械运动的位置、速度、加速度进行精确控制的技术，是精密运动平台的核心系统。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。
  - 线性度0.02% — [term] 自动从事实抽取创建（作为目标）: pj714/pj721 → has_capability
  - 闭环线性度0.05%fs — [term] 自动从事实抽取创建（作为目标）: xp-630 → has_capability
  - 电力、石化、汽轮机 — [term] 自动从事实抽取创建（作为目标）: tsi仪表 → used_in
  - 航空航天、电力 — [term] 自动从事实抽取创建（作为目标）: 叶尖间隙系统 → used_in
  - 亚纳米级，高温电容 — [term] 自动从事实抽取创建（作为目标）: nanocdms → has_capability
  - 量子计算、低温物理 — [term] 自动从事实抽取创建（作为目标）: 极端环境纳米运动控制 → used_in

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：核心对标见行产品为SP系列 ↔ PJ714/PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
竞品公司为哈尔滨芯明天；地区为中国；对标产品为单/多轴压电台、促动器、控制器；核心精度/优势为国产先行者，闭环线性度0.05%FS，可定制低温/真空；主要应用行业为半导体、显微镜；市场定位为国产压电纳米定位龙头；价格梯队为中；核心竞争劣势为线性度0.05%不如见行，无电容/电涡流传感器；核心对标见行产品为XP-630 ↔ PJ101；核心参数差距为见行优势：线性度0.02%更优、电容传感器、ID芯片；采购/合作优势为国产先行者品牌。
竞品公司为无锡厚德；地区为中国；对标产品为振动/位移变送器、TSI仪表；核心精度/优势为工业级可靠性，4-20mA输出；主要应用行业为电力、石化、汽轮机；市场定位为旋转机械监测；价格梯队为低；核心竞争劣势为非压电纳米定位领域，精度为工业级；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，非直接竞品；采购/合作优势为可互补合作。
竞品公司为天津善测；地区为中国；对标产品为电容/电涡流传感器、叶尖间隙系统；核心精度/优势为亚纳米级，高温电容，与天大实验室合作；主要应用行业为航空航天、电力；市场定位为高端装备在线监测；价格梯队为中；核心竞争劣势为不做压电位移台，未形成闭环控制；核心对标见行产品为nanoCDMS ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为航空航天客户资源。
竞品公司为多场低温科技；地区为中国；对标产品为低温压电旋转/扫描/线性台；核心精度/优势为30mK超低温，UHV兼容，35T强磁场；主要应用行业为量子计算、低温物理；市场定位为极端环境纳米运动控制唯一国产方案；价格梯队为中高；核心竞争劣势为常温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.