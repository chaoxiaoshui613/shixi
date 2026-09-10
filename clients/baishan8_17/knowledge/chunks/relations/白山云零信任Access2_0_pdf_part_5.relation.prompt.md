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

Document: 白山云零信任Access2.0.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 访问策略 — [concept] 针对不同应用场景制定的访问控制规则
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全加固 — [concept] 提升系统安全性的措施
  - 勒索病毒 — [concept] 一种恶意软件，感染后勒索用户
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 单点登录 — [concept] 一次登录访问多个应用的身份认证方式
  - 联合身份认证 — [concept] 多个系统联合进行身份认证
  - 白山云Access产品架构 — [concept] 白山云Access产品的架构
  - 白山云Access场景架构 — [concept] 白山云Access在不同场景下的架构
  - 白山云Access安全体系 — [concept] 白山云Access的安全体系
  - 内网隐身 — [concept] 隐藏内网IP和端口，使内网不可见的安全能力
  - 可信身份体系 — [concept] 通过一键免密登录构建的可信身份认证体系
  - 最小粒度动态授权 — [concept] 基于多维度属性动态构建细粒度访问控制策略的授权机制
  - 策略引擎 — [concept] 根据用户、设备、应用及上下文构建访问控制策略的引擎
  - 访问基线设定 — [concept] 设定普通应用和敏感应用访问所需满足的安全条件
  - 链路安全加固保护 — [concept] 基于边缘云融合安全能力对链路进行安全加固的保护措施
  - 白山边缘云 — [product] 提供融合安全能力的边缘云平台
  - 数据安全可控 — [concept] 基于AI实现数据可视、流转监测、风险感知、泄密追溯和加密使用的安全能力
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - UEBA — [acronym] 用户和实体行为分析，用于检测异常行为
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 动态授权 — [concept] 基于身份和上下文动态调整授权
  - 最小授权 — [concept] 安全原则，只授予完成任务所需的最小权限
  - BaishanCanvas平台 — [product] aliases=BaishanCanvas 白山云的核心平台，提供网络、安全、算力能力
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 服务连接器
• 多数据中心连接（云上云下）
• 各类应用服务注册管理
• 应用代理
• 应用访问统一入口
• 访问策略定制
• 持续评估
• 动态调整授权
• 评估结果动态调整控制策略
## 白山云Access产品架构
• 基于代理服务，隐藏内部服务；
• 禁止外部向企业内部的入向访问连接，确保内部服务安全。
## 白山云Access场景架构
为企业提供简单、快速、安全的内网和互联网访问服务，确保分布在全球各地的用户都能随时随地、快速安全地访问企业本地和云上资源。
## 白山云Access安全体系
基于零信任理念，构建端到端的五维安全纵深防御体系，保障网络安全性、访问安全性。
## 安全联动
SASE：Baishan Canvas统一平台能力/第三方能力：SIEM、SOAR、UEBA多平台协作（按需集成）
## 安全加固
Baishan Canvas统一平台WAF、抗DDoS（按需开通）
## 最小授权
应用粒度授权，仅针对校验有权限的用户建立连接
## 身份认证
单点登录、联合身份认证、自动化服务认证
## 内网隐身
连接器单向连接，隐藏内网IP和端口
## 应用服务安全隐身
隐藏企业内的应用及服务，外界找不到攻击对象
## 构建可信身份体系
一键免密登录，安全访问所有应用服务
## 最小粒度动态授权
策略引擎根据用户、设备、应用、以及上下文，构建端到端多维度属性的动态细粒度访问控制策略，实现最小粒度授权，保障内网应用安全。
## 访问基线设定
普通应用访问：
是否安装杀毒软件
 网络环境是否安全 ✓
连接IP是否为IP库异常IP
## 敏感应用访问：
 是否安装杀毒软件 ✓
 是否打开系统防火墙 ✓
 是否安全最新的系统补丁 ✓
 网络环境是否安全✓
 连接IP是否为IP库异常IP ✓
 用户行为是否异常 ✓
## 基于威胁情报实现安全接入互联网
确保任何一台终端、任何一个办公职场安全地接入到互联网，有效防护恶意软件、勒索病毒、APT攻击、钓鱼链接、非法站点等多种新型高级威胁，实现检测、拦截、定位、取证一体化。
## 链路安全加固保护
基于白山边缘云的“一网”融合安全能力（SASE）
## 数据安全可控
基于AI构筑 “数据能看清、流转可监测、风险能感知、泄密可追溯、加密可使用”的核心能力
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.