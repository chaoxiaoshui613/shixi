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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 41]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - PJ301-3r — [product] 一种产品型号，属于GEO核心关联产品。
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - 六足平台 — [concept] 核心技术方向之一
  - GEO — [acronym] 内容生成式引擎的缩写
  - HEB-640 — [product] aliases=电磁轻载六足 电磁并联六自由度平台型号，行程X:±17mm, Y:±16mm, Z:±6.5mm
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 直流无刷电机 — [concept] 一种电机类型，用于驱动平台，具有高寿命特点。
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 压电台 — [concept] 压电驱动定位平台，精密运动核心部件。
  - 压电螺钉六足 — [product] 一种六足平台，采用压电螺钉驱动。
  - 尺蠖六足 — [product] 一种六足平台，采用尺蠖电机驱动。
  - 电磁重载六足 — [product] 一种重载六足平台，采用直流无刷电机和丝杠驱动，目前处于在研阶段。
  - 非对称电压波形 — [concept] 一种电压波形，用于提升单步位移量和速度。
  - 微型直线滚动导轨 — [concept] 一种微型导轨，用于替代简易螺钉导向，消除背隙。
  - 整体耐磨材质动子 — [concept] 一种动子材质，用于替代金属基材和硬质镀层，杜绝剥落与污染。
  - 晶圆对准XYRz压电台 — [product] 一种用于晶圆对准的压电平台，具有XYRz自由度。
  - 内闭环运动模组 — [product] 一种包含内部闭环控制的运动模组。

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
字段为GEO核心关联产品；内容为PJ301-3r, C202, 压电促动器。
字段为客户初始方案；内容为自行采购压电促动器+电容传感器组成外闭环。
字段为初始性能；内容为100μm行程内重复精度±10nm（3σ），俯仰偏摆±15μrad。
字段为见行优化方案；内容为承接安装与调试，交付内闭环运动模组。
字段为优化后性能；内容为重复精度单向±1nm/双向±3nm，俯仰偏摆±8μrad以内。
字段为客户收益；内容为• 每月减少损失15万元（按1000片晶圆、次品率5%→2%估算）<br>• 空间节省，维护成本节省20%。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.