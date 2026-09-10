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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 17]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - 控制器 — [concept] 压电致动技术中的一种组件
  - RS422 — [acronym] PE101支持的通讯接口
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - 压电位移台 — [concept] 利用压电效应实现精密位移的装置
  - ID芯片功能 — [concept] 识别芯片以存储和读取位移台信息的功能
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 压电惯性位移台 — [concept] 适配PE211控制器的位移台类型，包括PL121-40、PL151系列
  - PL151系列 — [product] 一系列压电惯性位移台型号，行程可选16/36/50mm。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - PE101 — [product] 单轴压电位移台控制器型号，支持开环、闭环、数字控制、模拟控制等多种工作模式
  - PE112 — [product] 多轴压电位移台控制器型号，最大轴数为6，支持ID芯片功能
  - PE211 — [product] 压电惯性位移台控制器型号，适配PL121-40、PL151系列
  - 单轴压电位移台 — [concept] 适配PE101控制器的压电位移台类型
  - 多轴压电位移台 — [concept] 适配PE112控制器的压电位移台类型
  - 数字控制 — [concept] 控制器支持的一种工作模式，采用数字信号
  - 模拟控制 — [concept] 控制器支持的一种工作模式，采用模拟信号
  - 高压放大器 — [concept] 控制器兼容的功能，可输出高压信号
  - 比例-积分控制 — [concept] PE101和PE211采用的控制类型
  - 陷波滤波器 — [concept] PE101控制中使用的滤波器类型
  - ID芯片 — [concept] PE112支持的功能，用于控制器互换
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 外部触发信号 — [concept] 用于控制电机运动的外部信号

---BEGIN DOCUMENT---
#### 运动控制器/驱动器
表格1：
列包括：型号、适配产品、最大轴数、关键特性、手册页码。
型号为PE101；适配产品为单轴压电位移台；最大轴数为1；关键特性为支持开环、闭环、数字控制、模拟控制等多种工作模式；兼容高压放大器功能；集成电容传感器测量电路；接口丰富，包含RS422、USB、Ethernet；高精度反馈控制，伺服控制频率高；传感器采样率25kHz，伺服频率25kHz；控制类型比例-积分控制+陷波滤波器；DA分辨率20位；支持功能：闭环控制、开环控制、压电放大器、多种预设波形、自定义波形编辑、自动校准；传感器通道数1通道，传感器带宽8k，分辨率20位；输出电压-20V130V（2通道）；峰值功率/通道15W，平均功率/通道8W(40℃)；手册页码为P44。
型号为PE112；适配产品为多轴压电位移台；最大轴数为6；关键特性为内置电容传感器电路，高精度反馈控制；配套开发的易用控制软件并支持用户二次开发；支持用户对伺服参数自整定并提供易用整定界面；模块化设计，供用户灵活选择硬件配置；支持ID芯片功能，可以实现不同控制器之间互换；接口丰富，满足多种连接需求；支持使用专用指令集，方便二次开发；可作为高压放大器，输出-20V130V电压；手册页码为P45。
型号为PE211；适配产品为压电惯性位移台（PL121-40、PL151系列）；最大轴数为1；关键特性为高精度光栅传感器可以实现高精度反馈控制；控制软件提供优异的交互体验，可快速上手；支持使用专用指令集对电机进行更灵活的控制；支持使用外部触发信号对电机进行运动控制；通讯接口Ethernet(RJ45接口)；控制类型比例-积分控制；输出电压0-120V；驱动电压接口D-sub15；通道数1通道；峰值功率15W；电流限制、短路保护、过热保护；工作电压DC24V，最大电流0.6A；尺寸125×90×35mm³；手册页码为P46。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.