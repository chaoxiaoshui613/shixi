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

Document: 安全加速SDK产品介绍v20210326.pptx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - 业务数据 — [concept] 业务相关的数据
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - MemcachedDDoS攻击 — [concept] 利用Memcached服务器放大流量的DDoS攻击类型
  - 高防IDC — [concept] 提供高防能力的互联网数据中心
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 攻击目标 — [concept] 黑客试图攻击的对象
  - 高防 — [jargon] 高防IP或高防服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 游戏 — [concept] 电子游戏或网络游戏

---BEGIN DOCUMENT---
（文档开头）
• - **安全加速SDK产品介绍**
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
• - **DDoS攻击现状**
黑客
控制器
肉鸡
用户
客户端
服务器
**01**
**02**
**03**
**04**
**大流量攻击常态化**
• - 2018年3月一起Memcached DDoS攻击，峰值达1.7 Tbps标志着DDoS攻击T级时代已经来临。
**CC攻击越来越精细化**
• - IDC、PC、IoT、移动端，深度模拟业务数据发起攻击；
• - 低频攻击防御难度大。
**游戏行业仍然为DDOS首先对象**
• - 游戏行业依然是DDoS攻击的首选对象，其中手机游戏是主要攻击目标。
**攻击服务高度自动化**
• - DDOS黑色产业链快速演进，攻击服务平台化、自助化，几秒内可实现超大流量攻击。
• - **传统防护方案**
## **基于高防IDC的防护方案**
**防护特点**
• - 基于高防IDC防护方案，以IDC为中心，单点服务能力有上限；
• - 进攻方有明确目标；
• - 防守方通过肉搏的方式对抗，攻击有多大，就储备多大的带宽资源。
• - **传统防护方案**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.