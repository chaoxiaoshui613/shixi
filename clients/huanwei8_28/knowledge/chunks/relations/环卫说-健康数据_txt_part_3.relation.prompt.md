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

Document: 环卫说-健康数据.txt [part 3]

Known glossary terms (extract relations ONLY between these):
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 智慧化环卫平台 — [product] aliases=数字化平台,智慧平台 用于环卫管理的信息化平台，整合数据展示与作业管理功能
  - 心率 — [concept] 心脏每分钟跳动的次数，作为高温敏感报警指标
  - 避风排班 — [concept] aliases=防暑避风排班表 根据高温和心率数据制定的防暑排班方式
  - 数字处方 — [concept] 平台根据个人数据生成的个性化健康管理方案
  - 杨克修 — [concept] aliases=杨大姐 案例中的环卫大姐，其健康数据被分析
  - 心率报警红线 — [concept] 个人心率报警的阈值设定
  - 职业健康管理 — [concept] 对职业人群健康进行管理的领域
  - 劳动密集型行业 — [concept] 依赖大量劳动力的行业，如建筑、外卖等

---BEGIN DOCUMENT---
# 环卫说-健康数据
上文：，避风排班，这才是智慧平台最核心的预防机制，前面说的急救，其实那都是兜底的。
咱们今天最想强调的是这个超脑平台怎么利用大家的心率数据来科学的制定防暑避风排班表。
咱们先看大环境的铁律，气温1~35°~37°，系统直接锁死排班表，中午12点到下午3点，全员必须强制休息，避暑气温要是上了40°，对不起，所有户外活儿全部切断。
但这还只是个基础设定，真正厉害的是，系统还会把这些气温数据和每个工人的心率数据深度绑定在一起。
这套系统最让人震撼的地方在于，他能看懂每个工人的实施心率，然后给你开私人定制的排班表。
咱们再回到杨大姐那个案例，正是因为平台抓到了他周五心率异常飙升的数据，超脑立马给他开了一张数字处方，周日强制在家休息一天，复工以后每天部署死死限制在12000步以内，上午10点到下午3点，最热的时候绝对禁止出门干活，午休呢必须强制拉长到90分钟以上。
最绝的是平台把他个人的心率报警红线从110次非常保守的下调到了95次，你看这就是如何利用真实的心率数据硬生生倒逼出来的。
精准避风排班太科学了，让数据替人开口，让异常不等事故，这句话真的是完美概括了这项技术的核心哲学。
以前咱们搞职业健康管理，要么靠工人们自己硬挺着，要么靠管理者拿眼睛去瞄，现在不一样了，有了数字化的心率排班，咱们彻底从出事儿了再去救，变成了提前靠排班把事儿给防住，这是一个了不起的伟大跨越。
在今天节目的最后啊，我想把这个充满力量的思考题抛给大家，除了环卫系统，你看看咱们周围广阔的社会，建筑工人、外卖骑手、快递小哥，还有多少人在烈日下流汗啊？
如果明天这些劳动密集型行业也能全面用上这样的智能设备，也能用科学的排班去倾听他们身体发出的数据声音，你想一想，我们能挽救多少原本可能会在烈日下失去的鲜活生命啊？
让科技带来真正的公平与温度，我想这才是我们关注数据的终极意义。
好了，感谢大家观看本期的深度解析，我们下期再见。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.