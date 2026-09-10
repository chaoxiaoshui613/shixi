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

Document: 白山云零信任Access2.0.pdf [part 18]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 全网加速 — [concept] 覆盖全球的网络加速服务
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 安全加固 — [concept] 提升系统安全性的措施
  - 红蓝对抗 — [concept] 模拟攻击与防御的网络安全演练方式
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 策略引擎 — [concept] 根据用户、设备、应用及上下文构建访问控制策略的引擎
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - 零信任网关 — [concept] 零信任架构中的网关组件
  - 内网服务代理 — [concept] 代理内网服务访问的组件
  - 访问审计 — [concept] 记录和审查访问行为的功能
  - 访问加速 — [concept] 加速访问速度的功能
  - 统一身份认证 — [concept] 统一管理用户身份认证的机制
  - 管理引擎 — [concept] 管理平台配置和运行的引擎
  - 链路加密传输 — [concept] 对传输链路进行加密的技术
  - 互联网业务统一访问入口管控 — [concept] 统一管理互联网业务访问入口的安全措施
  - 端到端物联网安全 — [concept] 针对物联网设备的端到端安全方案
  - 零信任SIM卡 — [product] 用于物联网设备安全接入的SIM卡
  - 持续风险评估引擎 — [concept] 持续评估安全风险的引擎
  - 多因子身份验证 — [concept] 使用多种验证方式确认用户身份的安全机制
  - 用户行为分析 — [concept] 分析用户操作行为以发现安全威胁的技术
  - LOG4J2 — [concept] 一个Java日志库，此处指其安全漏洞
  - 资源访问加速 — [concept] 加速资源访问的功能
  - 访问安全保障 — [concept] 保障访问过程安全的能力
  - 访问服务审计 — [concept] 对访问行为进行审计记录
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.