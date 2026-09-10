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

Document: 白山云零信任Access2.0.pdf [part 13]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 防DDoS — [concept] 防止分布式拒绝服务攻击的功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - 零信任网络 — [concept] 基于零信任理念构建的网络
  - 免客户端模式 — [concept] 无需安装客户端即可接入零信任网络的模式
  - 客户端模式 — [concept] 通过安装轻量级客户端接入零信任网络的模式
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 全球边缘网络 — [concept] 白山云在全球部署的边缘网络，提供高性能连接
  - 智能路由 — [concept] 根据网络状况自动选择最优路径的技术
  - 多协议层加速 — [concept] 在多个协议层进行加速的技术
  - 安全兜底 — [concept] 提供全网安全能力作为兜底保障
  - 高防DDoS — [concept] 针对分布式拒绝服务攻击的高防护能力
  - 连接器出向机制 — [concept] 连接器仅发起出向连接，关闭入向端口的安全机制
  - 安全基座 — [concept] 提供基础安全能力的平台或架构
  - 出向机制 — [concept] 仅允许出站连接，关闭入向端口的机制
  - 端口隐藏 — [concept] 隐藏网络端口以降低暴露风险的技术
  - 免网络改造 — [concept] 无需修改现有网络架构即可部署
  - 秒级扩容 — [concept] 在秒级时间内完成资源扩容
  - 免浏览器设置 — [concept] 无需修改浏览器设置即可访问应用
  - 免证书或插件安装 — [concept] 无需安装证书或浏览器插件
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - 零信任网关 — [concept] 零信任架构中的网关组件
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 白山云零信任PK传统VPN
上文：购买，提前购买 无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报 人员成本 专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间
表格：白山云零信任 其他常见零信任 网络能力 借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接 通常无网络优化能力，难以保障偏远地区访问体验 • 1000+全球边缘节点 • 无边缘节点建设 智能路由和和多协议层加速 • 缺少网络层加速能力积累 免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容 网关部署复杂，维护升级成本高，动辄数月 运维成本 • 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供 ·通常需要自行部署零信任节点，先期部署实施成本高； 节点，白山云统一部署代维； • 客户承担节点维护和升级成本 • 免节点维护和升级，白山云全网自动升级 • 扩容成本高，通常需要升级甚至替换节点网关设备 • 节点带宽秒级扩容 安全兜底 10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底 安全积累不足，同时需要考虑零信任产品自身安全风险 • 连接器出向机制，可关闭所有入向端口，实现内网彻底隐身 • 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险 • 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全 •历史安全能力积累未与现有零信任体系融合，能力割裂独立 • 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动 • 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风 升级，无需担心零信任产品自身安全风险 险；同时产品漏洞风险需要运维手动升级修复 办公体验 免客户端和客户端模式按需组合 • 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能 大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书 打开浏览器的终端中便捷访问内部Web应用 报价透明简单，按用户数+带宽收费，高性价比 报价复杂昂贵，硬件设备+多套系统授权 服务支持 7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航 根据付费能力，提供相应等级服务，通常安全服务外包
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.