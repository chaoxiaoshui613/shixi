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

Document: Web安全加速解决方案.pdf [part 1]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 白山边缘云平台 — [product] 白山云构建的边缘云平台，整合网络、安全、算力。
  - 全球异构资源调度 — [concept] 白山边缘云平台的核心技术之一，指对全球异构资源的调度能力。
  - 全球高性能网络 — [concept] 白山边缘云平台的核心技术之一，指高性能的全球网络。
  - 边缘云原生技术 — [concept] 白山边缘云平台的核心技术之一，指边缘场景下的云原生技术。
  - 边缘安全技术 — [concept] 白山边缘云平台的核心技术之一，指边缘场景下的安全技术。
  - 云盾安全 — [product] 白山云全资收购的安全产品线名称。
  - 云原生 — [concept] 一种基于云计算架构的应用开发和部署理念。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - 白山边缘云 — [product] 提供融合安全能力的边缘云平台
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - 白山云盾Web安全加速 — [contact] 白山云推出的Web安全加速产品名称。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 白山云盾Web安全加速
全球互联|迅捷响应|安全可靠|敏捷创新
2024年12月
目录 TENTS 
白山云概况 
Web安全加速产品篇 
Web安全加速实践篇 
Web安全加速案例篇
白山云概况
## 关于白山云
白山云成立于2015年，作为创新的独立边缘云服务提供商，员工人数500+，技术人员占比65.8%，全球提供14地办公：贵阳(总部)、北京、厦门、上海、深圳、广州、成都、香港、迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡。
白山边缘云平台依托全球异构资源调度、全球高性能网络、边缘云原生技术和边缘安全技术四大核心技术，构建全球网络、安全、算力三位一体的边缘云平台。为企业提供全球网络基础设施服务、边缘算网一体化服务、内容和应用分发服务、网络安全服务、数字化转型API治理与安全服务。
目前，我们已建立了遍布全球的边缘网络，超过1700个边缘节点，储备带宽80T+，海外防御能力4.5T+，遍布海内外城市300+，每日处理全球请求数6000亿+，已覆盖政府以及能源、交通、金融、制造、医疗、地产、互联网、电商、游戏等众多行业，为1000+家企业客户提供安全可靠的高性能服务。
## 全球布局的分支与员工
500+
复合型创新人才
65.8%
技术人员占比
## 14地办公
贵阳（总部）、北京、厦门、上海、淮南、深圳、广州、香港
迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡
## 白山云八年历程
2015-2018
初创期CDN切入构建基础网络资源
抓住移动互联网及短视频行业红利切入头部 KA客户
• 通过CDN形成云资源的全国性布局
• 持续技术创新领跑行业
年收入突破 10亿元
## 2019-2022
发力安全，布局IoT产品矩阵化布局
云资源全球化扩张，重点覆盖东南亚
全资收购云盾安全，形成完整安全产品线
国家能源等IoT领域落地，形成完善垂直行业解决方案
年收入突破 20亿元
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.