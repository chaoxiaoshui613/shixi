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

Document: 颂量ITNIO TECH-2026.05.15.pptx (part 1/2)

---BEGIN DOCUMENT CHUNK---
## **颂量ITNIO TECH**
**深圳市颂量科技有限公司**
**www.itniotech.cn**
01
公司介绍
03
行业案例
02
产品服务
04
我们的优势

## **一、 公司介绍**
**颂量ITNIO TECH**拥有一支深耕行业近20年的核心团队，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人，专注于为全球出海企业提供一站式多渠道**智能验证、营销及通知解决方案**。我们融合了**国际短信、国际语音、DID全球虚拟号码、云呼叫中心**等多个主流通讯渠道，助力出海企业轻松连接全球。
目前，颂量已为跨境电商、金融科技、社交娱乐、国际物流等行业的5,000余家企业提供服务，与店小秘**BigSeller**、技威时代、澎贝数科PalmPay等行业知名企业都达成了合作。

### **20年**
**云通讯行业沉淀**

### **600+团队**
**产研占比达40%**

### **10+**
**全球分支机构**

### **7\*24\*365**
**专业客户服务**

### **5,000+**
**全球服务企业**

### **200+**
**服务国家和地区**
03

## **二、 产品服务**
ITNIO TECH产品和服务

### **语音产品**
短信验证码
营销短信
通知短信
双向短信
DID全球虚拟号码
云呼叫中心
语音验证码
语音群呼
AI语音
行业应用
银行金融
出海游戏
出海教育
国际物流
社交泛娱乐
跨境电商
手机终端制造
04

## **2.1 国际短信**
**产品**
**服务特色**
**短信验证码**
优化路由设置，让身份验证更高效
**通知短信**
在恰当的时机给客户和目标人群发送短信通知提醒
**应用场景**
**对接方式**
用户注册/身份确认/找回密码/随机密码/交易确认等
API
服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀等
API/开箱即用
**营销短信**
多种通道精准触达目标客户群体
**双向短信**
双向消息传递，以安全、私密、双向的方式建立客户联系
API/开箱即用
推广获客/新品上市/活动促销/二次营销等
预约确认/客户反馈/信息收集等
API/开箱即用
05

## **2.2 国际语音**
**产品**
**服务特色**
**应用场景**
**云呼叫中心**
网页端话机，人工拨打电话或系统自动外呼号码人工接听外呼成功的通话
双向沟通
客户服务/营销推广客服调研等
**语音群呼**
自行上传的录音文件进行批量外呼，支持群呼后发送短信和转接人工
用于单向通知
营销拉新/活动推广/消息通知类等
**DID号码**
“号码自带线路”
指定固定号码作为呼叫的外显和接听号码
支持主/被叫
营销推广/售后（技术咨询与客诉等）
**AI语音**
机器人代替人工打电话，与客户对话，触发提前设置好的意向设置，在后台形成意向数据。
**语音验证码**
通过语音电话的形式播报验证码
智能客服/精准营销/客户回访等
身份验证
注册/密码找回等
**对接方式**
SIP/API/开箱即用
API/开箱即用
SIP/API/开箱即用
SIP/API/开箱即用
API
06

## **2.3 一站式CPaas平台**
**颂量ITNIO TECH一站式CPaaS平台**，将**短信、语音**等多种通信渠道集合在一起，为企业提供**智能认证、营销推广**和**信息通知**等云通讯解决方案。
智能路由调度
断网重连
防盗刷和预警机制
加密存储
SIP中继
自动生成统计报表
支持API接入方式
07

### **语音验证码**
**短信、语音**
**智能切换验证方式**
**智能调度**
**多通道**
**智能简化对接代码**
**注册/登录**
**智能验证 高效稳定**
**信息认证**
**身份验证**
**支付确认**
08

## **三. 行业案例**
......

### **主要行业**
金融科技
跨境电商
出海游戏
社交泛娱乐
国际物流
终端制造
09

## **3.1 行业案例-技威时代**
**客户**：**技威时代 GWELLTIMES**
**行业**：互联网科技
**概况**：成立于2012年，致力于**移动互联智能安全产品及解决方案**研发，产品主要为智能摄像头、可视门铃、智能泛光灯等，服务遍布**全球209个国和地区**，公司旗下**App**有看头**用户超过8000万**。
方案应用
**应用区域：东南亚地区**
短信验证码
营销短信
通知短信
**颂量方案**：
达成效果
• - 通过品牌专属Sender-ID发送信息，培养用户心智，**提升品牌影响力**；
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.