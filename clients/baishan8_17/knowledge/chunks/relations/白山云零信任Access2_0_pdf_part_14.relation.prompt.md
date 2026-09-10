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

Document: 白山云零信任Access2.0.pdf [part 14]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 统一门户 — [concept] 作为访问入口的统一界面，集成身份认证
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - MFA — [acronym] 多因素认证，用于增强身份验证安全性
  - SSO — [acronym] 单点登录，允许用户一次认证访问多个应用
  - UEBA — [acronym] 用户和实体行为分析，用于检测异常行为
  - 隧道分离 — [concept] 按需将流量分流，仅将必要流量发送至企业网络
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 全隧道模式 — [concept] 所有流量都通过隧道传输的模式
  - 按需最小化授权 — [concept] 根据需求授予最小权限的授权模式
  - 动态授权 — [concept] 基于身份和上下文动态调整授权
  - 静态一次性授权 — [concept] 固定且一次性的授权方式
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - 访问加速 — [concept] 加速访问速度的功能
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 白山云零信任PK传统VPN
上文：设备+多套系统授权 服务支持 7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航 根据付费能力，提供相应等级服务，通常安全服务外包
表格1：
列包括：对比项、细分项、VPN、Access。
对比项为安全；细分项为权限维度；VPN为网络维度，全部开放；Access为应用维度，按需最小化授权。
对比项为资源保护；细分项为需要暴露VPN资源；VPN为资源隐藏。
对比项为授权模式；细分项为静态一次性授权；VPN为基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等）。
对比项为可视化；细分项为简单可见性；VPN为用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见。
对比项为性能；细分项为多数据中心连接；VPN为绕路，云上不支持硬件部署；Access为直连，不绕路。
对比项为隧道分离；细分项为全隧道模式，访问互联网受限；VPN为按需进行隧道分拆，只有需要的流量才进入企业。
对比项为访问方式；细分项为客户端和服务直连，由网络运营商路由，涉及跨网；VPN为边缘就近访问，更智能、更轻量化、访问加速。
对比项为可靠性；细分项为负载受限，冗余性差；VPN为可用性高，性能更优，按需适配服务资源。
对比项为部署维护；细分项为配置部署；VPN为架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本；Access为不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低。
对比项为扩展性；细分项为变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。；VPN为快速扩展，增加连接器资源即可。
对比项为管理；细分项为不同安全服务不同专用管理界面；VPN为不同安全服务，统一管理界面。
对比项为安全维护；细分项为排错、监控漏洞、应用补丁、安装升级，上手成本高；VPN为内部应用漏洞免疫，按需更新服务，降低上手成本。
对比项为用户体验；细分项为易用性；VPN为简单易用，但需要手动维护访问资源、客户端等；Access为简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口。
对比项为延时；细分项为互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳；VPN为专网接入，低延时访问隧道分离，业务直连，访问体验好。
对比项为成本；细分项为财务支出；VPN为硬件购买，提前购买；Access为无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.