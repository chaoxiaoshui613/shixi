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

Document: 解读车辆AI安全系统.txt [part 2]

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 对讲 — [concept] 实时视频功能的特点之一，用于与驾驶员实时沟通
  - 疲劳驾驶 — [concept] 驾驶行为中的一种危险状态
  - 安全监控界面 — [concept] aliases=安全管理界面 平台中用于监控安全的界面
  - 告警信息 — [concept] 系统生成的告警信息
  - 报警处理 — [concept] 对告警信息进行处理的操作
  - 消息模板 — [concept] 预设的消息模板
  - 语音下发 — [concept] 通过语音下发指令的功能
  - TDS技术 — [concept] 用于语音播报的技术
  - 车载对讲机 — [product] 用于车内通信的对讲设备
  - 数据分析 — [concept] 对数据进行分析的过程
  - 诊断 — [concept] 对告警信息进行诊断的过程
  - 安全培训 — [concept] 针对驾驶员的安全培训
  - 批评教育 — [concept] 针对驾驶员的批评教育

---BEGIN DOCUMENT---
# 解读车辆AI安全系统
上文：事故就是藏本忠孝。
上面我说了3个最实用的环卫车辆安全解决方案。
有了高性能的软硬件，要想打造一个零事故率的环卫车队，那这就需要一个一套好的平台和好的管理制度。
那现在我给大家演示一下平台的操作，嗯，虽然这也是多余的，因为平台界面非常简单易用，但是它太好用了，我忍不住要给要给你介绍一下，首先我们看到的就是安全监控界面啊，这个界面主要针对的是适中管控。
我们知道传统的监控要通过调取视频来检查驾驶员是否存在安全问题，呃，根本没有办法全覆盖。
有了AI安全系统之后呢？
当车辆发生异常或危险驾驶行为的时候。
将自动把这个安全监呃监控界面上显示呃，告警信息，嗯，例如我们现在来点击屏幕中的任意一台车，在屏幕右边就会出现这台车最近几条告警信息。
监控员可以播放视频，查看图片。
来诊断是否需要介入，如果要介入处理，可以点击报警处理。
选择事先设置好的消息模板。
也可以自己输入文字。
选择语音下发。
一键处理。
此时驾驶室就会收呃接收到语音播报，提醒驾驶员这里采用的是TDS技术，语音清晰流畅，也可以用车载对讲机进行喊话。
如果要想打造零事故，离不开事后管理，事后管理离不开数据分析和诊断。
那现在我们进入的是安全管理的界面，来看一看如何做诊断和分析。
那我们可以选择时间，比如最近2天。
点击查询。
会显示出最近两天的全部告警信息。
我们点击其中一条信息。
嗯，查看视频图片，定位速度等信息来诊断是否有严重的违规行为。
嗯，比如我们现在看到这条是系统判定为疲劳驾驶的事件，经过诊断可以判定这确实属于疲劳驾驶，在查询按钮的后面。
导出Excel表格进行分析，找出共性问题和个性问题。
对于共性的问题，可以组织驾驶员进行安全培训。
对于个性的问题，可以对驾驶员进行批评教育。
经过一段时间的整改，可以对管理成效进行进行评估。
例如，对上月和本月数据进行对比，可以看到变化趋势。
那这些行为有没有去改进？
以上我们对环卫车辆AI安全系统的软硬件进行了初步介绍，更丰富的平台功能期待大家进行探索。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.