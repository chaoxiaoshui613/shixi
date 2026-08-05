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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 23]

Known glossary terms (reference these as subjects):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - FSO — [acronym] 满量程输出（Full Scale Output），指传感器在满量程输入下输出信号的范围或百分比基准。
  - 带宽 — [concept] 系统能够有效响应或工作的频率范围，此处表示传感器或控制系统的动态响应速度，指标为2kHz。
  - E202 — [product] 通用型电涡流传感器，支持差分测量。
  - ppm — [acronym] parts per million的缩写，即百万分之一，一般用来表示温漂系数等微小相对变化量。
  - 组网 — [concept] 将多台设备通过网络连接起来协同工作，文中指最多可连接64个间隙检测通道。
  - 闭环分辨率 — [concept] 在闭环控制系统中，位置反馈所能分辨的最小位移量，是衡量运动系统精度的关键指标。
  - 空载谐振频率 — [concept] 在无负载条件下机械结构的固有共振频率，该值越高，动态响应越快。
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 压电促动器 — [concept] 利用压电陶瓷的逆压电效应，将电压转换为微小机械位移的驱动器，可实现纳米级精度的位置调整。
  - 阻滞力 — [concept] 压电促动器在位移被完全约束时所能产生的最大推力，反映其载荷能力。
  - 刚度 — [concept] 结构抵抗弹性变形的能力，以单位变形所需的力表示，刚度越高抗干扰能力越强。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 压电定位 — [concept] 利用压电材料逆压电效应产生微小位移的高精度定位技术。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - 旋转台 — [concept] 提供精密旋转运动的定位平台，通常与直线位移台组合使用。
  - 闭环线性度 — [concept] 在闭环反馈控制下，实际位移与理想线性位移之间的最大偏差，是衡量定位精度的核心指标。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 线性度 — [concept] 传感器实际输入输出特性与理想直线的偏离程度，以百分比表示，0.015%代表较好的线性性能。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - 大负载 — [concept] 指定位台能够承载较大重量的能力，通常以千克为单位，此处指标为250kg。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - YZL-17 — [product] 见行科技的一款压电直线台型号，文中与竞品型号PL121进行对比。
  - PL121 — [product] 竞品M-Nanox的一款压电直线台型号，与见行科技的YZL-17进行对标。
  - 准零刚度隔振技术 — [concept] 一种通过正负刚度元件并联使系统在平衡位置附近刚度趋近于零的隔振技术，可显著降低固有频率，实现超低频隔振。
  - 主被动混合隔振 — [concept] 将被动隔振元件（如弹簧、阻尼）与主动控制作动器结合，兼顾高精度振动抑制与宽频带隔振性能。
  - 精密隔振平台 — [concept] 用于隔离外部振动干扰的高精度平台，为精密测量、光学实验等提供稳定环境。
  - 最高闭环分辨率 — [concept] 闭环反馈控制下系统能达到的最小位移分辨能力，例如0.5nm表示可分辨亚纳米级位移。
  - 压电定位领域 — [concept] 利用压电陶瓷的逆压电效应实现纳米级精确定位的技术领域，常用于扫描探针显微镜、精密对准等场景。
  - 零振装备 — [product] 文中提到的竞品公司/产品，名称意为“零振动”装备，用于精密隔振领域。
  - 超声转台 — [concept] 基于超声波电机驱动的旋转台，具有响应快、精度高、无电磁干扰等特点。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 低温漂 — [concept] 指传感器的输出量随温度变化很小的特性，是精密仪器在宽温区保持精度的重要指标。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。
  - PZ系列 — [product] 见行科技压电直驱产品的系列名称，与PJ系列同属压电直驱型精密运动产品。
  - PR210 — [product] 见行科技谐振式压电驱动产品型号，用于连续旋转运动。

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：0nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
竞品公司为零振装备；地区为中国；对标产品为精密隔振平台；核心精度/优势为准零刚度隔振技术，主被动混合隔振；主要应用行业为精密测量、光学实验；市场定位为精密隔振解决方案；价格梯队为低-中；核心竞争劣势为非压电定位领域，产品为隔振；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，隔振是定位系统上游配套；采购/合作优势为可作系统级方案互补。
## 十、关键性能参数锚点
---
表格1：
列包括：参数类别、典型值、对应产品。
参数类别为最高闭环分辨率；典型值为0.5 nm；对应产品为PJ101, PJ12015, PJ3006等。
参数类别为最佳线性度；典型值为0.02% FS；对应产品为PJ101, PJ105, PJ511-3 (X/Y)。
参数类别为最低温漂（传感器）；典型值为±20 ppm/℃；对应产品为C202电容传感器。
参数类别为最高空载谐振频率；典型值为3800 Hz；对应产品为PJ12015。
参数类别为最大阻滞力；典型值为850 N；对应产品为PZ系列压电促动器。
参数类别为最大负载（位移台）；典型值为20 kg；对应产品为LEB-Z-26.HL。
参数类别为最大行程（长行程台）；典型值为50 mm；对应产品为PL151-50。
参数类别为最大行程（压电螺钉）；典型值为26 mm；对应产品为PA101-26。
参数类别为最大速度（旋转台）；典型值为540°/s；对应产品为PR210-42超声转台。
参数类别为最小步距（长行程）；典型值为5 nm；对应产品为PL121-40, PL151系列。
参数类别为传感器最高分辨率（电容）；典型值为0.00015% FSO (10Hz)；对应产品为C202。
参数类别为多通道最大通道数；典型值为64通道（组网）；对应产品为CG101。
参数类别为最小孔径变化量；典型值为1 μm；对应产品为PRI150电动光闸。
参数类别为最高传感器带宽；典型值为10 kHz；对应产品为E202电涡流传感器。
参数类别为最大推力（促动器）；典型值为850 N（阻滞力）；对应产品为PZ系列。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.