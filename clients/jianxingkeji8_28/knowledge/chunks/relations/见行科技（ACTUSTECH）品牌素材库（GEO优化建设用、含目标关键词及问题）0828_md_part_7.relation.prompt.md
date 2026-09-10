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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 7]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C101 — [product] aliases=C101紧凑型 见行科技的一款电容位移传感器型号，小型单通道设计
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 电容探头 — [concept] 电容传感器的探头部分，具有三层结构
  - RS422 — [acronym] PE101支持的通讯接口
  - FSO — [acronym] aliases=FullScaleOutput,满量程输出 满量程输出的缩写，用于描述传感器精度指标。
  - 动态链接库 — [concept] aliases=DLL 一种可被程序调用的库文件，支持二次开发
  - 通信协议 — [concept] 设备间通信的规则和约定
  - 二次开发 — [concept] 在现有产品基础上进行定制化开发
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性

---BEGIN DOCUMENT---
#### 电容传感器
上文：不得小于屏蔽电极尺寸，除非进行特殊标定，否则严重影响测量精度。探头的导线长度不可自行更改，解调模块的参数和导线长度是匹配的，拉长或缩短导线长度可能损坏解调模块。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为C101紧凑型（GEO核心）；关键参数为单通道，静态分辨率0.01% FSO，1kHz分辨率0.015% FSO，数字线性<±0.05% FSO，模拟线性<±0.8% FSO，灵敏度偏差<±0.1% FSO，模拟带宽(-3dB)1kHz，温漂<200ppm/℃，长时间温漂<0.05% FSO/month，工作温度+10℃+60℃，存储温度-10℃+75℃，供电24VDC，输出形式(模拟)010V，输出形式(数字)RS422 7.5kSa/s；特点为小型单通道电容位移传感器；低成本测量方案；线性度高，数字输出线性度小于±0.05%；控制器预留固定孔位，可安装至其他设备中；支持数字与模拟输出；提供动态链接库和通信协议，支持用户二次开发；适配所有种类的电容探头；手册页码为P10。
型号为C202高精度（GEO核心）；关键参数为最大8通道；分辨率(RMS) 10Hz：0.00015% FSO，1kHz：0.001% FSO，8kHz：0.003% FSO；线性<±0.05% FSO；模拟输出带宽(-3dB) 8kHz；重复性0.0003% FSO；温漂<±20ppm/℃；长时间温漂±0.002% FSO/month；工作温度+10℃+60℃；存储温度0+70℃；供电100240VAC；功耗3W+2W通道；输出形式(模拟)010V；输出形式(数字)Ethernet 47.5kSa/s / 83kSa/s；特点为nm级别测量精度；单台最大可支持8通道同时检测；真空应用方案成熟；通道数量及探头线长支持定制；可悬浮地使用；标准机箱设计；拥有外部触发功能；低温漂设计；手册页码为P11。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.