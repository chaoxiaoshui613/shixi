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

Document: 白山云零信任Access2.0.pdf (part 7/8)

---BEGIN DOCUMENT CHUNK---
第1列为服务支持；白山云零信任为7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航；其他常见零信任为根据付费能力，提供相应等级服务，通常安全服务外包。

## 白山云零信任优势
10年云防积累 
10年+安全攻防实战积累，无需担心零信任网关本身安全风险，同时增强安全兜底能力
彻底隐藏攻击面零信任连接器出向连接机制彻底隐藏内网端口，使得外界找不到攻击对象，收敛攻击面

## 分钟级交付
分钟级开启零信任之旅，免硬件部署、免网络改造、免复杂配置、免升级维护，即开即用，灵活扩容

## 全球边缘网络
基于1000+全球边缘节点，为全球任何位置的员工和资源提供可靠和高性能的网络连接

## 融合统一架构
每个边缘节点具备对称的网络和安全能力，一次接入即可开启多种网络、安全服务，统一配置和运营

## 免客户端访问
免客户端访问，无需进行任何浏览器设置，免安装任何证书或插件，支持在所有能打开浏览器的终端中便捷访问内部Web应用

## 03 应用场景及实践案例
适用场景
认证&案例
实施

## 场景1 云上云下协同办公
直连各个数据中心，无需绕行链路

## 场景2 IM工具远程访问企业内部应用
无缝集成第三方工作台，免改造，安全访问内网服务

## 工作台
• 流程
• 差旅
• 培训
• 招聘
• 绩效
• 知识库

## 白山Access
内网服务代理
• 最小授权
• 统一用户管理
• 访问审计
• 访问加速
链路加密
• 域名管理

## 内部服务
• OA
• 分贝通
• 绩效管理
• 招聘系统
• 培训系统
• 会议室管理
• Jira/confluence

## 支持Web模式和原生模式办公
普通员工
管理者
技术人员
外包服务人员
浏览器
客户端
流程申请
业务处理
资源协调
• 运营状况
报表浏览
审批服务
• 业务工单
远程连接
可见服务
不可见服务

## 白山Access
内网服务代理
资源访问加速
访问安全保障
访问服务审计
统一身份认证
策略引擎支撑
管理引擎支撑
链路加密传输

## 远程连接
V2

## 内部服务
• OA
• HR
• 财务
CRM
• 大屏
• 报表
• 知识库
• Demo环境
• BUG管理
• 流程管理

## 资源
网络设备

## 场景4 互联网业务统一访问入口管控 收敛暴露面，先认证，再连接，拒绝非法访问
• 资源收口，减少攻击面
• 资源隐藏，先认证再连接，对外不可见
• 身份认证，最小化授权，收放自如
• 精细化授权管控
• 资源访问审计，安全事件可追溯

## 场景5 端到端物联网安全
通过零信任SIM卡，全方位接管IOT设备流量，实现智能终端设备安全加速访问内部应用
白山云零信任网关
连接接收主机
IOT设备
设备授信
• 设备指纹
• 身份认证
终端检测
SIM卡
• 环境基线
• 安全分值
持续风险评估引擎
动态自适应风险评估
设备状态
应用系统
访问行为
设备身份
• 资产暴露面收敛，减少攻击面
• 物联网设备安全检测，防”毒终端”入网
H
连接器
服务器
• 物联网设备实名认证
• 精细化授权管控
• 全网加速能力
• 资源访问审计，安全事件可追溯

## 背景与挑战：
某招聘公司为全国领先职业发展平台，为全国个人用户及企业提供优秀资源服务。“三法”颁布的背景下，对业务安全提出了更高的要求。
外界入侵，内部安全，信息防泄漏等安全威胁不断，将内网作为“可信域”的方式已经无法应对新的挑战。

## 实现价值：
• 借助Access构建以身份为中心的零信任体系，消除网络安全边界，助力全国分支机构及外部合作伙伴安全便捷办公；
• 外部资源收敛攻击面，先认证，再连接，对非法攻击免疫；
• 内部应用资源隐藏，内外网中安全无感访问，替代VPN；

## 某招聘企业消除安全边界，抵御内外安全威胁
构建以身份为中心的零信任安全体系，助力各分支机构及外部合作伙伴安全便捷办公。

## 场景
➊互联网应用攻击面收敛；
➋内网应用便捷安全访问；
➌加强应用访问安全；

## 实现效果
• 资源隐藏，攻击免疫，如log4j2；
• 无感远程办公，提升用户体验；
• 安全加固，多因子身份验证；
• 用户行为分析，全环节联动，随时响应；
• 红蓝对抗中，全方位保障业务安全稳定，取得重大胜利。

## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。

## 背景与挑战：
• 全球十余个区域办公，部分员工经常在外业务，使用传统VPN方式远程办公，安全漏洞多，性能低，频繁升级、兼容性差，体验糟糕
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.