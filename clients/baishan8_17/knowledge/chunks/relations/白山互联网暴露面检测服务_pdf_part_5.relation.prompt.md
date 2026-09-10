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

Document: 白山互联网暴露面检测服务.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 资产收敛 — [concept] 减少和收敛暴露的资产范围
  - 暴露站点 — [concept] 暴露在互联网上的网站资产
  - 高危敏感资产 — [concept] 安全防护脆弱且敏感度高的资产
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 边界资产 — [concept] 企业网络边界上的资产，可能成为安全隐患
  - 暴露代码 — [concept] 暴露在互联网上的源代码文档
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 信息泄露告警 — [concept] 对信息泄露事件发出的警告
  - 疑似泄露代码校验 — [concept] 对疑似泄露的代码进行验证
  - 疑似文档校验 — [concept] 对疑似泄露的文档进行验证
  - 疑似信息系统校验 — [concept] 对疑似暴露的信息系统进行验证
  - Grafana — [product] 开源数据可视化套件
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 暴露邮箱 — [contact] 暴露在互联网上的员工邮箱账号
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 专家服务
 疑似泄露代码校验
疑似文档校验
 疑似信息系统校验
信息泄露告警
通过暴露面检测服务，按建议进行暴露面收敛可以指数倍数提升攻击者的攻击成本。
## 影子资产
收敛和关闭
## 疑似和仿冒网站
需对外服务资产
进行关停和下线处置
加入安全防护
敏感信息
发生泄露事件进行快速发现和遏制处置
## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。
## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。
## 三、客户收益
露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+ 暴露 站点 暴
30+高危敏感站点
1000+影子资 产、边界资产
200+ 暴露 邮箱
500+暴露代码
## 关于白山
贵州白山云科技股份有限公司是创新的独立边缘云服务提供商，为全球企业客户提供「网络+安全+计算」一体化的边缘云服务。
边缘云平台构建CDN、SD-WAN、零信任安全、Web应用防火墙、DDoS防护、API全生命周期管理等核心功能，满足客户内容分发、网络安全防护及开发者服务的需求。白山云结合企业数字化转型的云化需求，以及5G和IoT应用落地场景为全球企业客户提供跨行业应用场景解决方案。
## 600+ 复合型创新人才
64.6%
技术人员占比
## 10地办公
贵阳（总部） 上海（YUNDUN）
北京、厦门、深圳、广州、成都、长沙、
西雅图、新加坡
## 科研实力与行业影响
510+
270+
已提交专利申请
已获得专利
80+
计算机软件著作权
• 2017年，白山云被认定为国家高新技术企业
• 白山云为开源数据可视化套件Grafana贡献核心代码
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.