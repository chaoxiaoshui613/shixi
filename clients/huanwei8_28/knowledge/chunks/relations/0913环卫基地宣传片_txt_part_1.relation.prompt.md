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

Document: 0913环卫基地宣传片.txt [part 1]

Known glossary terms (extract relations ONLY between these):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 生态城市 — [concept] 合肥市环境建设的新目标，指注重生态的城市发展模式
  - 庐阳区 — [concept] 合肥市的核心城区，文档描述其文化深厚
  - 庐阳区城市管理局生活废弃物转运管理中心 — [product] aliases=转运中心 负责庐阳区生活垃圾转运的管理机构
  - 垃圾中转站 — [concept] 用于垃圾收集和转运的站点
  - 永清固体废弃物转运站 — [product] aliases=永清站 安徽省第一、华东一流的垃圾转运站，承担全区近90%生活垃圾收集运输
  - 竖式装箱压缩工艺 — [concept] 垃圾转运站采用的压缩工艺，将垃圾竖直装箱压实
  - 卸料泊位 — [concept] 垃圾收集车卸料的指定位置
  - 压缩系统 — [concept] 用于压实垃圾的设备系统
  - 转运车 — [concept] 用于运输垃圾容器的车辆
  - 转运容器 — [concept] 用于装载和运输垃圾的容器
  - IC卡 — [acronym] 用于识别垃圾收集车的智能卡
  - 中央控制系统 — [concept] aliases=中控室 控制中转站各项运营工作的计算机系统
  - 垃圾转运 — [concept] aliases=垃圾运输 业务领域，指垃圾转运环节

---BEGIN DOCUMENT---
# 0913环卫基地宣传片
合肥是一个正在快速发展的城市，在工业化、城市化快速推进的过程中，如何实现城市经济社会发展与生态环境建设协调统一，推进城市全面协调和可持续发展，是城市发展的一个普遍和能力。
在努力建设资源节约型、环境友好型城市，推动经济社会发展实现良性循环的过程中，生态城市已经成为合肥市环境建设的新目标。
其中，无阳区是合肥市的核心城区，文化深厚。
当前，为打造全省金融和现代服务业现代区，引领区域发展的国际化都市，中心城区和四个无阳，创新罗阳、品质罗阳、生态罗阳、幸福罗阳，不断独立。
庐阳区城市管理局生活废弃物转运管理中心位于庐阳区蒙城北路与刘冲路交界处，与2013年5月成立。
转运中心主要由永兴站、双港站、大洋站、蔡大塘站和长丰路站5个垃圾中转站组成。
其中永清站是安徽省第一、华东一流的垃圾转运站，承担了全区近90%的生活垃圾的收集及运输，其他四个小镇主要负责老城区各街道的垃圾收集运输工作。
永清固体废弃物转运站选用竖式装箱压缩工艺，日平均运输量700吨，配置7个卸料泊位、2套压缩系统，13辆转运车，24个转运容器，现代化花园式的建筑风格和国际先进的生活。
垃圾物流设备处理体系充分体现绿色、礼泰、环保的理念，不仅提升垃圾转运水平，更是庐阳区重点打造的现代化环卫实践和教育基地，对庐阳区全面提升城市管理综合水平有着重要的意义。
每天装载满满的垃圾收集车根据信号灯的指示进站成功，读卡器自动读取车辆左上角的IC卡，读取后将车辆的总控和进度数据传送至中心控制室升降杆自动放行，收集车根据前方电子屏显示的信息和中控室的外阴调度驶入卸料大厅进行合理泊位，整个过程快速而便捷，提高了作业的效率。
垃圾收集车进入制定的泊位卸料卸料槽。
围成的卸料漏斗和容器一起形成半封闭状的卸料空间，保证了收集车卸料的顺畅、彻底和快捷，更有效降低了垃圾暴露在空中的时间与面积。
每个泊位前面都有一个吸气装置，这是除尘设备，在卸料的同时打开除尘装置，气体经过统一净化后统一排放。
在垃圾装桶时，容器罐被竖直放置，垃圾靠自重即可自行下落压实，同时再操作压实器进行压实，能进一步将压实比例提高到1:2或者1:2.
5，大大增加了容器的垃圾装载能力。
这些装载垃圾的容器罐不仅受力合理，而且易于装卸料，容器罐卸料口的密封性能很好，避免了在运输过程当中垃圾污水。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.