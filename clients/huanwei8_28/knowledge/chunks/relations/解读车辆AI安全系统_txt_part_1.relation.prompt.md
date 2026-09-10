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

Document: 解读车辆AI安全系统.txt [part 1]

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 驾驶行为分析 — [concept] aliases=DSM,DSM价值行为分析,DSM驾驶行为分析 实时视频功能的特点之一，用于分析驾驶员工作状态
  - 环卫车辆AR安全系统 — [product] aliases=AR主动安全系统 专为环卫场景定制的AR主动安全系统产品
  - AR算法芯片 — [product] 用于运行AR算法的硬件芯片
  - 行车安全AI算法 — [concept] 为环卫定制的行车安全人工智能算法
  - 安全监控平台 — [product] 用于监控车辆安全的软件平台
  - 车辆安全管理系统 — [product] 用于车辆安全管理的系统
  - 疲劳驾驶 — [concept] 驾驶行为中的一种危险状态
  - 分神 — [concept] 驾驶时注意力分散的行为
  - 打瞌睡 — [concept] 驾驶时打瞌睡的行为
  - BSD — [acronym] aliases=BSD侧方盲区告警 侧方盲区告警功能的缩写
  - BSD摄像头 — [product] 用于侧方盲区监控的摄像头
  - A大s — [acronym] aliases=A大s功能 可能指ADAS（高级驾驶辅助系统）的误写或变体
  - 玩手机 — [contact] 驾驶时使用手机的行为

---BEGIN DOCUMENT---
# 解读车辆AI安全系统
今天由我来介绍环卫车辆AR安全系统，这是一款专门为环卫场景定制的AR主动安全系统。
一个产品要从三个方面来评价，呃，一是硬件，二是软件，三是平台。
我们的硬件采用强劲的AR算法芯片来运行。
内置软件是为环卫定制的行车安全AI算法，搭配安全监控平台一起使用，那现在在后装市场里已经是最好用的车辆安全管理系统了。
现在我分别从硬件、软件和平台应用三个方面来介绍。
首先来介绍一下DSM价值行为分析。
那DSM驾驶行为分析功能是我们最重要的亮点之一。
据交通部的数据显示，80%的交通事故都是由疲劳驾驶引起的。
这是一个非常严峻的问题，而我们的DSM算法能够精准的识别疲劳驾驶、分神、玩手机、打瞌睡等问题。
这样能够有效减少疲劳驾驶带来的安全隐患。
针对环卫场景，我们是最精准的，比如行业水平是2.
5，我们做到3.
5。
能够精准识别。
司机扭头看后视镜。
司机眼睛小。
减少误报。
呃，来降低干扰。
其次，我们的BSD侧方盲区告警，嗯，这是反应最快的。
一般的做法是通过高音喇叭提醒行人或非机动车，然而他们并不理会，事故照样会发生。
那现在我们结合环卫车的特点。
以极快的速度提醒驾驶员。
我们的软件加上高性能的硬件。
反应速度非常快，发现盲区，有行人第一时间提醒驾驶员，嗯，比如说图片抓拍是0.
5秒，我们提醒驾驶员的速度比图片抓拍的还要快。
那这么做的好处是避免交通事故的发生？
那通过我们的实际调研，BSD摄像功能是最受驾驶员欢迎的，嗯，在下雨天的时候，驾驶员看不到两侧。
我们的呃BSD摄像头就完美的解决了。
最后说一下A大s功能，嗯，不得不说这是一个完全没有用的功能，虽然我们已经把A大s功能做到最好了，我仍然说它是最没用的功能。
嗯，驾驶员也会这么认为的，嗯，比如说变换车道，有人超车，前车距离过近。
车前方有行人或非机动车，这些报警，嗯，那这些报警，呃，驾驶员肉眼都可以看得到。
可是我们还是把这些功能做到最好了，因为我们相信哪怕是万分之一的概率。
A大4提醒了驾驶员，避免了一场事故就能挽救一个家庭，嗯，就能挽救一条生命。
这也是我们坚持的理念，为客户提供更智慧、更安全的行车环境，零事故就是藏本忠孝。
上面我说了3个最实用的环卫车辆安全解决方案。
有了高性能的软硬件，要想打造一个零事故率的环卫车队，那这就需要一个一套好的平台和好的管理制度。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.