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

Document: 白山云零信任Access2.0.pdf [part 11]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - A记录 — [concept] 将域名解析到IP地址的DNS记录类型
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 登录日志 — [concept] 记录用户登录时间、用户名、IP等信息的日志
  - 操作日志 — [concept] 记录用户操作行为的日志
  - 访问日志 — [concept] 记录用户访问应用和资源情况的日志
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 统一门户 — [concept] 作为访问入口的统一界面，集成身份认证
  - 自托管应用 — [concept] 企业自行托管的应用类型
  - 协议应用 — [concept] 支持远程连接服务器的协议类型集合
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 混合云 — [concept] 结合公有云和私有云的环境
  - 私有数据中心 — [concept] 企业自有的数据中心
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - SDK服务 — [concept] 软件开发工具包服务，用于集成安全功能
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - 混合办公 — [concept] 结合远程和现场办公的工作模式
  - 免客户端模式 — [concept] 无需安装客户端即可接入零信任网络的模式
  - 客户端模式 — [concept] 通过安装轻量级客户端接入零信任网络的模式
  - YUNDUN边缘节点 — [product] aliases=白山云边缘节点 白山云提供的边缘节点，用于应用接入和流量转发
  - VNC — [acronym] 虚拟网络计算协议，用于远程桌面控制
  - RDP — [acronym] 远程桌面协议，用于远程桌面连接
  - OIDC — [acronym] 开放ID连接协议，用于身份认证
  - SAML — [acronym] 安全断言标记语言，用于身份认证
  - CAS — [acronym] 中央认证服务，用于单点登录
  - SaaS应用模板 — [concept] 预置的SaaS应用接入模板
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 轻量级客户端 — [product] 轻量级的客户端软件，用于接入网络。
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 传统方式访问信息系统
• 云上、云下不同服务，需要员工自身手动维护；
• 不同浏览器、不同电脑，存在很大差异；
## 基于Access的统一门户访问
• 企业统一管理，不同用户，不同授权，展示授权界面
• 图形化，自定义，便于应用访问
• 信息存储于云端，无需用户手动保存
## Access助力便捷混合办公
▲Pad办公
## 统一应用管理
• 自托管应用、协议应用、SaaS应用，统一界面，随时增删应用、添加/删除授权
## 统一通路管理
• 多数据连接器，统一管理多数据中心（多云、混合云、多私有数据中心）
## 统一权限管理
• 分组等，按用户权限，授权应用，未授权不可访问
## 统一平台加固安全
• WAF、抗DDoS、SDK服务
## 统一审计管理
• 操作日志、访问日志、登录日志。联动SIEM处理
## 自建应用
免客户端模式接入
各业务系统域名DNS解析A记录/CNAME记录指向到 YUNDUN边缘节点的IP/域名，完成应用接入
客户端模式接入
借助轻量级客户端，将终端访问流量就近转发至白山边缘节点，并执行统一的安全控制策略
支持两种不同模式应用接入
## 协议应用
VNC
RDP
可使用YUNDUN提供的协议应用服务远程连接到服务器，支持的协议类型包括：SSH、VNC、RDP；
支持OIDC、SAML、CAS等协议类型的SaaS应用同时内置上百种 SaaS应用模板适配
## 基于边缘节点的一体化“网络+安全”能力
网络服务+应用服务+零信任服务；全球边缘节点，接管客户的业务系统；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.