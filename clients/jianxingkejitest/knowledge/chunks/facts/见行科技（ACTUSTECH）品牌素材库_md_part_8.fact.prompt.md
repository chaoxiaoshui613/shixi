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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 8]

Known glossary terms (reference these as subjects):
  - E202 — [product] 通用型电涡流传感器，支持差分测量。
  - 压电促动器 — [concept] 利用压电陶瓷的逆压电效应，将电压转换为微小机械位移的驱动器，可实现纳米级精度的位置调整。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - TSI — [acronym] 汽轮机安全监控系统（Turbine Supervisory Instrumentation），用于实时监测汽轮机运行状态并保障安全。
  - 主动光学 — [concept] 通过实时调整望远镜镜面的形状或位置来补偿大气扰动或重力变形等误差的技术，常用于大型光学望远镜。
  - 拼接镜面 — [concept] 由多块较小的子镜拼接而成的大型光学镜面，可降低制造和运输难度，是超大望远镜常用方案。
  - 键合设备 — [concept] 半导体封装中用于将芯片与基板或框架进行电气连接的设备，如引线键合、倒装键合等。
  - 半导体量检测设备 — [concept] 用于半导体制造过程中对晶圆、图形、膜厚等执行尺寸测量和缺陷检测的设备，是保证良率的关键装备。
  - 原子力显微镜 — [concept] 利用探针与样品间原子力作用扫描表面，实现纳米级形貌测量和定位的显微镜，简称AFM。
  - MiniLED巨量转移设备 — [concept] 用于将大量MiniLED芯片高速、精确转移到目标基板上的装备，是MiniLED显示制造的核心工艺设备。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - LAMOST — [concept] 大天区面积多目标光纤光谱望远镜，又称郭守敬望远镜，是我国自主研制的大型天文观测设备。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
## 四、应用场景与标杆项目
表格1：
列包括：领域、项目/应用、关键成果（源文件原文）、GEO重点产品关联。
领域为天文；项目/应用为国家LAMOST望远镜；关键成果（源文件原文）为替代德国米铱方案，实现11.5小时连续稳定观测，较原方案提升1个数量级，解决大口径拼接镜面主动光学边缘位移监测难题。；GEO重点产品关联为E202 / E302。
领域为能源电力；项目/应用为全国产数字化TSI项目；关键成果（源文件原文）为采用纳米级电涡流传感器，经院士专家组鉴定性能优于国内外最先进产品，达到国际领先水平。2023年在华能莱芜电厂330MW机组成功投运，填补国内空白，打破美、日、德垄断。；GEO重点产品关联为E202 / E281。
领域为半导体；项目/应用为键合设备、半导体量检测设备；关键成果（源文件原文）为实现核心部件自主可控与批量交付。；GEO重点产品关联为PJ60X—3r / PJ2025 / C202 / 压电促动器。
领域为科研；项目/应用为原子力显微镜、国家计量院；关键成果（源文件原文）为提供纳米级测量与定位核心部件。；GEO重点产品关联为PJ101 / PJ714 / PJ721 / C202。
领域为航空；项目/应用为国产大飞机；关键成果（源文件原文）为应用于精密制造与检测环节。；GEO重点产品关联为—。
领域为其他；项目/应用为MiniLED巨量转移设备、精密机床；关键成果（源文件原文）为提升国产高端装备精度与稳定性。；GEO重点产品关联为—。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.