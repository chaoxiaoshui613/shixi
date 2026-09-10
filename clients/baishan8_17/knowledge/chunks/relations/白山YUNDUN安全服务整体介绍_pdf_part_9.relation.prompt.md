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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 三级 — [concept] 该资质认证的等级，表示三级
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 国家信息安全等级保护三级认证 — [concept] 中国国家信息安全等级保护的三级认证。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 重保 — [concept] 重大活动安全保障服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - HVV — [acronym] 重要时期（如护网行动）的缩写
  - 安全加固 — [concept] 提升系统安全性的措施
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 战前巩固 — [concept] 安全服务中的战前巩固环节
  - 战时重保 — [concept] 安全服务中的战时重保环节
  - 驻场服务 — [product] 派驻人员现场提供安全服务
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - SOC2 — [concept] 服务组织控制报告，一种审计标准
  - ITSS — [acronym] aliases=信息技术服务标准 信息技术服务标准
  - 国家信息安全漏洞库兼容性资质证书 — [concept] 国家信息安全漏洞库的兼容性认证资质
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - Grafana — [product] 开源数据可视化套件
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 02.战前巩固
• 应急演练
• 安全意识培训
• 安全加固
## 03.战时重保
• 驻场服务
• 7\*24重保服务
## 客户要求
• 作为核心外网防护角色，需确保展会期间无安全事故发生
## 重保服务收益
• 事前通过渗透测试，发现威胁8处，并辅导完成加固
• 共检测到恶意扫描攻击7000余次
• 共封禁IP200余个
• 零安全事故
## 客户要求
• HVV保障，保障防守成功
## 重保服务收益
• 通过安全培训强化员工安全意识
提前检测到弱口令问题30余处、高中危漏洞10余个、暴露资产10余个
• 15天值守，完成溯源应急12次，成功完成防守
## 关于白山云科技
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。
## 0地办公
贵阳（总部） 上海（YUNDUN）北京、厦门、深圳、广州、成都、长沙、西雅图、新加坡
510+
已提交专利申请
270+
已获得专利
80+
计算机软件著作权
2017年，白山云被认定为国家高新技术企业白山云为开源数据可视化套件Grafana贡献核心代码
## 参与行业机构、协会
CMMI(软件能力成熟度模型)三级
## 国家信息安全等级保护三级认证
可信云认证
SOC 2(服务组织控制报告)
ITSS(信息技术服务标准)三级
国家信息安全漏洞库兼容性资质证书
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.