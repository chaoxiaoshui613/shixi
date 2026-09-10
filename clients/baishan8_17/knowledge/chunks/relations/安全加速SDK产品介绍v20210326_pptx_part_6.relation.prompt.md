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

Document: 安全加速SDK产品介绍v20210326.pptx [part 6]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 缓存 — [concept] 缓存数据
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 节点池 — [concept] 由多个防护节点组成的资源池
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - 智能选路 — [concept] 智能选择网络路径的技术
  - UDP多路传输 — [concept] 使用UDP协议进行多路传输的技术。
  - 拥塞调度 — [concept] 根据网络拥塞状况进行调度
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 终端风险类型 — [concept] 终端设备存在的风险分类。
  - CPU架构 — [concept] 中央处理器的指令集架构。
  - 多版本SDK — [product] 支持多种终端平台的SDK版本。
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 环境检测 — [concept] 检测终端运行环境的安全状态。
  - 业务流量 — [concept] 业务系统产生的网络流量。
  - 节点资源池 — [concept] 由多个节点组成的资源集合。
  - 加速节点池 — [concept] 用于加速的节点集合。
  - 高防节点池 — [concept] 提供高防御能力的节点集合。
  - 正常流量 — [concept] 合法的、非攻击性的网络流量。
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - DDoS无限防 — [concept] 产品优势，宣称可无限防御DDoS攻击。
  - 风险隔离 — [concept] 对风险用户进行隔离的安全机制。
  - 灵活调度 — [concept] 灵活地调度资源。
  - 高防兜底 — [concept] 提供高防御能力作为最后保障。
  - 多云BGP节点 — [concept] 跨多个云服务商的BGP网络节点
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - DNS缓存 — [concept] DNS解析结果的缓存机制
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 攻击URL — [concept] 被攻击的URL地址
  - 高防 — [jargon] 高防IP或高防服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 多云 — [concept] 使用多个云服务提供商的环境

---BEGIN DOCUMENT---
## **防御思路演进**
上文：加速**
**智能选路**
**全球加速**
**拥塞调度**
**...**
**专线**
**业务服务器**
• - **应用场景**
**终端环境检测**
**多终端自动适应，深度优化多种协议，全面检测终端环境中的风险行为，自定义规则处理，实现精准访问控制**
**风险类型全面**
**精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行等终端环境风险。**
**精准访问控制**
支持IP、访客区域、设备指纹、终端系统、终端风险类型、单设备请求频率、CPU架构、设备名、应用名称、应用签名、请求端口等进行精准访问控制，根据业务情况定制专有防护策略。
**多版本SDK**
**IOS、Andorid、Windows多终端适应。**
**终端设备**
**SDK**
**环境检测**
**业务流量**
**节点资源池**
**加速节点池**
**智能调度**
**高防节点池**
**正常流量**
**阻断**
**精准访问控制**
**业务服务器**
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
• - **产品优势**
**DDoS无限防**
**免疫CC攻击**
**延迟低**
**性价比高**
传统DDoS防御依赖带宽资源对抗，节点数量有限，容易被逐一打死，节点切换延迟，大流量攻击时业务易卡顿、掉线。
安全加速SDK隐藏节点资源、动态调度、隔离风险、高防资源兜底，理论上可无限防御DDoS攻击，保障海量攻击下业务的平稳流畅。
• - **风险隔离**
• - **灵活调度**
• - **高防兜底**
传统CC防护无法快速识别CC攻击，针对低频攻击防护不佳，依赖策略防御，存在大量漏杀和误拦。
依托SDK链路加密，动态校验用户请求，拒绝非法访问，快速识别，即可响应，100%防御针对APP业务的CC攻击。
• - 快速识别、即刻响应
• - 数据加密，隐藏攻击URL
• - 0漏防、0误伤
传统防护方案需要DNS解析，DNS缓存引起节点切换延迟，更有DNS劫持、DNS攻击的风险。
SDK基于全球分布式节点，结合智能选路、就近网络节点接入、UDP多路传输、全球加速等技术，取代DNS解析确保服务的低延迟和高可靠。
• - **取代DNS解析**
• - **1000+多云BGP节点**
• - **秒级生效**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.