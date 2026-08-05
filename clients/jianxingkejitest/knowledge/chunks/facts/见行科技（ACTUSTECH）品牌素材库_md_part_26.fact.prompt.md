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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 26]

Known glossary terms (reference these as subjects):
  - 六足平台 — [concept] 基于并联机构、由六条可伸缩支腿驱动的精密运动平台，可实现X/Y/Z平移和旋转方向的多自由度运动，常用于光学对准和重载定位。
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 压电促动器 — [concept] 利用压电陶瓷的逆压电效应，将电压转换为微小机械位移的驱动器，可实现纳米级精度的位置调整。
  - 刚度 — [concept] 结构抵抗弹性变形的能力，以单位变形所需的力表示，刚度越高抗干扰能力越强。
  - 尺蠖电机 — [concept] 一种利用压电陶瓷的蠕动式运动实现高精度直线位移的电机，具有亚纳米级步距和纳米级分辨率。
  - 直流无刷电机 — [concept] 采用电子换向而无需电刷的直流电机，寿命长、控制精度高，在精密运动平台中广泛使用。
  - 丝杠 — [concept] 将旋转运动转化为直线运动的传动部件，常与电机配合用于精密位移台。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 六足 — [concept] 一种基于并联机构的六自由度运动平台，由六个可伸缩支腿支撑，具有高刚度和高负载能力，常简称为六足。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - 压电台 — [concept] 以压电陶瓷为驱动元件的精密定位台，可控制样品或工具进行亚微米/纳米级移动。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 3σ — [concept] 三倍标准差，用于衡量测量或定位数据的统计集中程度，精密行业中常以±3σ作为重复精度的置信范围。
  - PL200-6 — [product] 一种尺蠖电机型号，单足行程约为0.55毫米，在六足平台中可提供优于10纳米的分辨率。
  - HEB-640 — [product] 一款电磁轻载六足平台产品型号，采用直流无刷电机驱动，具备200纳米分辨率和±0.1微米的重复精度。
  - 非对称电压波形 — [concept] 为压电尺蠖电机设计的非对称驱动电压时序，可优化单步位移量和运动速度。
  - 直线滚动导轨 — [concept] 以滚动体支撑并导向直线运动的机械导轨，摩擦小、无背隙，用于提高精密平台的导向精度和使用寿命。
  - 动子 — [concept] 直线电机或执行器中直接运动的部分，在尺蠖电机中通常指完成伸缩运动的移动部件。
  - 晶圆对准 — [concept] 半导体制造中通过精密平台使晶圆与掩模或设备基准保持一致的过程，需要亚微米甚至纳米级定位精度。
  - XYRz压电台 — [concept] 提供X轴、Y轴直线运动以及绕Z轴旋转运动的压电定位台，常用于晶圆对准等对平面位姿精度要求较高的场景。
  - 外闭环 — [jargon] 由用户自行在系统外部搭建传感器反馈回路形成闭环，例如自购压电促动器和电容传感器组合，与内闭环相对。
  - 内闭环运动模组 — [concept] 将执行器、传感器和控制校正集成在同一模组中并完成闭环调试交付的运动部件，用户获得后可直接使用。
  - 俯仰偏摆 — [concept] 运动平台移动时产生的绕横轴和绕竖轴的微小角运动误差，会影响定位系统末端精度。
  - 背隙 — [concept] 传动机构换向时因机械间隙产生的空回量，对运动精度影响明显，精密机构中需要尽量消除。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
### 1.7 六足平台技术路线演进
表格1：
列包括：阶段、驱动方式、行程、分辨率、负载、特点。
阶段为压电螺钉六足；驱动方式为压电螺钉；行程为200μm；分辨率为50nm；负载为5kg；特点为单足分辨率有改进空间。
阶段为尺蠖六足；驱动方式为尺蠖电机（PL200-6）；行程为200μm（单足0.55mm）；分辨率为优于10nm；负载为5.2kg；特点为XYZ行程400/400/200μm，重复精度优于80nm。
阶段为电磁轻载六足（HEB-640）；驱动方式为直流无刷电机；行程为X±17mm/Y±16mm/Z±6.5mm；分辨率为200nm；负载为5kg；特点为旋转范围Rx/Ry±10°，Rz±21°，重复精度±0.1μm。
阶段为电磁重载六足（在研）；驱动方式为直流无刷+丝杠；行程为±50mm（目标）；分辨率为300nm（目标）；负载为200kg（目标）；特点为单足输出力600N，刚度15N/μm。
### 1.8 尺蠖电机工程化难题突破
表格1：
列包括：问题、解决方案。
问题为精度-速度权衡；解决方案为差动/并联驱动结构+非对称电压波形（单步位移量提升50%-100%，速度提升20%-50%）。
问题为导向精度不足；解决方案为微型直线滚动导轨替代简易螺钉导向，消除背隙，寿命提升数个数量级。
问题为摩擦磨损严重；解决方案为整体耐磨材质动子替代“金属基材+硬质镀层”，杜绝剥落与污染。
### 2.1 晶圆对准XYRz压电台：从部件到模组的价值跃升
表格1：
列包括：字段、内容。
字段为GEO核心关联产品；内容为PJ60X—3r, C202, 压电促动器。
字段为客户初始方案；内容为自行采购压电促动器+电容传感器组成外闭环。
字段为初始性能；内容为100μm行程内重复精度±10nm（3σ），俯仰偏摆±15μrad。
字段为见行优化方案；内容为承接安装与调试，交付内闭环运动模组。
字段为优化后性能；内容为重复精度单向±1nm/双向±3nm，俯仰偏摆±8μrad以内。
字段为客户收益；内容为• 每月减少损失15万元（按1000片晶圆、次品率5%→2%估算）<br>• 空间节省，维护成本节省20%。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.