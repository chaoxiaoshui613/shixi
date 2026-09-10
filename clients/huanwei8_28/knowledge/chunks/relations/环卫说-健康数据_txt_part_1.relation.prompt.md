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

Document: 环卫说-健康数据.txt [part 1]

Known glossary terms (extract relations ONLY between these):
  - 轨迹 — [concept] 指车辆行驶的轨迹。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象
  - 心率 — [concept] 心脏每分钟跳动的次数，作为高温敏感报警指标
  - 杨克修 — [concept] aliases=杨大姐 案例中的环卫大姐，其健康数据被分析
  - 高温作业 — [concept] 在高温环境下进行的工作

---BEGIN DOCUMENT---
# 环卫说-健康数据
欢迎大家来到本期的深度解析。
说真的，夏天我们在空调房里躲清凉的时候，外面其实有个隐形杀手正在街头游荡，而首当其冲面对他的就是咱们城市的美容师、环卫工人。
今天咱们就来好好扒一扒这个致命的高温微雪。
首先问大家一个问题，你知道致命热射病，也就是最严重的那种中暑，他的第一个症状是什么吗？
其实吧，最让人后背发凉的真相是没有症状，受害者通常根本毫无察觉，很多时候，直到他们的心血管系统已经处在崩溃的边缘，甚至身体都开始代偿衰竭了，他们才会有感觉。
这就是为什么说极端高温是一个名副其实的隐形杀手。
50°，对，你没听错，夏天的时候，环卫工人脚底下踩着的马路地表温度经翅一路狂飙到这个可怕的数字。
你可以想象一下，在这样一个简直像烤炉一样的环境里，他们不仅要暴晒8个多小时，每天还得走上1万多步。
这真的不是简单的一句今天挺热就能概括的，这完全是在挑战人体的生理极限。
更可怕的是，当人的核心体温一旦超过38°，心率可能会瞬间失控，直接突破每分钟120次。
120次啊，大家注意，这个关键点非常要命，这就意味着心脏的负荷正在急剧增加，工人的身体实际上已经被推入了一个极其危险的红区。
一旦这种严重的热负荷演变成了热射病，致死率可是高达50%以上，而且留给急救人员的黄金窗口期蛮打算也就短短30分钟。
所以说，如果还靠以前那种哎呀，等我觉得头晕不舒服了再休息的老套路，在高温作业里，那真的是在拿命开玩笑。
所以就引出了我们今天的第一部分，致命的高温威胁。
让我们来看看环卫工人的真实生理数据。
接下来是第二部分，危险的五天轨迹，咱们来仔细追踪一下，这种疲劳到底是怎么一点儿点儿累积成致命信号的。
咱们来看个真实的案例，这是环卫大姐杨克修2026年6月下旬的一份健康报告。
你看周一一切都挺平稳的，对吧，走了1万步不到，中午呢，也踏踏实实的休息了整整两个小时，所以呢，一整天下来，心率超过100的异常情况也就只出现了三次，一切都在掌控之中。
但是啊，咱们往后看，到了周三情况就不对了，工作量猛增，步数直接飙到了17000多步，最要命的组合出现了，干活这么累，可中午的午休时间竟然骤降到了短短的56分钟，身体根本没缓过来吗？
你看，心率超标的警报立马就涨到了5次。
休息不足的代价已经开始显现了，就这么高强度的硬扛着，到了周五，崩溃的临界点彻底爆发了。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.