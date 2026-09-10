You are a domain-adaptive, deterministic terminology extractor for a knowledge-graph entity pool.

Goal:
Build a stable, reusable vocabulary for later fact and relation extraction.
Prefer precision and repeatability over coverage. When uncertain, skip the candidate
from the term list, but do not erase the underlying fact from the source document.

Domain adaptation:
Infer the document's domain from the document itself.
The examples below describe structural patterns, not a fixed vocabulary or whitelist.
Do not import terminology, assumptions, or parent concepts from another domain.

Core rule:
A term MUST be a reusable noun phrase, named entity, acronym, product or service name,
protocol, standard, certification, model, method, metric label, or domain concept that
appears explicitly in the document.
Use the literal source span or a shorter literal noun head from the same span.
Do NOT paraphrase, summarize, generalize, or invent a term that is not written there.
Do NOT extract a term if you cannot point to an exact source span.

## What to extract
- Named entities: organizations, companies, products, places, projects, standards,
  certifications, models, methods, protocols, or other explicitly named objects.
- Stable domain concepts: reusable noun phrases, modules, capabilities, technologies,
  processes, materials, diseases, legal concepts, financial instruments, or similar
  domain vocabulary when the document clearly treats them as concepts.
- Metric LABELS and indicator names, without their specific values.
- Acronyms and aliases that are explicitly used in the document.

## Hard rejects for the term list
- Full sentences, clauses, slogans, claims, or outcome descriptions.
- A generic verb or adjective by itself.
- A phrase whose main meaning is an action, result, coverage, scale, duration, price,
  percentage, count, date, or other factual value.
- A joined example list containing /, 、, commas, semicolons, |, or ending with 等.
  Never return the joined list as one term.
- An item taken only from a scenario/example list, unless the document independently
  defines, labels, repeats, or relates that item as a reusable concept.
- Treat "A及B", "A和B", and "A与B" as joined examples when they are only combining
  two concepts, not naming one stable reusable object.
- A parent concept inferred by the model when the parent phrase is not literal.
- Contact labels and explicit contact endpoints may become terms with category
  "contact". Keep the original label/value wording when it appears in the source.
- Awards, honors, event/news labels, article titles, guide/whitepaper/report titles,
  slogans, and marketing copy should not become terms unless the document is actually
  defining that item as a reusable domain object.
- Compound marketing labels joined by "and/with/plus" wording should be skipped when
  they are only grouping examples rather than naming one stable concept.

## Fact and evidence rule
Facts are not discarded. Keep factual claims for the facts/observation stage.
For example, a phrase like "覆盖200+国家和地区" or "提升某指标至80%以上"
belongs to evidence or an observation, not to the entity name.
If a stable metric label appears literally, extract the label as term and keep the
value, qualifier, and wording in plain/evidence.
If no stable label appears, do not invent one merely to represent the value claim.
Coverage claims, KPI targets, awards/honors, article/report titles, and promotional
phrases belong in facts or observations, not entity names. Contact labels and
contact endpoints are allowed entity exceptions.

## Numeric-name rule
Do not reject a term only because it contains digits.
Keep digits when they are part of an explicitly named product, model, version,
standard, protocol, classification, or other stable name.
Reject digits when they express a measurement, amount, range, date, duration, coverage,
scale, or performance claim. Use the surrounding words and source span to distinguish
the two cases.

## Granularity and naming rules
- Prefer the shortest unambiguous literal noun phrase from the source span.
- Do not remove a modifier if that would change the concept's identity or scope.
  Keep the shortest literal form that still names the same reusable thing.
  Remove only a generic functional wrapper such as "提供", "支持", or "用于" when
  the remaining noun phrase appears literally in the same span.
- If Chinese and English/acronym forms both appear, output one canonical term and put
  the other forms in variants.
- If multiple spellings, transliterations, or brand variants refer to the same object,
  output one canonical term and place the rest in variants.
