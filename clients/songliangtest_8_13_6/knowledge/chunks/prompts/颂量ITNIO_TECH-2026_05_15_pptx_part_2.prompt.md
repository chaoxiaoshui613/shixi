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

Document: 颂量ITNIO TECH-2026.05.15.pptx (part 2/2)

---BEGIN DOCUMENT CHUNK---
• - 应用颂量营销短信进行新品推广，**新品触达范围更广**；
• - 使用颂量短信验证码，**东南亚各国回填率提升至80%以上**。
10

## **3.1 行业案例-BigSeller**
**客户**：**BigSeller**
**行业**：跨境电商
**概况**：店小秘旗下**专为东南亚卖家打造的本土电商ERP**，主要为卖家提供采集搬家、产品刊登、订单处理、进销存管理等多服务，目前**年处理订单量超15亿**，年处理订单交易额超过**134亿美金**。
方案应用
**应用区域：东南亚地区**
短信验证码
**颂量方案**：
达成效果
• - 颂量短信验证码，留存更多真实用户数据和信息，用户**数据真实性提高60%**；
• - 通过电话与用户沟通，**二次沟通的成功率提高至80%**。
11

## **3.1 行业案例-澎贝数科PalmPay**
**客户**：**澎贝数科PalmPay**
**行业**：金融科技
**概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。
方案应用
**应用区域：非洲全区域**
短信（验证码、营销、通知）
语音验证码
云呼叫中心
语音群呼
**颂量方案**：
达成效果
短信+语音结合，**验证信息回填率提高至80%**；
语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**；
借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。
12
**e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879**
**四、 我们的优势**
**20年云通讯行业沉淀**
核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求
**01**
**全球优质通信资源**
集合近1000家运营商资源，快速匹配需求
**03**
**高效、安全的CPaaS平台**
集合短信、语音等服务，多区域多节点分布式加密存储
**05**
我们的优势
**02**
**10多个全球分支机构**
业务覆盖全球200+国家和地区
**04**
**重点国家直连资源**
东南亚、中东、南美洲、非洲等热门出海市场100+直连资源
**06**
**7/24/365·客户服务**
顾问式客户服务快速解决问题
13

## **4.1 全球10余个分支机构**
颂量的总部坐落于中国创新之都深圳，目前已在香港、美国、新加坡、菲律宾、印度尼西亚、尼日利亚等**10多个**国家和地区设立了**分支机构**。
**亚洲**
深圳、香港（中国）
新加坡
雅加达（印尼）
北宁（越南）
马尼拉（菲律宾）
达卡（孟加拉）
曼谷（泰国）
印度
**北美洲**
洛杉矶（美国）
圣保罗（巴西）
**非洲**
内罗毕（肯尼亚）
拉格斯（尼日利亚）
14

## **4.2 500+优质通信资源**
**颂量集合全球近1000家优质通信资源，快速为出海企业匹配所需通信资源。**
**重点优势资源国家与地区**
**（运营商直连通道）**
**东南亚**
印尼、越南、菲律宾、泰国
**中东**
沙特、阿联酋、土耳其
**拉美**
墨西哥、巴西、秘鲁、哥伦比亚
**非洲**
尼日利亚、肯尼亚、加纳、埃及
**南亚**
印度、孟加拉、巴基斯坦
......
仅展示部分案例
15

## **4.3 荣誉和行业认证**
**菲律宾VASP证书**
**印度尼西亚PSE证书**
**ISO27001信息安全管理体系认证**
**ISO9001质量管理体系认证**
**中国通信企业协会会员单位**
**云安全联盟大中华区会员单位**
**深圳市跨境电子商务协会理事单位**
16
CONTACT
深圳市颂量科技有限公司
深圳市龙华区利金城科技工业园T2座21楼
marketing@itniotech.com
400-999-8488
www.itniotech.cn
17
值得信赖的国际
智能验证解决方案提供商
*全球短信语音服务引领者*
THANK YOU！
18

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.