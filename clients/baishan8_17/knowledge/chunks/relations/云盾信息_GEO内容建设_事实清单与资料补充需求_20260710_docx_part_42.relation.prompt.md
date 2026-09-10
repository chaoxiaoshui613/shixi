You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 42]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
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
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
# **第二部分：需要您补充的文字资料**
上文：的 → 简单写几个要点（时间+客户+做了什么+大概效果），最好有可量化数据，我来后续润色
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

Extract concept relations. Return ONLY valid JSON per the schema.