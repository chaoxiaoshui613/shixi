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

Document: 安全加速SDK产品介绍v20210326.pptx [part 7]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - QPS — [concept] 每秒查询数，产品性能指标
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 多云BGP节点 — [concept] 跨多个云服务商的BGP网络节点
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 精准运营 — [concept] 基于精确数据进行的运营活动
  - 高防 — [jargon] 高防IP或高防服务
  - 安全防御 — [concept] 防御网络攻击的能力
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 游戏 — [concept] 电子游戏或网络游戏

---BEGIN DOCUMENT---
## **防御思路演进**
上文：输、全球加速等技术，取代DNS解析确保服务的低延迟和高可靠。
• - **取代DNS解析**
• - **1000+多云BGP节点**
• - **秒级生效**
传统防护方案基于攻击流量收费，DDoS攻击趋于大流量常态化，防护成本高昂。
安全加速SDK不基于流量收费，套餐内兜底防御，极具性价比，用户无差别对待，均享受全力防御保障。
• - **低防御成本**
• - **高防御能力**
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
• - **客户案例一**
## **西南某大型棋牌游戏**
西南某大型棋牌游戏，接入前超大DDoS攻击，使用传统高防，防御成本高昂，防御效果差，CC几乎无解。玩家大量流失，损失惨重。
端逆向破解
APP加固
接入安全加速SDK后，成功抵御黑客长达一个月的各种DDoS和CC攻击，峰值分别达1.8T和200万QPS以上，防御非常稳定。游戏接入至今完美防御各类攻击，稳定运营，当前日活稳定在2w左右。
• - **客户案例二**
## **深圳某区块链企业**
深圳某区块链企业，有多年区块链运营行业经验，数十款应用。接入前，经常有超大DDoS和CC攻击，使用多家传统高防IP，不仅防御成本高昂，防御效果差，用户大量流失。
接入安全加速SDK后，业务恢复正常，完全防御外部攻击。客户已经将旗下数十款应用已陆续接入安全加速SDK，接入后业务再未受到攻击影响，用户数量稳定回升，攻击运营恢复正常，日活稳定在6000左右。
• - **客户案例三**
## **某卫健委客户**
某卫健委客户，负责主管市内公共医疗卫生等监管工作，需要移动端APP的安全防护解决方案，保证移动端业务的安全稳定，构建卫健委整体网络安全防御体系。
基于安全加速SDK，构建可信安全网络，杜绝未经认证的一切流量，有效解决针对APP的各类安全威胁，阻断非法入侵；提供精准访问控制能力，日均命中规则6000+次，日均访问量500w+，安全数据可视化展示，助力精准运营。
• - **THANK YOU**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.