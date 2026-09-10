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

Document: 解读车辆AI安全系统.txt

---BEGIN DOCUMENT---
# 解读车辆AI安全系统
今天由我来介绍环卫车辆AR安全系统，这是一款专门为环卫场景定制的AR主动安全系统。一个产品要从三个方面来评价，呃，一是硬件，二是软件，三是平台。我们的硬件采用强劲的AR算法芯片来运行。内置软件是为环卫定制的行车安全AI算法，搭配安全监控平台一起使用，那现在在后装市场里已经是最好用的车辆安全管理系统了。现在我分别从硬件、软件和平台应用三个方面来介绍。首先来介绍一下DSM价值行为分析。那DSM驾驶行为分析功能是我们最重要的亮点之一。据交通部的数据显示，80%的交通事故都是由疲劳驾驶引起的。这是一个非常严峻的问题，而我们的DSM算法能够精准的识别疲劳驾驶、分神、玩手机、打瞌睡等问题。这样能够有效减少疲劳驾驶带来的安全隐患。针对环卫场景，我们是最精准的，比如行业水平是2.5，我们做到3.5。能够精准识别。司机扭头看后视镜。司机眼睛小。减少误报。呃，来降低干扰。其次，我们的BSD侧方盲区告警，嗯，这是反应最快的。一般的做法是通过高音喇叭提醒行人或非机动车，然而他们并不理会，事故照样会发生。那现在我们结合环卫车的特点。以极快的速度提醒驾驶员。我们的软件加上高性能的硬件。反应速度非常快，发现盲区，有行人第一时间提醒驾驶员，嗯，比如说图片抓拍是0.5秒，我们提醒驾驶员的速度比图片抓拍的还要快。那这么做的好处是避免交通事故的发生？那通过我们的实际调研，BSD摄像功能是最受驾驶员欢迎的，嗯，在下雨天的时候，驾驶员看不到两侧。我们的呃BSD摄像头就完美的解决了。最后说一下A大s功能，嗯，不得不说这是一个完全没有用的功能，虽然我们已经把A大s功能做到最好了，我仍然说它是最没用的功能。嗯，驾驶员也会这么认为的，嗯，比如说变换车道，有人超车，前车距离过近。车前方有行人或非机动车，这些报警，嗯，那这些报警，呃，驾驶员肉眼都可以看得到。可是我们还是把这些功能做到最好了，因为我们相信哪怕是万分之一的概率。A大4提醒了驾驶员，避免了一场事故就能挽救一个家庭，嗯，就能挽救一条生命。这也是我们坚持的理念，为客户提供更智慧、更安全的行车环境，零事故就是藏本忠孝。上面我说了3个最实用的环卫车辆安全解决方案。有了高性能的软硬件，要想打造一个零事故率的环卫车队，那这就需要一个一套好的平台和好的管理制度。那现在我给大家演示一下平台的操作，嗯，虽然这也是多余的，因为平台界面非常简单易用，但是它太好用了，我忍不住要给要给你介绍一下，首先我们看到的就是安全监控界面啊，这个界面主要针对的是适中管控。我们知道传统的监控要通过调取视频来检查驾驶员是否存在安全问题，呃，根本没有办法全覆盖。有了AI安全系统之后呢？当车辆发生异常或危险驾驶行为的时候。将自动把这个安全监呃监控界面上显示呃，告警信息，嗯，例如我们现在来点击屏幕中的任意一台车，在屏幕右边就会出现这台车最近几条告警信息。监控员可以播放视频，查看图片。来诊断是否需要介入，如果要介入处理，可以点击报警处理。选择事先设置好的消息模板。也可以自己输入文字。选择语音下发。一键处理。此时驾驶室就会收呃接收到语音播报，提醒驾驶员这里采用的是TDS技术，语音清晰流畅，也可以用车载对讲机进行喊话。如果要想打造零事故，离不开事后管理，事后管理离不开数据分析和诊断。那现在我们进入的是安全管理的界面，来看一看如何做诊断和分析。那我们可以选择时间，比如最近2天。点击查询。会显示出最近两天的全部告警信息。我们点击其中一条信息。嗯，查看视频图片，定位速度等信息来诊断是否有严重的违规行为。嗯，比如我们现在看到这条是系统判定为疲劳驾驶的事件，经过诊断可以判定这确实属于疲劳驾驶，在查询按钮的后面。导出Excel表格进行分析，找出共性问题和个性问题。对于共性的问题，可以组织驾驶员进行安全培训。对于个性的问题，可以对驾驶员进行批评教育。经过一段时间的整改，可以对管理成效进行进行评估。例如，对上月和本月数据进行对比，可以看到变化趋势。那这些行为有没有去改进？以上我们对环卫车辆AI安全系统的软硬件进行了初步介绍，更丰富的平台功能期待大家进行探索。

---END DOCUMENT---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.