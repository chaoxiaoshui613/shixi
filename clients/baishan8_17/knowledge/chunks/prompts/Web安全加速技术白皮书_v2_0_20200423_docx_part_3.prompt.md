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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 3/11)

---BEGIN DOCUMENT CHUNK---
智能解码引擎的驱动仍然是依靠自动机算法核心驱动引擎，发现感兴趣的项，进而驱动相应的解码器工作。该触发过程基本和上述的攻击检测过程原理一致，只不过兴趣点的不同，最终触发的执行动作也不同。另外，一个不同点，就是每次解码后的内容输出，将作为下次解码扫描的输入，这样的实现主要是为了解决嵌套编码的问题。
该机制另外一大优点为无需强制依赖于用户指定解码顺序和解码类型，完全依据请求内容，做感兴趣的解码，而且解码过程是递进式，即便攻击者在攻击payload中使用多种编码手段、层层编码，也是可以正确还原。
• - **智能Webshell 识别， 让Webshell无所遁形**
除了在漏洞防护的请求流程检测中，我们对Webshell的请求通信数据做识别外，我们还在响应的流量中加入了Webshell识别能力。
该能力，是智能防护的一大特色功能。因为该Webshell识别功能，完全基于机器学习模型进行预测检测，在识别真正的Webshell上精确度可到达99%以上。
智能Webshell识别，基于响应流量，通过引入机器学习模型做识别，一大优势就是，无需考虑Webshell源文件进行如何的变形及加密，因为攻击者通常为了逃避服务器上对文件内容的检测，无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，都可以被识别出来。
• 1. 当请求过来时，当开启了漏洞防护功能，此时是先经过漏洞防护检测模块【即图中WAF攻击检测】，未发现携带攻击的payload，此时会向后进行；
• 2. Webshell的访问，特别是首次访问，通常只是一个简单的GET访问，不会携带任何的Webshell特征语句。在这种情况下，如上诉经过WAF攻击检测时，由于未携带Webshell通信特征的payload，此时WAF是不会做出阻断操作的；当在进行Webshell通信时，比如已经连接并登录成功Webshell后，此时通信请求中通常会携带有较为明显的Webshell通信特征，此时WAF攻击检测模块识别出，可及时做出阻断处理，禁止Webshell请求回源。总而言之，该段表述主要是说明，Webshell的防护是一个纵深防御的机制，在请求检测阶段和响应检测阶段都有检测模块介入，WAF攻击检测具备检测Webshell请求流量的能力；同时，对于可疑、疑似，但却不携带恶意payload的请求，我们依旧会在后继的检测关注中进行进一步的识别，如下所诉；
• 3. 在进入Webshell检测标识模块时，此模块的作用主要是标记有嫌疑的请求，将诸如静态文件资源【图片、js文件、css文件】等无嫌疑的资源请求排除，因为Webshell自身就是一种具备执行属性的脚本文件，所以我们会特别关注对于动态脚本文件的访问【诸如php、jsp(x)、asp(x)等】。该模块会关注这几个维度：访问动态脚本、属于孤立页面、具备一定的Webshell通信特征等，结合打分机制标识后继是否需要进行响应流量检测；
• 4. 在从源上接受到响应后进入响应处理引擎中，会根据之前的Webshell检测标识来决定是否需要进行处理。如果需要进行Webshell检测，则会进行相应的处理逻辑，诸如响应头的处理检测、响应体的接受等；
• 5. 之后针对响应体，在向量化模块中，将会依据Webshell的训练时生成的词袋文件，进行向量化矩阵转换，即将文本数据转为数字数据；
• 6. 转换好的向量化矩阵数据，会输入到Webshell LightGBM模块中，根据已经提前训练好的模型文件，进行相应的计算，最终会计算出一个0-1之间的值，类似于概率值，值约接近于1则说明判定为Webshell的可能性越大；
• 7. 相关的数据最终会经由日志收集模块传送到大数据中心，可触发告警、数据计算后用于数据报表展示、以及训练再利用等等
• - **全网实时下发**
该机制，可以保证全网安全防护策略更新在2-5分钟之内完成，一键下发，快速下发，及时响应。
安全策略管理系统，承担着安全防护策略的总控角色。主要的模块功能包含：安全策略的自定义制定模块、安全策略的测试验证模块、安全策略的管理功能模块、安全策略的发布功能模块、安全策略的运行情况查询模块、用户管理模块等。
其中，通过安全策略的制定模块，可以快速的构建自定义安全策略，该功能特别是在应急响应场景下，针对暴露出的新型漏洞，能够做到快速响应、快速防护。
安全策略发布时，会发布到生产环境中的配置集群。防护节点内部维护了一个定时器timer，会定时的向配管集群询问是否需要进程防护策略更新。更新后的防护策略的防护数据最终会进入到大数据中心。在安全策略管理系统中可以通过大数据中心记录的相关防护数据情况。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.