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

Document: 0913环卫基地宣传片.txt [part 2]

Known glossary terms (extract relations ONLY between these):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 庐阳区 — [concept] 合肥市的核心城区，文档描述其文化深厚
  - 庐阳区城市管理局生活废弃物转运管理中心 — [product] aliases=转运中心 负责庐阳区生活垃圾转运的管理机构
  - 永清固体废弃物转运站 — [product] aliases=永清站 安徽省第一、华东一流的垃圾转运站，承担全区近90%生活垃圾收集运输
  - 转运车 — [concept] 用于运输垃圾容器的车辆
  - 中央控制系统 — [concept] aliases=中控室 控制中转站各项运营工作的计算机系统
  - 摄像监控系统 — [concept] 用于监控中转站运营的摄像系统
  - 生物除臭技术 — [concept] 利用生物方法分解气味分子的除臭技术
  - 除臭装置 — [concept] 用于消除臭味的设备
  - 生活垃圾焚烧厂 — [concept] 处理生活垃圾的焚烧设施
  - 垃圾转运 — [concept] aliases=垃圾运输 业务领域，指垃圾转运环节
  - 无害化 — [concept] 对垃圾进行无害处理的概念。

---BEGIN DOCUMENT---
# 0913环卫基地宣传片
上文：2或者1:2.
5，大大增加了容器的垃圾装载能力。
这些装载垃圾的容器罐不仅受力合理，而且易于装卸料，容器罐卸料口的密封性能很好，避免了在运输过程当中垃圾污水。
泄漏的烦恼当垃圾满载容器之后，这些配备有特种钢丝牵引机构的大型转运车，通过钢丝牵引机构把容器取出泊位，背上车身尸往生活垃圾焚烧厂进行集中处置，变废为宝。
在永清固体废弃物转运袋内，无论是从垃圾收集车的称重计量到空容器装料准备，还是从垃圾卸料压缩到满载容器装车，整个工艺流程都紧密而又连贯。
而确保这些操作一气呵成的是被誉为中转站心脏地带的计算机中央控制系统和摄像监控系统，他们将中转站的各项运营工作编排监控的井然有序，效率颇高，工作人员只需通过电脑就可以对所有流程进行控序。
值得注意的是，与以往老式的气味覆盖法不同，永清站现在使用的除臭装置是用当前最先进的生物除臭技术分解气味分子，这就从根本上杜绝了臭味的散发。
这个除臭装置也同样由我们的中控室操作，当所有垃圾运输完毕后，中控室只要轻轻点击鼠标，卸料大厅上方的喷头就会喷洒除臭剂。
在中控室我们可以很清楚的浏览整个垃圾运输过程。
庐阳区城市管理局生活废弃物转运管理中心的建成和运行，为庐阳区生活垃圾无害化处置提供了有效的保障，为合肥城市环境事业的发展注入了新的生机与活力。
城市让生活更美好，环境让生活。
更和谐。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.