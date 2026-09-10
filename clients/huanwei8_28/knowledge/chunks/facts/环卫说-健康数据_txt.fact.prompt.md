You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 环卫说-健康数据.txt

Known glossary terms (reference these as subjects):
  - 环卫超脑智慧平台 — [product] aliases=环卫超脑,环卫超脑V1.4,超脑平台 利用智能手表采集心率和体表温度，实现高温预警和科学排班的智慧平台。
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 轨迹 — [concept] 车辆行驶的路径记录。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，是高温作业的主要暴露群体。
  - 智能手表 — [product] 工人佩戴的可穿戴设备，用于实时采集心率和体表温度。
  - 心率 — [concept] 心脏每分钟跳动的次数，是高温预警的关键生理指标。
  - 体表温度 — [concept] 身体表面的温度，用于监测高温环境下的热负荷。
  - 三级预警 — [concept] 平台设置的三级预警机制，包括黄色、橙色和红色预警。
  - 黄色预警 — [concept] aliases=一级黄色预警 一级预警，心率超过110时触发，提醒工人休息补水。
  - 橙色预警 — [concept] aliases=二级橙色预警 二级预警，心率超过120时触发，强制停工。
  - 红色预警 — [concept] aliases=三级红色预警 三级预警，心率超过130或体温超过39°时触发，自动拨打急救电话。
  - 急救黄金四步 — [concept] 高温急救的四个步骤：拉、降、不、送，用于现场急救。
  - 避风排班 — [concept] aliases=防暑避风排班 根据气温和心率数据科学制定排班，避免高温时段作业。
  - 数字处方 — [concept] 平台根据个人心率数据生成的个性化休息和作业限制方案。
  - 心率报警红线 — [concept] 个人心率预警阈值，可动态调整以提前预警。
  - 心血管代偿危机 — [concept] aliases=心血管待偿危机 心脏通过加快心跳弥补缺氧的生理状态，是热射病的前兆。
  - 高温微雪 — [jargon] 文中对极端高温的比喻性称呼，指其隐蔽而致命。
  - 隐形杀手 — [jargon] 对极端高温的比喻，强调其无预警的致命性。
  - 杨克修 — [concept] aliases=杨大姐 案例中的环卫工人，其健康数据用于分析高温风险。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 环卫说-健康数据
