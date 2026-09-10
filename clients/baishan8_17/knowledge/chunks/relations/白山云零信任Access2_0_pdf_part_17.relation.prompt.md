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

Document: 白山云零信任Access2.0.pdf [part 17]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 免客户端模式 — [concept] 无需安装客户端即可接入零信任网络的模式
  - 客户端模式 — [concept] 通过安装轻量级客户端接入零信任网络的模式
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 全球边缘网络 — [concept] 白山云在全球部署的边缘网络，提供高性能连接
  - 安全兜底 — [concept] 提供全网安全能力作为兜底保障
  - 免网络改造 — [concept] 无需修改现有网络架构即可部署
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - 零信任网关 — [concept] 零信任架构中的网关组件
  - 零信任连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 云上云下协同办公 — [concept] 一种办公场景，涉及云上和云下资源的协同访问
  - IM工具远程访问 — [concept] 通过即时通讯工具远程访问企业内部应用
  - 内网服务代理 — [concept] 代理内网服务访问的组件
  - 最小授权 — [concept] 安全原则，只授予完成任务所需的最小权限
  - 统一用户管理 — [concept] 集中管理用户身份和权限的功能
  - 访问审计 — [concept] 记录和审查访问行为的功能
  - 访问加速 — [concept] 加速访问速度的功能
  - 域名管理 — [concept] 管理域名的功能
  - 原生模式 — [concept] 通过客户端访问应用的模式
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web模式 — [contact] 通过浏览器访问应用的模式

---BEGIN DOCUMENT---
## 白山云零信任PK传统VPN
上文：证书或插件安装，支持在所有能；其他常见零信任为大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书。
第1列为打开浏览器的终端中便捷访问内部Web应用。
第1列为报价透明简单，按用户数+带宽收费，高性价比；白山云零信任为报价复杂昂贵，硬件设备+多套系统授权。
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.