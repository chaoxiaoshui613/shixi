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

Document: 安全服务一页纸.pdf

Known glossary terms (reference these as subjects):
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 攻防研究室 — [concept] 白山云内部的安全专家团队名称
  - 越权漏洞 — [concept] 一种允许用户访问未授权资源的漏洞类型
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 等保二级 — [concept] 等级保护二级的简称
  - 等保三级 — [concept] 等级保护三级的简称
  - 模拟钓鱼 — [concept] 模拟钓鱼攻击以检验安全培训效果的方法
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - 风险预警 — [concept] 对潜在安全风险进行预警的机制
  - 威胁事件溯源 — [concept] 追溯安全威胁事件来源的过程
  - 安全事件管理 — [concept] 对安全事件进行监控、响应和处理的管理过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全服务产品 — [product] 以产品形式提供的安全服务
  - 安全服务全生命周期 — [concept] 安全服务从规划到实施到维护的完整周期
  - 安全治理全周期 — [concept] 安全治理从开始到结束的完整周期
  - 网络安全架构 — [concept] 保障网络安全的整体架构设计
  - 攻防实战演练 — [concept] 模拟真实攻防场景的实战演练活动
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 常态化互联网暴露面检测机制 — [concept] 定期持续检测互联网暴露面的机制
  - 月检策略 — [concept] 每月执行一次的检测策略
  - 资产收敛 — [concept] 减少和收敛暴露的资产范围
  - 整改加固 — [concept] 对安全问题整改和加固的过程
  - 等保测评 — [concept] 等级保护测评的简称
  - 安全专家团队 — [concept] 由安全专家组成的团队
  - 服务范围 — [concept] 服务覆盖的边界和内容
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 四大服务类别，十款安全服务产品，覆盖安全服务全生命周期
「应急重保类」
重保服务
事前安全评估
事中检测防御
应急响应服务
潜在风险事前预案
紧急事件响应及处理
「培训类」
安全意识培训
个性化方案输出
沉浸式、互动式培训
✓ 模拟钓鱼检验培训效果
「咨询规划类」
等保一体化服务
✓定级、备案辅导
一体化等保二级、等保三级套餐
协调等保测评
整改加固指导
## 「技术能力强.
白山云“攻防研究室”安全专家团队基于10年+安全服务经验为客户提供丰富的风险预警与检测方案，全力帮助客户深度分析、威胁事件溯源，并提供专业、及时、高效的安全解决方案，实现小时级的安全事件管理
## 「服务范围广」
覆盖安全治理全周期，为客户提供多元化的安全服务策略，帮助客户构建全方位防御体系
## 「服务经验足」
专家+规范化服务流程相结合，已服务1000+客户，覆盖全行业、全场景，可为不同阶段、不同规模的客户提供专业的安全服务解决方案，助力客户构建稳健的网络安全架构
## 渗透测试 － 某部委客户
安全需求：为保障攻防实战演练，需在事前进行官网及政务系统的安全检查，主动发现并修复加固安全问题
服务价值：
挖掘到越权漏洞，有效避免身份敏感信息泄露
挖掘到远程代码执行漏洞，有效避免服务器权限泄露
## 重保服务 － 某国有企业
安全需求：为确保重大会议期间网络及关键平台安全稳定，需要全程始终处于“在线”状态，实时监控并做好各项应急准备
## 服务价值：
白山云专项团队围绕重保进行了一系列的安全服务准备，重大会议期间零安全事故
修复加固主动发现安全问题几十项
有效提升员工安全意识
## 互联网暴露面检测服务 － 某综合性教育上市集团
安全需求：为避免用户遭遇以冒用公司名义的诈骗事件造成的资产损失，且当发生安全事件，可以快速判定攻击来自哪个路径
## 服务价值：
快速帮助客户对互联网暴露情况进行全方位的摸底自查，对安全现状和黑客可能攻击路径更加清晰
输出《互联网暴露面检测服务报告》作为整改指导方案帮助企业进行资产收敛
构建常态化互联网暴露面检测机制，执行月检策略，及时发现并收敛新增暴露点
扫码咨询，获取专属方案
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.