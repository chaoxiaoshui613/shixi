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

Document: 安全加速SDK产品介绍v20210326.pptx [part 3]

Known glossary terms (extract relations ONLY between these):
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 节点池 — [concept] 由多个防护节点组成的资源池
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - 端边云一体化架构 — [concept] 结合终端、边缘和云端的整体架构
  - 设备风险识别 — [concept] 识别设备风险状态的功能
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - 可信通信 — [concept] 确保通信过程可信的技术
  - 一机一密 — [concept] 每台设备使用独立密钥的加密机制
  - 一链一密 — [concept] 每个TCP连接使用独立密钥的加密机制
  - 加密隧道 — [concept] 安全加速SDK与防护节点之间建立的加密通信通道
  - 全网安全加速 — [concept] 提供全网范围内的安全加速功能
  - 多云BGP分布式节点 — [concept] 基于多云和BGP协议的分布式节点
  - 智能选路 — [concept] 智能选择网络路径的技术
  - 弱网加速 — [concept] 在弱网络环境下提升传输速度的技术
  - UDP多路传输 — [concept] 使用UDP协议进行多路传输的技术。
  - 拥塞调度 — [concept] 根据网络拥塞状况进行调度
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - 设备粒度调度 — [concept] 以设备为单位的调度方式
  - DDoS流量清洗 — [concept] 对DDoS攻击流量进行清洗的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - IOS — [concept] 苹果公司的移动操作系统。
  - 节点资源池 — [concept] 由多个节点组成的资源集合。
  - 加速节点池 — [concept] 用于加速的节点集合。
  - 高防节点池 — [concept] 提供高防御能力的节点集合。
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - 融合边缘平台 — [concept] 防护体系四大模块之一，提供边缘计算和防护能力。
  - 终端风险检测 — [concept] 对终端设备进行风险检测的能力。
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 调度策略 — [concept] 决定流量调度方式的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 高防 — [jargon] 高防IP或高防服务
  - 原生APP — [concept] 原生应用程序
  - 安全加固 — [concept] 提升系统安全性的措施
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏

---BEGIN DOCUMENT---
## **防御思路演进**
• - 实现了源服务器隐藏，云防护节点可以隐藏么？
• - 如何打破资源对抗的防御瓶颈？
• - 有没有一种方法可以取代DNS？
• - 如何进一步提升防御精准度？
**基于SDK的防护方案**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **产品功能**
**产品定位**
基于端边云一体化架构，解决PC客户端、移动端、IoT新场景下的DDoS/CC攻击和业务安全问题。
**产品功能**
**设备风险识别**
精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行，提供精准访问控制能力
**链路加密和可信通信**
高强度动态加密算法实现一机一密，一链一密，加密隧道保证数据传输安全，黑客无法抓包获取业务相关数据，无法做任何伪造和重放攻击请求
**全网安全加速**
全球 1000+多云BGP分布式节点，实现就近网络节点接入，结合智能选路、弱网加速、UDP多路传输、全球加速、拥塞调度等技术，确保服务超低延时和高可靠性
**智能调度**
融合风控、网络状态等多维度数据，智能分组调度、拥塞调度，取代DNS解析，无解析延迟，支持基于SDK的设备粒度调度，按需定制调度策略
典型客户
集结号游戏
上海互联网医院
• - **技术架构**
以全新算法、终端风险检测、大数据分析技术、海量分布式节点为基础，为游戏、金融、电商等行业APP应用推出的端安全解决方案。
**原生APP**
**IOS 安卓 Win**
**SDK**
**环境检查**
**数据加密**
**应用检查**
**数据混淆**
**业务安全**
**安全加固**
**链路加密**
**可信访问**
**1机1密**
**1链1密**
DDoS流量清洗
流量压制
黑洞牵引
……
**融合边缘平台**
**智能调度**
**节点资源池**
**加速节点池**
**高防节点池**
**业务系统**
**业务服务器**
**实时分析**
**云平台**
**配置管理**
**运营分析**
**智能分析**
**链路质量**
**实时监控**
**攻击定位**
**拆分调度**
**......**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.