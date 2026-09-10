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

Document: 白山YUNDUN安全服务整体介绍.pdf (part 4/6)

---BEGIN DOCUMENT CHUNK---
攻击类型为网站入侵；攻击描述为网站系统入侵；攻击危害为大；攻击影响为高。
攻击类型为网站钓鱼；攻击描述为假冒网站钓鱼构造攻击；攻击危害为大；攻击影响为高。
攻击类型为病毒木马传播；攻击描述为病毒木马传播；攻击危害为大；攻击影响为高。
攻击类型为社工攻击；攻击描述为社会工程学攻击；攻击危害为中；攻击影响为中。

## 某国企集团 企集团
为了顺利进行二十大的网络安全保障，在22年网络安全宣传周期间，组织应急演练服务。模拟网络攻防场景，帮助安全人员了解常见的攻防流程，提高操作人员应急处理能力，熟悉问题排查、恢复、流程，降低真实事件中的应急处理时间，减少真实事件所产生的风险，同时可在演练的过程发现并完善应急处理机制。

## 客户挑战
• 客户为集团企业，有较多二三级子公司，安全事件管理不统一，存在安全事件定义不标准、上报不及时、处理不快速、分析不到位、总结不彻底等问题。客户收益
• 沉淀了一套可行性强的安全事件应急处置流程，对各类攻击类型的事件应急方法进行了梳理和实操演练，提升了集团安全意识及安全规范。

## 客户背景
• 面对日益增加的假冒欺诈威胁，有必要建立主动反网络钓鱼的机制，为及时发现和停止各类恶意的线上渠道假冒欺诈行为，保证服务客户的用户信息和资金安全，避免因假冒欺诈事件导致服务客户信用声誉受损，由事后被动处置向事前和事中主动控制转变，同时满足行业监管部门的相关规范文件要求。

## 客户需求
监测需求
• 对互联网网站实施主动的假冒钓鱼网站侦测；对公开渠道的应用商店、下载站、分发平台等实施监测，并覆盖国内外的主要APP；商店市场、对微信公众号、支付宝生活号、微博博客账号、抖音快手账号等互联网信息发布和服务平台进行监测。
关停需求
• 境内假冒网站平均1天内关停，境外假冒网站平均2天内关停，仿冒App平均2天内关停，钓鱼公众号平均3天内冻结。
相关产品：钓鱼网站监测、仿冒App及公众号监测、钓鱼关停、7\*24小时专家服务… …

## 关键实施成果
安全事故
0次
钓鱼网站处置
取证封停
事件通知
1小时内
安全服务
7\*24小时不间断

## 安全事件评估
•授权委托
•5分钟响应
•评估影响
•恢复目标

## 安全事件分析
•分析原因
•还原攻击路径

## 安全事件处理
•恢复系统
•消除威胁

## 应急服务总结汇报
•总结结果
•安全加固

## 安全事件
• 内部服务器中挖矿病毒，找不到攻击路径，存在横向蔓延可能，甚至危害整个内网

## 应急响应服务收益
• 半天内确认攻击路径，明确病毒类型和影响面
• 一天内进行威胁消除
• 事后通过脆弱性检查，发现高中危漏洞\*13个，完成辅导加固

## 安全事件
• 学员信息泄露，大量学员遭受恶意诈骗，影响品牌口碑

## 应急响应服务收益
• 在几十个系统中，2小时定位到可疑泄露点，半天内进行有效封堵
• 1天内完成复杂系统架构梳理和攻击面盘点，辅导客户持续安全加固

## 01.脆弱性挖掘
• 暴露面梳理
• 漏洞挖掘
• 渗透测试
• 安全巡检

## 04.战后总结
• 总结报告
• 安全加固

## 02.战前巩固
• 应急演练
• 安全意识培训
• 安全加固

## 03.战时重保
• 驻场服务
• 7\*24重保服务

## 客户要求
• 作为核心外网防护角色，需确保展会期间无安全事故发生

## 重保服务收益
• 事前通过渗透测试，发现威胁8处，并辅导完成加固
• 共检测到恶意扫描攻击7000余次
• 共封禁IP200余个
• 零安全事故

## 客户要求
• HVV保障，保障防守成功

## 重保服务收益
• 通过安全培训强化员工安全意识
提前检测到弱口令问题30余处、高中危漏洞10余个、暴露资产10余个
• 15天值守，完成溯源应急12次，成功完成防守

## 关于白山云科技
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。

## 0地办公
贵阳（总部） 上海（YUNDUN）北京、厦门、深圳、广州、成都、长沙、西雅图、新加坡
510+
已提交专利申请
270+
已获得专利
80+
计算机软件著作权
2017年，白山云被认定为国家高新技术企业白山云为开源数据可视化套件Grafana贡献核心代码

## 参与行业机构、协会
CMMI(软件能力成熟度模型)三级

## 国家信息安全等级保护三级认证
可信云认证
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.