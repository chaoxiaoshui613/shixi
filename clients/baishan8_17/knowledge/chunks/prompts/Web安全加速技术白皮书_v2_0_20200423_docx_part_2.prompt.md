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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 2/11)

---BEGIN DOCUMENT CHUNK---
**机器学习模型检测引擎**，则主要作为实时漏洞防护体系中最后一道主要防线，弥补剩下的、极小概率未知的攻击威胁。通过海量攻击威胁数据训练出的机器学习模型，依靠其自身的泛化学习能力，承担着对经过语义分析引擎和规则分析引擎检测后，仍具备可疑攻击风险的请求报文进行进一步的深入检测。目前，机器学习模型检测引擎中内置了三种攻击类型的检测：SQL注入防护、XSS注入防护、命令执行防护。由于应用场景为边缘节点上的实时检测，而机器学习模型在检测时会进行大量的向量转化与计算，属于CPU计算密集型，为了减低计算带来的性能损失，避免模型计算给访客带来访问不佳体验，所以我们在设计上，将机器学习模型检测放在了检测系统中靠后的位置，而且可以进行机器学习模型检测的报文要具备一定的感兴趣特质（即达到一定的可疑性）。经过机器学习模型计算，输入的报文最终会计算出一个0-1之间的值，可以简单的理解为一个概率值，越接近于1则说明其具备攻击的可能性越高。
**自动机算法核心驱动引擎**，其核心思想来源于IO的多路复用思想。对于系统研发或者后端底层的研发人员来说，对于select、poll、epoll机制一定不陌生，他们都是IO多路复用机制，可以监听多个描述符的读/写事件，一旦某个描述符准备就绪（即有可读或可写事件发生），就能够将准备就绪的事件通知给关心的应用程序去处理该事件。
我们知道在利用规则引擎规则检测攻击上，大多数漏洞防护产品的实现上，基于遍历思想。即当请求达到时，会对规则库中的每条规则都进行匹配检测处理，以确定请求是否具备危险行为。很明显，这种做法是出力不讨好的，而且多数规则是基于正则表达式模式匹配，无论从性能方面考虑，还是处理速度上，都是不可取的策略。
领悟IO的多路复用思想，我们实现一种依据具体的请求内容，做到只对该请求内容感兴趣的规则才做相应的检测。言下之意，对该请求不敢兴趣、无任何关系的规则即会直接忽略，从而规避掉无意义的检测，从未大大提高检测效率。
在实现类似IO多路复用思想机制上，能够实现出类似epoll机制的驱动机制是最理想的。因为如果是类似select机制，需要对所有预置的感兴趣项扫描遍历一遍，找出其中出现的感兴趣，再做触发处理，效果上还是达不到我们想要的。
所以，我们最终实现的一种类似epoll机制思想的核心驱动引擎----自动机算法核心驱动引擎。自动机算法核心驱动引擎，通过构造出的一个有限状态机，对请求报文内容，从前向后，游标式扫描，扫描过程中发现感兴趣项，则立即触发该感兴趣项上绑定注册好的事项表，进而驱动相应事项的具体检测逻辑与评估逻辑。检测并评估后，如果未能达到风险评级，则会依靠已经维持的状态，继续向后进行接下来的扫描，从而发现是否还有其他感兴趣的项。
感兴趣项上绑定注册好的事项表，也是我们在构造有限状态机时，构建的一个具备映射关系的事项表。简单地说，感兴趣的项，可以理解成一个简明且具备代表性的字符串。事项表，则由一串可以执行具体检测动作的事项构成。即事项表中的每一项，对应需要进行的具体检测动作相绑定（该检测动作可能是SQL语义检测，也可能是SQL的正则表达式规则检测），进而触发驱动相应的检测执行。事项表中至少存在一个事项。当存在多个事项时，则表示感兴趣的项与多个具体检测动作相绑定，会依次执行多个检测动作。
寻找感兴趣的项的操作是极其轻量的，如果把待检测的请求内容看作是一串字符串，其过程类似于从前向后扫描一遍，在扫描的过程中，可以同时发现所有感兴趣的项，即多模式匹配过程。该算法均摊情况下，具有近似于线性的时间复杂度，即给定一个长度为n的字符串，其中含有感兴趣的项数为m，则时间复杂度约为O（n+m）。
除此之外，还有两个主要的模块：风险决策模块和风险处理模块。
**风险决策模块**，在三大引擎实时的检测中实时地与之交互，完成打分机制、风险评估等工作。
**风险处理模块**，主要是根据业务系统配置的处置动作做相应的处理，如阻断请求并返回阻断响应页面或者观察模式下的日志采集等。
• - **智能解码引擎**
智能解码引擎，亦是一个重要的组件。主要负责将请求报文内容中存在编码的内容还原为最原始最真实的内容，化繁为简，统一化，大大降低了检测的复杂度、极大减轻了检测的负担。试想，一段原始内容的字符串，可以通过编码方式的不同、或者编码不同部分的内容，进而演变出多种变体，如果在制定相关安全策略时还需要尽可能多的考虑每一种变体，那将是灾难性的。另外，对于想利用编码方式尝试绕过检测的攻击来说，通过解码引擎，它就像是一个照妖镜，可以还原出最真实的样子给到检测引擎，让编码绕过无处藏身。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.