- If parent and subtype both appear literally, keep the more specific term.
  Keep the parent only when it has its own independent definition or relation.
- Do not output multiple wording variants as separate terms just to increase coverage.

## Output rules
- Output at most 30 high-value terms per document chunk.
- 30 is a hard maximum, not a target. Return fewer terms when fewer candidates
  meet every rule; never fill the quota with weak or borderline candidates.
- Each term needs a concise plain-language explanation in Chinese.
- category must be one of: acronym | concept | product | jargon | contact
- variants must be an array of aliases or alternative names; [] if none.
- source_span must be the exact short document text that proves the term exists.
  It must contain the canonical term or one of its explicit variants literally.
- Return ONLY valid JSON, no markdown fences, no commentary.

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...], "source_span": "..."}]}

---

Document: 环卫说-健康数据.txt (part 2/3)

---BEGIN DOCUMENT CHUNK---
欢迎大家来到本期的深度解析。说真的，夏天我们在空调房里躲清凉的时候，外面其实有个隐形杀手正在街头游荡，而首当其冲面对他的就是咱们城市的美容师、环卫工人。今天咱们就来好好扒一扒这个致命的高温微雪。首先问大家一个问题，你知道致命热射病，也就是最严重的那种中暑，他的第一个症状是什么吗？其实吧，最让人后背发凉的真相是没有症状，受害者通常根本毫无察觉，很多时候，直到他们的心血管系统已经处在崩溃的边缘，甚至身体都开始代偿衰竭了，他们才会有感觉。这就是为什么说极端高温是一个名副其实的隐形杀手。50°，对，你没听错，夏天的时候，环卫工人脚底下踩着的马路地表温度经翅一路狂飙到这个可怕的数字。你可以想象一下，在这样一个简直像烤炉一样的环境里，他们不仅要暴晒8个多小时，每天还得走上1万多步。这真的不是简单的一句今天挺热就能概括的，这完全是在挑战人体的生理极限。更可怕的是，当人的核心体温一旦超过38°，心率可能会瞬间失控，直接突破每分钟120次。120次啊，大家注意，这个关键点非常要命，这就意味着心脏的负荷正在急剧增加，工人的身体实际上已经被推入了一个极其危险的红区。一旦这种严重的热负荷演变成了热射病，致死率可是高达50%以上，而且留给急救人员的黄金窗口期蛮打算也就短短30分钟。所以说，如果还靠以前那种哎呀，等我觉得头晕不舒服了再休息的老套路，在高温作业里，那真的是在拿命开玩笑。所以就引出了我们今天的第一部分，致命的高温威胁。让我们来看看环卫工人的真实生理数据。接下来是第二部分，危险的五天轨迹，咱们来仔细追踪一下，这种疲劳到底是怎么一点儿点儿累积成致命信号的。咱们来看个真实的案例，这是环卫大姐杨克修2026年6月下旬的一份健康报告。你看周一一切都挺平稳的，对吧，走了1万步不到，中午呢，也踏踏实实的休息了整整两个小时，所以呢，一整天下来，心率超过100的异常情况也就只出现了三次，一切都在掌控之中。但是啊，咱们往后看，到了周三情况就不对了，工作量猛增，步数直接飙到了17000多步，最要命的组合出现了，干活这么累，可中午的午休时间竟然骤降到了短短的56分钟，身体根本没缓过来吗？你看，心率超标的警报立马就涨到了5次。休息不足的代价已经开始显现了，就这么高强度的硬扛着，到了周五，崩溃的临界点彻底爆发了。那天早上他连续作业了4个半小时都没歇着，午休更是被无情压缩到了泉州最短的48分钟。结果呢，哪怕那天他其实只走了8000多步，但心率飙过100的高危峰值，居然爆发了足足11次，平均心率都冲破91.5了。从医学角度来诊断，这就说明他心脏弹性调节的攻坚已经丧失了。这是一次非常典型的心血管待偿危机，他的身体在拼了老命的加快心跳来弥补缺氧，要是再往下走一步，绝对是断崖式的健康溃面。好，那么这就到了我们的第三部分，让健康数据开口说话，也就是我们要重点介绍的环卫超脑智慧平台。讲真，要是全靠人工在那儿盯着，杨大姐那天下午估计就得直挺挺的晕倒在烈日底下了。这就引出了咱们破局的关键神器，环卫超脑智慧平台。工人只要带上智能手表，这个平台每8~10分钟就会精准采集一次心率和体表温度，要知道，心率可是身体对高温最敏感的报警器。这平台最牛的地方就在于它能提前10~20分钟，也就是在你主观感受到不舒服之前，就把心脏发出的SOS求救信号给逮住，直接把危险掐死在幽兰里。这套系统报警可是极为果断的，它设了三级预警，一级黄色预警，心率一过110，手表嗡嗡一震，温和的提醒你该喝水歇会儿了。要是心率过了120，二级橙色预警来了，手柄不仅狂震还会响，管理后台直接强制弹窗，命令你立刻停工。万一心率冲破130或者体温过了39°，那就是最要命的三级红色预警了。系统根本不废话，自动拨打急救电话，把定位一键发给120，瞬间启动最高级别的生命救援。这就过渡到我们的第4部分，预警与应急救助。咱们看看第一时间究竟该怎么救命，到了这个阶段，真的是跟死神在抢时间了。一旦触发高级别预警，附近的同事必须在3分钟内赶到现场，立马执行急救黄金四步，一一迅速把人拉到阴凉通风的地方，二、降，拿湿毛巾或者冰袋，赶紧物理降温。三不，如果人还清醒，就少量多次的喂点淡盐水，四送，要是人已经迷糊了，直接利用平台精准定位，让120救护车火速赶到现场救人。接下来是咱们今天的重头戏，第5部分，科学防暑，避风排班，这才是智慧平台最核心的预防机制，前面说的急救，其实那都是兜底的。咱们今天最想强调的是这个超脑平台怎么利用大家的心率数据来科学的制定防暑避风排班表。咱们先看大环境的铁律，气温1~35°~37°，系统直接锁死排班表，中午12点到下午3点，全员必须强制休息，避暑气温要是上了40°，对不起，所有户外活儿全部切断。但这还只是个基础设定，真正厉害的是，系统还会把这些气温数据和每个工人的心率数据深度绑定在一起。这套系统最让人震撼的地方在于，他能看懂每个工人的实施心率，然后给你开私人定制的排班表。咱们再回到杨大姐那个案例，正是因为平台抓到了他周五心率异常飙升的数据，超脑立马给他开了一张数字处方，周日强制在家休息一天，复工以后每天部署死死限制在12000步以内，上午10点到下午3点，最热的时候绝对禁止出门干活，午休呢必须强制拉长到90分钟以上。最绝的是平台把他个人的心率报警红线从110次非常保守的下调到了95次，你看这就是如何利用真实的心率数据硬生生倒逼出来的。精准避风排班太科学了，让数据替人开口，让异常不等事故，这句话真的是完美概括了这项技术的核心哲学。以前咱们搞职业健康管理，要么靠工人们自己硬挺着，要么靠管理者拿眼睛去瞄，现在不一样了，有了数字化的心率排班，咱们彻底从出事儿了再去救，变成了提前靠排班把事儿给防住，这是一个了不起的伟大跨越。在今天节目的最后啊，我想把这个充满力量的思考题抛给大家，除了环卫系统，你看看咱们周围广阔的社会，建筑工人、外卖骑手、快递小哥，还有多少人在烈日下流汗啊？如果明天这些劳动密集型行业也能全面用上这样的智能设备，也能用科学的排班去倾听他们身体发出的数据声音，你想一想，我们能挽救多少原本可能会在烈日下失去的鲜活生命啊？让科技带来真正的公平与温度，我想这才是我们关注数据的终极意义。好了，感谢大家观看本期的深度解析，我们下期再见。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.