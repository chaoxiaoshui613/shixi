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

Document: 安全加速SDK产品介绍v20210326.pptx [part 5]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - 一机一密 — [concept] 每台设备使用独立密钥的加密机制
  - 一链一密 — [concept] 每个TCP连接使用独立密钥的加密机制
  - 加密隧道 — [concept] 安全加速SDK与防护节点之间建立的加密通信通道
  - 全网安全加速 — [concept] 提供全网范围内的安全加速功能
  - 智能选路 — [concept] 智能选择网络路径的技术
  - 弱网加速 — [concept] 在弱网络环境下提升传输速度的技术
  - UDP多路传输 — [concept] 使用UDP协议进行多路传输的技术。
  - 拥塞调度 — [concept] 根据网络拥塞状况进行调度
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AI安全大脑 — [product] 基于人工智能的安全分析决策系统
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 环境检测 — [concept] 检测终端运行环境的安全状态。
  - 业务流量 — [concept] 业务系统产生的网络流量。
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - 多云BGP节点 — [concept] 跨多个云服务商的BGP网络节点
  - 数据加密传输 — [concept] SDK提供的数据加密传输功能模块。
  - 自研加密算法 — [concept] 自主研发的加密算法，用于对业务数据进行加密处理
  - 设备信誉值 — [concept] aliases=终端信誉值 用于评估终端设备可信度的数值
  - 攻击溯源 — [concept] 追溯攻击来源和攻击事件的过程
  - 设备信誉 — [concept] 设备信誉等级，如普通、优质、风险
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 高防 — [jargon] 高防IP或高防服务
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 访问加速 — [concept] 加速访问速度的功能

---BEGIN DOCUMENT---
## **防御思路演进**
上文：调度，节点切换秒级生效；
• - 区别对待真正访客和黑客，将不同流量引至不同节点组或虚拟节点，设备指纹唯一，可实现攻击设备回溯，攻击溯源。
**高防资源兜底**
• - 硬性带宽资源储备，即使节点被攻击也可无限兜底对抗；
**IOS**
**Android**
**设备指纹、终端环境信息上报**
**边缘节点组**
**防护节点组1**
**防护节点组2**
**防护节点组3**
**Windows**
**...**
**实时分析**
调度隔离
**智能调度**
**AI安全大脑**
**设备信誉值**
**链路质量**
**节点健康值**
**攻击调度**
• - **应用场景**
**免疫CC攻击**
SDK与防护节点建立加密隧道，接管客户端与服务端的网络连接，使用自研加密算法对数据进行加密，对每一个 TCP 连接都会进行身份认证，丢弃未通过验证的非法连接，100%防御CC攻击。
**加密隧道**
SDK与防护节点建立加密隧道，一机一密、一链一密，先校验后连接，保证数据连接的合法性，杜绝非法流量，数据加密防止数据被监听、被嗅探。
**高精度防护**
黑客攻击一次，攻击IP将被精确识别，攻击设备和IP将不再可用，打破防护资源不对称问题，具备0漏防、0误伤的精准防护能力**。**
**APP**
**IOS Android Windows**
**加密隧道**
**SDK**
**边缘节点组**
**防护节点组1**
**防护节点组2**
**防护节点组3**
**...**
**校验通过**
**日志分析**
**配置管理**
**业务服务器**
• - **应用场景**
**全网安全加速**
**依托白山全球边缘云网络，实现就近网络节点接入，结合智能选路、UDP多路传输、拥塞调度、全球加速等技术，实现APP全球访问加速**
**数据安全**
数据加密传输，攻击者无法抓包获取业务相关数据，无法进行伪造和重放攻击请求。
**访问加速**
全球1000+多云BGP节点，就近调度；
**智能调度取代DNS解析，无解析延时。**
**APP**
**业务流量**
**IOS Andorid Windows**
**SDK**
**全球1000+多云BGP节点**
**UDP多路传输**
**弱网加速**
**智能选路**
**全球加速**
**拥塞调度**
**...**
**专线**
**业务服务器**
• - **应用场景**
**终端环境检测**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.