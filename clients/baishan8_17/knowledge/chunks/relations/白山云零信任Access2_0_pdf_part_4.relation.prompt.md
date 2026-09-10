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

Document: 白山云零信任Access2.0.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 访问策略 — [concept] 针对不同应用场景制定的访问控制规则
  - 访问规则 — [concept] 用于控制访问请求的完整规则
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 智能选路 — [concept] 智能选择网络路径的技术
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 零信任网络 — [concept] 基于零信任理念构建的网络
  - ForresterResearch — [product] 研究和咨询公司，提出零信任概念
  - 零信任SASE成熟度能力评估 — [concept] 评估零信任SASE成熟度的认证
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 边缘节点统一管控 — [concept] 对边缘节点进行统一管理的功能
  - 边缘链路智能选路 — [concept] 智能选择边缘链路的功能
  - 协议优化 — [concept] 优化网络协议以提升性能
  - 智能监控 — [concept] 利用智能技术进行监控
  - 智能灾备 — [concept] 利用智能技术进行灾难备份
  - 权威威胁情报 — [concept] 来自权威来源的威胁情报
  - 统一应用门户 — [concept] 统一的应用访问入口
  - 单点登录 — [concept] 一次登录访问多个应用的身份认证方式
  - 联合身份认证 — [concept] 多个系统联合进行身份认证
  - 身份认证体系 — [concept] 用于身份认证的系统
  - 智能调度引擎 — [concept] 智能调度资源的引擎
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 访问策略引擎 — [concept] 管理访问策略的引擎
  - 策略引擎 — [concept] 根据用户、设备、应用及上下文构建访问控制策略的引擎
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - SASE成熟度能力 — [concept] 对SASE能力的成熟度评估。
  - IaaS — [acronym] 基础设施即服务，云服务的一种模式
  - PaaS — [acronym] 平台即服务，云服务的一种模式
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.