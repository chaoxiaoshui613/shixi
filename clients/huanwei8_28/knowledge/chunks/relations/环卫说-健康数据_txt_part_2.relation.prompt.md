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

Document: 环卫说-健康数据.txt [part 2]

Known glossary terms (extract relations ONLY between these):
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 智慧化环卫平台 — [product] aliases=数字化平台,智慧平台 用于环卫管理的信息化平台，整合数据展示与作业管理功能
  - 智能手表 — [product] 工人佩戴的用于采集心率和体表温度的穿戴设备
  - 心率 — [concept] 心脏每分钟跳动的次数，作为高温敏感报警指标
  - 体表温度 — [concept] 身体表面的温度，平台采集的指标之一
  - 三级预警 — [concept] 平台设置的三级预警机制，包括黄、橙、红三级
  - 黄色预警 — [concept] 一级预警，心率超过110时触发
  - 橙色预警 — [concept] 二级预警，心率超过120时触发
  - 红色预警 — [concept] 三级预警，心率超过130或体温超过39度时触发
  - 急救黄金四步 — [concept] 急救的四个步骤：拉、降、不、送
  - 避风排班 — [concept] aliases=防暑避风排班表 根据高温和心率数据制定的防暑排班方式
  - 心血管待偿危机 — [concept] 心脏代偿功能衰竭导致的健康危机
  - 杨克修 — [concept] aliases=杨大姐 案例中的环卫大姐，其健康数据被分析
  - 诊断 — [concept] 对告警信息进行诊断的过程

---BEGIN DOCUMENT---
# 环卫说-健康数据
上文：的56分钟，身体根本没缓过来吗？
你看，心率超标的警报立马就涨到了5次。
休息不足的代价已经开始显现了，就这么高强度的硬扛着，到了周五，崩溃的临界点彻底爆发了。
那天早上他连续作业了4个半小时都没歇着，午休更是被无情压缩到了泉州最短的48分钟。
结果呢，哪怕那天他其实只走了8000多步，但心率飙过100的高危峰值，居然爆发了足足11次，平均心率都冲破91.
5了。
从医学角度来诊断，这就说明他心脏弹性调节的攻坚已经丧失了。
这是一次非常典型的心血管待偿危机，他的身体在拼了老命的加快心跳来弥补缺氧，要是再往下走一步，绝对是断崖式的健康溃面。
好，那么这就到了我们的第三部分，让健康数据开口说话，也就是我们要重点介绍的环卫超脑智慧平台。
讲真，要是全靠人工在那儿盯着，杨大姐那天下午估计就得直挺挺的晕倒在烈日底下了。
这就引出了咱们破局的关键神器，环卫超脑智慧平台。
工人只要带上智能手表，这个平台每8~10分钟就会精准采集一次心率和体表温度，要知道，心率可是身体对高温最敏感的报警器。
这平台最牛的地方就在于它能提前10~20分钟，也就是在你主观感受到不舒服之前，就把心脏发出的SOS求救信号给逮住，直接把危险掐死在幽兰里。
这套系统报警可是极为果断的，它设了三级预警，一级黄色预警，心率一过110，手表嗡嗡一震，温和的提醒你该喝水歇会儿了。
要是心率过了120，二级橙色预警来了，手柄不仅狂震还会响，管理后台直接强制弹窗，命令你立刻停工。
万一心率冲破130或者体温过了39°，那就是最要命的三级红色预警了。
系统根本不废话，自动拨打急救电话，把定位一键发给120，瞬间启动最高级别的生命救援。
这就过渡到我们的第4部分，预警与应急救助。
咱们看看第一时间究竟该怎么救命，到了这个阶段，真的是跟死神在抢时间了。
一旦触发高级别预警，附近的同事必须在3分钟内赶到现场，立马执行急救黄金四步，一一迅速把人拉到阴凉通风的地方，二、降，拿湿毛巾或者冰袋，赶紧物理降温。
三不，如果人还清醒，就少量多次的喂点淡盐水，四送，要是人已经迷糊了，直接利用平台精准定位，让120救护车火速赶到现场救人。
接下来是咱们今天的重头戏，第5部分，科学防暑，避风排班，这才是智慧平台最核心的预防机制，前面说的急救，其实那都是兜底的。
咱们今天最想强调的是这个超脑平台怎么利用大家的心率数据来科学的制定防暑避风排班表。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.