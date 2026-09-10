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

Document: 白山YUNDUN安全服务整体介绍.pdf (part 3/6)

---BEGIN DOCUMENT CHUNK---
协助组织确定保障范围与目标，建立保障队伍，制定方案

## 资产评估
多维度风险评估，重点开展资产梳理、漏洞扫描、基线检查、渗透测试等，减少安全隐患

## 应急演练
支持定制化的红蓝对抗，发现重保的安全不足之处，及时加固处理
永久在线

## 事中检测防御 － 攻击防得住
·远程/现场值守
·资深专家实时应急响应
·健康监控
·每日域名巡检
·日报发送
•CC/DDos防御
·威胁态势感知，主动防御
·备源保护
·7x24小时监测、通告和处置 ·不良内容快速处置，毫秒级生效

## 事后总结加固 － 管理有提升
专家组织攻防演练、回溯总结，回湖事前事中各环节，形成服务报告
对重保期间暴露的已经修复的问题进行总结，提出根本性的解决方案

## 专业的保障团队：
安全交付团队、安全监测团队、安全专家团队、应急处置团队，实时调优防护策略，7\*24小时快速处置突发安全事件。

## 丰富的服务经验：
零事故，圆满完成多项世界级、国家级的重要活动安全保障工作，在应急响应、红蓝对抗、企业安全建设等方向均有深入研究。

## 完善的保障体系：
事前准备、事中应对、事后总结，人机联动，多层次开展保障工作。
在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散

## 事前预案
》
为潜在安全事件做充分的盘点，并指定有效的应急预案
对应急预案进行演练，验证预案的有效性，锻炼内外部组织和人员的应急机制

## 事中 响应
 情况评估、攻击检测
 攻击抑制和根除
 系统恢复和取证
 事件定级和取证

## 事后加固
安全事件处理完毕后，根据汇总的信息进行总结复盘，输出《应急响应服务报告》，提出安全加固提升建议
安全事件发生的一个重要诱因就是员工缺少足够的信息安全意识和防范观念，通过一站式安全意识培训和钓鱼演练，提升员工自我安全意识认知能力
模拟钓鱼海报、手册安全宣传日、周、月活动流程
屏保易拉宝、鼠标垫按组织部门
活动思路
按职能类别
合作伙伴
供应商
钓鱼WiFi特种木马攻击演示
奇妙数据线
反偷拍绵羊墙
一体化、定制化、场景化安全意识培训服务

## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。

## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。

## 三、客户收益
1、输出《互联网暴露面检测服务报告》，客户根据报告中暴露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+暴露站点
30+高危敏感站点
1000+影子资产、 边界资产
200+暴 露邮箱
500+暴露代码

## 渗透成果
• 高危漏洞：2个；中危漏洞9个；低危漏洞：37个

## 漏洞影响
• 可通过越权获取公民身份敏感信息
• 可通过暴露在公网的接口获取服务器权限

## 渗透成果
• 高危漏洞：4个；中危漏洞13个；低危漏洞：11个

## 漏洞影响
• 挖掘到1个0DAY漏洞，可通过代码执行获取服务器权限
• 可通过越权查看和下载任意合同文档
表格：攻击类型 攻击描述 攻击危害 攻击影响 DDOS攻击 通过流量进行分布式攻击 非常大 严重 CC攻击 连接请求服务器资源耗尽 非常大 严重 数据窃取 拉取系统敏感信息数据 非常大 严重 域名劫持 劫持篡改域名信息 非常大 严重 负面舆论 发布网络安全负面舆论 非常大 严重 DNS劫持 劫持DNS服务器更改记录 大 高 网站入侵 网站系统入侵 大 高 网站钓鱼 假冒网站钓鱼构造攻击 大 高 病毒木马传播 病毒木马传播 大 高 社工攻击 社会工程学攻击 中 中
表格1：
列包括：攻击类型、攻击描述、攻击危害、攻击影响。
攻击类型为DDOS攻击；攻击描述为通过流量进行分布式攻击；攻击危害为非常大；攻击影响为严重。
攻击类型为CC攻击；攻击描述为连接请求服务器资源耗尽；攻击危害为非常大；攻击影响为严重。
攻击类型为数据窃取；攻击描述为拉取系统敏感信息数据；攻击危害为非常大；攻击影响为严重。
攻击类型为域名劫持；攻击描述为劫持篡改域名信息；攻击危害为非常大；攻击影响为严重。
攻击类型为负面舆论；攻击描述为发布网络安全负面舆论；攻击危害为非常大；攻击影响为严重。
攻击类型为DNS劫持；攻击描述为劫持DNS服务器更改记录；攻击危害为大；攻击影响为高。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.