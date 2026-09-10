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

Document: 白山互联网暴露面检测服务.pdf [part 2]

Known glossary terms (reference these as subjects):
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 使命 — [concept] 企业使命
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - 农业农村部 — [acronym] 中国政府部门，负责农业和农村事务
  - 央视网 — [product] 中国中央电视台官方网站
  - 技术重保团队 — [concept] 负责重大活动技术保障的团队
  - 法制网传媒北京有限公司 — [product] 一家传媒公司
  - 网络安全保卫工作 — [concept] 保障网络安全的相关工作
  - 技术支持单位 — [concept] 提供技术支持的机构或组织
  - 销售总监 — [concept] 负责销售部门的高级管理职位
  - 销售经理 — [concept] 负责销售业务的管理职位
  - 售前工程师 — [concept] 负责售前技术支持工作的工程师
  - 项目工程师 — [concept] 负责项目管理或实施的技术人员
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 网络攻击 — [concept] 针对网络系统的恶意攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 音视频 — [concept] 音频和视频内容的统称
  - 游戏 — [concept] 电子游戏或网络游戏
  - 在线教育 — [concept] 通过互联网进行的教育活动
  - 生活服务 — [concept] 提供日常生活相关服务的行业
  - 荔枝 — [product] 音视频领域的品牌或平台名称
  - 看联招聘 — [product] 资讯领域的品牌或平台名称
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - WEB安全网络应用集成科技产品 — [contact] 一种用于网站安全防护和加速的集成化科技产品
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 表扬信
##
##
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升；进一步提升了我部政府网站的安全性和稳定性。据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB 安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度。在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟、帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！
seal
事付部信中心
11010519422
##
## 感谢信
任务已圆满完成，建党百年庆视活动政治性强，保障任务重，安全责任大，贵公司作为央视国的技术服务商、积极派出精兵强将，精心组织筹备，为央视网提供了强有力的支撑服务。最终按时保质完成了各项技术保障任务，尤其是由江桂林、胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，寿现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励。
积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧、售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万法、牛朝倩、安全专家陈伟豪等同志表现出了高度的责任感和专
在此、对你公司上述同志精淇的业务水平和认真的工作态度提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望你公司继续支持我中心工作。
seal
法制网传媒(北京)有限公司
18105031950
seal
部信息心
互联网 电商 音视频 游戏 在线教育 资讯 生活服务 荔枝 看联招聘
## 感谢信
任务已圆满完成，建党百年庆视活动政治性强，保障任务重，安全责任大，贵公司作为央视国的技术服务商、积极派出精兵强将，精心组织筹备，为央视网提供了强有力的支撑服务。最终按时保质完成了各项技术保障任务，尤其是由江桂林、胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，寿现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励。
## 感谢信
积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧、售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万法、牛朝倩、安全专家陈伟豪等同志表现出了高度的责任感和专
在此、对你公司上述同志精淇的业务水平和认真的工作态度提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望你公司继续支持我中心工作。
## 关于对建党100周年庆祝活动网络安全保卫工作表现突出技术支持单位进行通报表扬的通知
##
## 感谢信
法制网传媒(北京)有限公司
18105031950
## 表扬信
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升；进一步提升了我部政府网站的安全性和稳定性。据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB 安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度。在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟、帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！
事付部信中心
11010519422
## 感谢信
部信息心
表格：互联网 电商 音视频 游戏 在线教育 资讯 生活服务 荔枝 看联招聘
表格1：
列包括：互联网、电商、音视频、游戏、在线教育、资讯、生活服务。
音视频为荔枝；资讯为看联招聘。
## 用技术的力量，突破你的渴望
白山云科技有限公司
Copyright © 2015-2023 Baishan. All rights reserved.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.