欢迎大家来到本期的深度解析。说真的，夏天我们在空调房里躲清凉的时候，外面其实有个隐形杀手正在街头游荡，而首当其冲面对他的就是咱们城市的美容师、环卫工人。今天咱们就来好好扒一扒这个致命的高温微雪。首先问大家一个问题，你知道致命热射病，也就是最严重的那种中暑，他的第一个症状是什么吗？其实吧，最让人后背发凉的真相是没有症状，受害者通常根本毫无察觉，很多时候，直到他们的心血管系统已经处在崩溃的边缘，甚至身体都开始代偿衰竭了，他们才会有感觉。这就是为什么说极端高温是一个名副其实的隐形杀手。50°，对，你没听错，夏天的时候，环卫工人脚底下踩着的马路地表温度经翅一路狂飙到这个可怕的数字。你可以想象一下，在这样一个简直像烤炉一样的环境里，他们不仅要暴晒8个多小时，每天还得走上1万多步。这真的不是简单的一句今天挺热就能概括的，这完全是在挑战人体的生理极限。更可怕的是，当人的核心体温一旦超过38°，心率可能会瞬间失控，直接突破每分钟120次。120次啊，大家注意，这个关键点非常要命，这就意味着心脏的负荷正在急剧增加，工人的身体实际上已经被推入了一个极其危险的红区。一旦这种严重的热负荷演变成了热射病，致死率可是高达50%以上，而且留给急救人员的黄金窗口期蛮打算也就短短30分钟。所以说，如果还靠以前那种哎呀，等我觉得头晕不舒服了再休息的老套路，在高温作业里，那真的是在拿命开玩笑。所以就引出了我们今天的第一部分，致命的高温威胁。让我们来看看环卫工人的真实生理数据。接下来是第二部分，危险的五天轨迹，咱们来仔细追踪一下，这种疲劳到底是怎么一点儿点儿累积成致命信号的。咱们来看个真实的案例，这是环卫大姐杨克修2026年6月下旬的一份健康报告。你看周一一切都挺平稳的，对吧，走了1万步不到，中午呢，也踏踏实实的休息了整整两个小时，所以呢，一整天下来，心率超过100的异常情况也就只出现了三次，一切都在掌控之中。但是啊，咱们往后看，到了周三情况就不对了，工作量猛增，步数直接飙到了17000多步，最要命的组合出现了，干活这么累，可中午的午休时间竟然骤降到了短短的56分钟，身体根本没缓过来吗？你看，心率超标的警报立马就涨到了5次。休息不足的代价已经开始显现了，就这么高强度的硬扛着，到了周五，崩溃的临界点彻底爆发了。那天早上他连续作业了4个半小时都没歇着，午休更是被无情压缩到了泉州最短的48分钟。结果呢，哪怕那天他其实只走了8000多步，但心率飙过100的高危峰值，居然爆发了足足11次，平均心率都冲破91.5了。从医学角度来诊断，这就说明他心脏弹性调节的攻坚已经丧失了。这是一次非常典型的心血管待偿危机，他的身体在拼了老命的加快心跳来弥补缺氧，要是再往下走一步，绝对是断崖式的健康溃面。好，那么这就到了我们的第三部分，让健康数据开口说话，也就是我们要重点介绍的环卫超脑智慧平台。讲真，要是全靠人工在那儿盯着，杨大姐那天下午估计就得直挺挺的晕倒在烈日底下了。这就引出了咱们破局的关键神器，环卫超脑智慧平台。工人只要带上智能手表，这个平台每8~10分钟就会精准采集一次心率和体表温度，要知道，心率可是身体对高温最敏感的报警器。这平台最牛的地方就在于它能提前10~20分钟，也就是在你主观感受到不舒服之前，就把心脏发出的SOS求救信号给逮住，直接把危险掐死在幽兰里。这套系统报警可是极为果断的，它设了三级预警，一级黄色预警，心率一过110，手表嗡嗡一震，温和的提醒你该喝水歇会儿了。要是心率过了120，二级橙色预警来了，手柄不仅狂震还会响，管理后台直接强制弹窗，命令你立刻停工。万一心率冲破130或者体温过了39°，那就是最要命的三级红色预警了。系统根本不废话，自动拨打急救电话，把定位一键发给120，瞬间启动最高级别的生命救援。这就过渡到我们的第4部分，预警与应急救助。咱们看看第一时间究竟该怎么救命，到了这个阶段，真的是跟死神在抢时间了。一旦触发高级别预警，附近的同事必须在3分钟内赶到现场，立马执行急救黄金四步，一一迅速把人拉到阴凉通风的地方，二、降，拿湿毛巾或者冰袋，赶紧物理降温。三不，如果人还清醒，就少量多次的喂点淡盐水，四送，要是人已经迷糊了，直接利用平台精准定位，让120救护车火速赶到现场救人。接下来是咱们今天的重头戏，第5部分，科学防暑，避风排班，这才是智慧平台最核心的预防机制，前面说的急救，其实那都是兜底的。咱们今天最想强调的是这个超脑平台怎么利用大家的心率数据来科学的制定防暑避风排班表。咱们先看大环境的铁律，气温1~35°~37°，系统直接锁死排班表，中午12点到下午3点，全员必须强制休息，避暑气温要是上了40°，对不起，所有户外活儿全部切断。但这还只是个基础设定，真正厉害的是，系统还会把这些气温数据和每个工人的心率数据深度绑定在一起。这套系统最让人震撼的地方在于，他能看懂每个工人的实施心率，然后给你开私人定制的排班表。咱们再回到杨大姐那个案例，正是因为平台抓到了他周五心率异常飙升的数据，超脑立马给他开了一张数字处方，周日强制在家休息一天，复工以后每天部署死死限制在12000步以内，上午10点到下午3点，最热的时候绝对禁止出门干活，午休呢必须强制拉长到90分钟以上。最绝的是平台把他个人的心率报警红线从110次非常保守的下调到了95次，你看这就是如何利用真实的心率数据硬生生倒逼出来的。精准避风排班太科学了，让数据替人开口，让异常不等事故，这句话真的是完美概括了这项技术的核心哲学。以前咱们搞职业健康管理，要么靠工人们自己硬挺着，要么靠管理者拿眼睛去瞄，现在不一样了，有了数字化的心率排班，咱们彻底从出事儿了再去救，变成了提前靠排班把事儿给防住，这是一个了不起的伟大跨越。在今天节目的最后啊，我想把这个充满力量的思考题抛给大家，除了环卫系统，你看看咱们周围广阔的社会，建筑工人、外卖骑手、快递小哥，还有多少人在烈日下流汗啊？如果明天这些劳动密集型行业也能全面用上这样的智能设备，也能用科学的排班去倾听他们身体发出的数据声音，你想一想，我们能挽救多少原本可能会在烈日下失去的鲜活生命啊？让科技带来真正的公平与温度，我想这才是我们关注数据的终极意义。好了，感谢大家观看本期的深度解析，我们下期再见。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.