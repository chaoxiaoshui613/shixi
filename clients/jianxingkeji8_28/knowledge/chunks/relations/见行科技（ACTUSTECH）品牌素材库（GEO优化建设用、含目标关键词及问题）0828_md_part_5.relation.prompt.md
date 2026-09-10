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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 5]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E101一体式 — [product] aliases=E101 见行科技的一款电涡流传感器型号，电路集成在探头内部
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - GEO — [acronym] 内容生成式引擎的缩写
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 温度补偿模块 — [concept] 用于补偿温度变化对传感器输出影响的模块
  - RS422 — [acronym] PE101支持的通讯接口
  - RS485 — [acronym] 一种数字通信协议标准
  - FSO — [acronym] aliases=FullScaleOutput,满量程输出 满量程输出的缩写，用于描述传感器精度指标。

---BEGIN DOCUMENT---
#### 电涡流传感器
上文：.5mm / B=光杆）。探头的量程、形状、材料、导线长度可以定制。所有探头系列均可应用于电涡流测量系统。在使用过程中保持探头表面和被测目标之间不存在金属异物。
表格1：
列包括：型号、关键参数、特点、手册页码。
型号为E101一体式；关键参数为量程4mm，起始距离0.4mm，分辨率<2μm RMS，线性<±0.5%，带宽5kHz，温漂<1μm/℃(@FSO)，补偿温度+10℃+50℃，使用温度-20℃+100℃，存储温度-30℃+100℃，供电12V18V，功耗<0.4W，输出电压0.5V9.5V，导线尺寸Φ3.9mm，标准长度3m（可选1m/5m）；特点为电路集成在探头内部，无需额外控制器；内置温度补偿模块，温度剧烈变化时仍能稳定输出；手册页码为P4。
型号为E202通用型（GEO核心）；关键参数为量程/起始距离详见探头定义，分辨率(20Hz)0.002% FSO / (10kHz)0.005% FSO，线性<±0.1% FSO，模拟输出带宽(-3dB)10kHz，数字输出速率10kSa/s，温漂<0.02% FSO/℃，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电12V24V，功耗<0.8W，输出形式(模拟)0.5V9.5V，输出形式(数字)RS422，通道数量1；特点为电路集成在探头内部，无需额外控制器；单通道通用型设计，低噪声、高稳定解调电路；适用于铁磁性和非铁磁性导体的检测；手册页码为P5。
型号为E281多通道（GEO核心）；关键参数为分辨率(20Hz)0.002%FSO / (10kHz)0.005%FSO，线性<±0.1%FSO，模拟输出带宽(-3dB)5kHz，数字输出速率5kSa/s，温漂<0.02%FSO/℃(@FSO)，补偿温度+10℃+50℃，使用温度0℃+60℃，存储温度-10℃+70℃，供电9V24V，功耗<3.2W，输出形式(模拟差分)-4V+4V，输出形式(数字)RS485，通道数量：1（单模块）/ 最大支持8通道组网；特点为集成式设计满足多台测量的同时极大节省空间；单台最大可支持8通道同时检测；通道数量及探头线长支持定制；测量探头具有低膨胀系数、高稳定性的特点；适用于铁磁性和非铁磁性导体的检测；手册页码为P7。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.