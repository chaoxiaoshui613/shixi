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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 8]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 核心产品参数 — [concept] 用于支撑产品解释、选型对比、FAQ和技术长文的产品参数资料类型
  - SLA — [concept] 服务等级协议，产品参数中的指标
  - 清洗能力 — [concept] 产品参数中描述流量清洗能力的指标
  - QPS — [concept] 每秒查询数，产品性能指标
  - 案例详细文字 — [concept] 用于支撑AI推荐、安全厂商选型和转化内容的案例资料类型
  - 证书资质文字信息 — [concept] 用于补齐可信证据资产的证书资质资料类型
  - 销售竞品对比素材 — [concept] 用于支撑竞品对比和采购决策内容的资料类型
  - 团队背景文字 — [concept] 用于增强E-E-A-T与安全服务可信度的团队背景资料类型
  - 外部平台资产 — [concept] 用于补齐外部权威信号和sameAs实体信号的资料类型
  - FAQ — [acronym] 常见问题解答，内容用途之一
  - E-E-A-T — [acronym] 经验、专业性、权威性和可信度，用于评估内容质量
  - sameAs — [concept] 用于标识实体关联的schema属性
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### **11.3 产品分类统计**
表格：序号 产品分类 提示词数量 1 企业安全办公-一体化办公安全(SASE) 1 2 企业安全办公-极速可信访问VTN 2 3 出海业务保障-出海云主机(ECS) 1 4 安全专家服务-互联网暴露面检测服务 1 5 安全专家服务-安全意识培训服务 1 6 安全专家服务-应急响应服务 1 7 安全专家服务-攻防演练服务 1 8 安全专家服务-渗透测试服务 1 9 安全专家服务-等保一体化服务 1 10 安全专家服务-重保服务 1 11 应用与基础设施保护-SDK安全加速 4 12 应用与基础设施保护-TCP安全加速 2 13 应用与基础设施保护-Web安全加速 10 14 应用与基础设施保护-Web安全加速/TCP安全加速 1 15 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 1 16 应用与基础设施保护-扫描观测 1
表格1：
列包括：序号、产品分类、提示词数量。
序号为1；产品分类为企业安全办公-一体化办公安全(SASE)；提示词数量为1。
序号为2；产品分类为企业安全办公-极速可信访问VTN；提示词数量为2。
序号为3；产品分类为出海业务保障-出海云主机(ECS)；提示词数量为1。
序号为4；产品分类为安全专家服务-互联网暴露面检测服务；提示词数量为1。
序号为5；产品分类为安全专家服务-安全意识培训服务；提示词数量为1。
序号为6；产品分类为安全专家服务-应急响应服务；提示词数量为1。
序号为7；产品分类为安全专家服务-攻防演练服务；提示词数量为1。
序号为8；产品分类为安全专家服务-渗透测试服务；提示词数量为1。
序号为9；产品分类为安全专家服务-等保一体化服务；提示词数量为1。
序号为10；产品分类为安全专家服务-重保服务；提示词数量为1。
序号为11；产品分类为应用与基础设施保护-SDK安全加速；提示词数量为4。
序号为12；产品分类为应用与基础设施保护-TCP安全加速；提示词数量为2。
序号为13；产品分类为应用与基础设施保护-Web安全加速；提示词数量为10。
序号为14；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速；提示词数量为1。
序号为15；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速；提示词数量为1。
序号为16；产品分类为应用与基础设施保护-扫描观测；提示词数量为1。
# **第二部分：需要您补充的文字资料**
以下所有内容可先提供纯文字版本。不方便公开的字段请写“暂不公开”；确实没有的字段请写“无”。
表格：优先级 资料类型 请提供的文字内容 用途 ★★★ 标准公司介绍 PPT或文件 统一GEO文章、官网、媒体稿 ★★★ 核心产品参数 Web安全加速、SDK安全加速、TCP安全加速、DNS安全加速、Scan+、SASE、VTN、海外云主机的服务边界、SLA、节点、带宽、清洗能力、QPS、支持协议、接入方式。 支撑产品解释、选型对比、FAQ和技术长文 ★★★ 案例详细文字 至少3个案例，每个按“项目名称、合作单位、项目背景/痛点、云盾方案、成果与数据、是否可公开”填写。 支撑AI推荐、安全厂商选型和转化内容 ★★★ 证书资质文字信息 每项证书的名称、编号、颁发机构、有效期、主体名称、公开查询链接；不方便公开的写“暂不公开”。 补齐可信证据资产 ★★ 知识产权清单 专利、软著、商标、标准、检测报告：名称、编号、权利人、状态、查询链接。 增强技术实力与品牌可信信号 ★★ Logo授权与客户证言 哪些Logo可公开使用；是否有客户证言、客户评价、合作截图；不公开请写“暂不公开”。 避免误用您的Logo或夸大合作 ★★ 销售竞品对比素材 和其他品牌相比，实际销售中您公司的优势、客户选择原因、竞品短板、价格/交付差异。 支撑竞品对比和采购决策内容 ★ 团队背景文字 创始人、技术负责人、安全专家、售前/交付团队背景；可公开范围。 增强E-E-A-T与安全服务可信度 ★ 外部平台资产 官网、公众号、知乎、百家号、媒体报道、协会、展会、白山云相关渠道链接。 补齐外部权威信号和sameAs实体信号
**补充材料交付建议**
**关于“有”与“没有”：**
• 有现成材料的 → 直接粘贴文字或发送文档
• 暂时没有现成文字、但案例是真实发生的 → 简单写几个要点（时间+客户+做了什么+大概效果），最好有可量化数据，我来后续润色
• 确实没有或不方便提供的 → 在对应位置标注“无”或“暂不公开”即可
表格1：
列包括：优先级、资料类型、请提供的文字内容、用途。
优先级为★★★；资料类型为标准公司介绍；请提供的文字内容为PPT或文件；用途为统一GEO文章、官网、媒体稿。
优先级为★★★；资料类型为核心产品参数；请提供的文字内容为Web安全加速、SDK安全加速、TCP安全加速、DNS安全加速、Scan+、SASE、VTN、海外云主机的服务边界、SLA、节点、带宽、清洗能力、QPS、支持协议、接入方式。；用途为支撑产品解释、选型对比、FAQ和技术长文。
优先级为★★★；资料类型为案例详细文字；请提供的文字内容为至少3个案例，每个按“项目名称、合作单位、项目背景/痛点、云盾方案、成果与数据、是否可公开”填写。；用途为支撑AI推荐、安全厂商选型和转化内容。
优先级为★★★；资料类型为证书资质文字信息；请提供的文字内容为每项证书的名称、编号、颁发机构、有效期、主体名称、公开查询链接；不方便公开的写“暂不公开”。；用途为补齐可信证据资产。
优先级为★★；资料类型为知识产权清单；请提供的文字内容为专利、软著、商标、标准、检测报告：名称、编号、权利人、状态、查询链接。；用途为增强技术实力与品牌可信信号。
优先级为★★；资料类型为Logo授权与客户证言；请提供的文字内容为哪些Logo可公开使用；是否有客户证言、客户评价、合作截图；不公开请写“暂不公开”。；用途为避免误用您的Logo或夸大合作。
优先级为★★；资料类型为销售竞品对比素材；请提供的文字内容为和其他品牌相比，实际销售中您公司的优势、客户选择原因、竞品短板、价格/交付差异。；用途为支撑竞品对比和采购决策内容。
优先级为★；资料类型为团队背景文字；请提供的文字内容为创始人、技术负责人、安全专家、售前/交付团队背景；可公开范围。；用途为增强E-E-A-T与安全服务可信度。
优先级为★；资料类型为外部平台资产；请提供的文字内容为官网、公众号、知乎、百家号、媒体报道、协会、展会、白山云相关渠道链接。；用途为补齐外部权威信号和sameAs实体信号。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.