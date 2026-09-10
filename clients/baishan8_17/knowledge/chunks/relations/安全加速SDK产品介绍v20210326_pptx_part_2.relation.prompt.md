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

Document: 安全加速SDK产品介绍v20210326.pptx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 缓存 — [concept] 缓存数据
  - 清洗能力 — [concept] 产品参数中描述流量清洗能力的指标
  - 高防SAAS — [concept] 以软件即服务模式提供的DDoS防护方案
  - 边缘防护节点 — [concept] 部署在网络边缘的防护节点
  - 反向代理 — [concept] 一种代理服务器模式，隐藏被保护对象
  - 节点池 — [concept] 由多个防护节点组成的资源池
  - 调度系统 — [concept] 负责节点调度分配的系统
  - 人机识别算法 — [concept] 用于区分人类用户和机器程序的算法
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - DNS解析劫持 — [concept] 恶意篡改DNS解析结果的行为
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 攻击目标 — [concept] 黑客试图攻击的对象
  - 高防 — [jargon] 高防IP或高防服务

---BEGIN DOCUMENT---
## **基于高防SAAS的防护方案**
**防护特点**
• - 基于SAAS云平台，防护前置到边缘防护节点；
• - 通过反向代理方式，隐藏被保护对象，进攻方无法获知攻击目标，实现了替身式云防护；
• - 攻击全部牵引到防御节点，依赖于节点池、调度系统、人机识别算法。
• - **传统防护不足**
**防护节点有限，单节点防护能力有限**
• - 防护节点数量有限，攻防资源严重不对等；
• - 抗海量攻击能力有限，大攻击情况下，节点稳定性差；
• - 节点调度分配集中化，节点宕机切换延迟高，对客户业务影响面大；
**DDoS被动挨打**
**DDoS资源军备竞赛**
**防护方法单一、防护成本高**
• - CC粗颗粒度防护，依赖人工设置防护策略，漏防、误防严重；
• - 防护能力依赖带宽大小和清洗能力，防护成本高；
**DNS解析风险高**
• - DNS解析生效慢，缓存机制下节点切换延迟高；
• - 通过DNS解析，节点被暴露，更有DNS解析劫持、查询攻击风险；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.