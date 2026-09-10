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

Document: 白山云零信任Access2.0.pdf (part 2/8)

---BEGIN DOCUMENT CHUNK---
《中华人民共和国个人信息保护法》已由中华人民共和国第十三届全国人民代表大会常务委员会第三十次会议于2021年8月20日通过，现予公布，自2021年11月1日起施行。
中华人民共和国主席习近平
2021年8月20日

## 中华人民共和国个人信息保护法
(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
目 录
第一章 总 则
第二章 个人信息处理规则第一节 一般规定
第二节 敏感个人信息的处理规则
第一章 总 则
第三节 国家机关处理个人信息的特别规定
第一条 为了保护个人信息权益，规范个人
信息处理活动，促进个人信息合理利用，根据宪法，制定本法。
第三章 个人信息跨境提供的规则
第二条 自然人的个人信息受法律保护，任
第四章个人在个人信息处理活动中的权利
第五章 个人信息处理者的义务
第六章 履行个人信息保护职责的部门第七章 法律责任
何组织、个人不得侵害自然人的个人信息权益。第三条 在中华人民共和国境内处理自然人个人信息的活动，适用本法。
第八章 附 则
在中华人民共和国境外处理中华人民共和国境内自然人个人信息的活动，有下列情形之一的，也适用本法：
(一）以向境内自然人提供产品或者服务为目的；

## 国家层面
2019年9月，工信部发布《关于促进网络安全产业发展的指导意见（征求意见稿》中将“零信任安全”列入需要“着力突破的安全关键技术”。
2021年8月，工信部发布的《关于开展2020年网络安全技术应用试点示范工作的通知》中将“零信任”列为具有前沿性、创新性、先导性的重大网络安全技术理念。等级保护2.0新标准中明确规定针对云计算安全扩展要求，从安全通信网络、安全区域边界、安全计算环境、安全建设管理等几个方面进行评估。

## 据Gartner预测
• 2022年，80%向生态圈合作伙伴开放的数字业务应用程序通过零信任访问；
2023年，60%的企业将淘汰大部分VPN，转而使用零信任网络；
• 2023年，40%的企业将把零信任网络用于报告中描述和的其他使用场景；

## 据IDC预测
随着应用从集中式数据中心向边缘的IaaS/PaaS/SaaS迁移，
到2022年，企业采购遵循零信任规则的软件定义安全访问解决方案的预算将成倍增长，替代传统VPN。

## 零信任的发展历程
零信任理念默认一切不可信任，网络边界不再是安全边界
十多年前，Forrester Research提出了零信任的概念。其主要分析师之一约翰·金德瓦格（JohnKindervag）设计了原始的“零信任”框架。“零信任”提出应消除可信内部网络区域和不可信外部网络区域的概念。本质上，任何数据流量都不能被信任。当数据流过您的网络时，至关重要的是，所有相关方都必须在每一点进行限制，重新认证和验证。

## 国内首批零信任专业认证
零信任SASE成熟度能力评估：先进级
零信任标准推进和测评实验室 副理事长单位

## 02 基于零信任理念的解决方案
白山云Access产品及解决方案

## 白山云零信任关键组件
• 边缘节点统一管控
• 边缘链路智能选路
• 协议优化
• 智能监控、智能灾备

## 权威威胁情报
• 恶意远控地址
• 挖矿地址
• 钓鱼仿冒地址
• 可疑恶意站点

## 统一应用门户
• 统一访问入口域名
• 统一应用访问Portal
• 门户界面定义
• 门户访问规则
• 账户身份/用户组管理
• 身份验证、授权
• 访问域名控制
• 单点登录、联合身份认证
8

## 身份认证体系
智能调度引擎
访问控制引擎
访问策略引擎
• 用户访问策略校验
• 访问链路管控
• 访问资源管控
• 审计管控

## 服务连接器
• 多数据中心连接（云上云下）
• 各类应用服务注册管理
• 应用代理
• 应用访问统一入口
• 访问策略定制
• 持续评估
• 动态调整授权
• 评估结果动态调整控制策略

## 白山云Access产品架构
• 基于代理服务，隐藏内部服务；
• 禁止外部向企业内部的入向访问连接，确保内部服务安全。

## 白山云Access场景架构
为企业提供简单、快速、安全的内网和互联网访问服务，确保分布在全球各地的用户都能随时随地、快速安全地访问企业本地和云上资源。

## 白山云Access安全体系
基于零信任理念，构建端到端的五维安全纵深防御体系，保障网络安全性、访问安全性。

## 安全联动
SASE：Baishan Canvas统一平台能力/第三方能力：SIEM、SOAR、UEBA多平台协作（按需集成）

## 安全加固
Baishan Canvas统一平台WAF、抗DDoS（按需开通）

## 最小授权
应用粒度授权，仅针对校验有权限的用户建立连接

## 身份认证
单点登录、联合身份认证、自动化服务认证

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.