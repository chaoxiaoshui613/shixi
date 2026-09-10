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

Document: Web安全加速解决方案.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - 纵深安全加速 — [concept] YUNDUN的产品理念，融合安全与加速。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 运营可视化 — [product] 将运营状态可视化展示的服务或功能。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 调度算法 — [concept] 用于根据终端信誉和攻击情况分配服务节点的算法
  - 高防 — [jargon] 高防IP或高防服务
  - 智能备源 — [concept] 智能备用源服务
  - 智能路由 — [concept] 根据网络状况自动选择最优路径的技术
  - 互联网 — [concept] 全球性的计算机网络系统
  - 生活服务 — [concept] 提供日常生活相关服务的行业
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 典型案例1：中国政府网
白山基于全球1700+节点、80T储备带宽，通过自身技术力量和专属的专家团队为中国政府网构建纵深安全加速动态保障体系，为两会重点保驾护航。在会前、会中、会后三个阶段做了充足的准备预案。两会期间全国用户访问体验优秀、0次事故、流量突发时服务平稳。
相关产品：WAF、DDoS防护、全站加速、智能路由、DNS防护、智能备源、7\*24小时专家服务、运营可视化
关键实施成果
安全事故
0次
相比未加速性能提升
200%
源站减压
87%
持续在线的高可用服务
99.9%
中华人民共和国中央人民政府www.gov.cn
简繁EN注册登录
国务院
总理
新闻
政策
互动
服务
数据
国情
国家政务服务平台
习近平将出席二十国集团领导人第十六次峰会
国家主席习近平将在北京以视频方式出席10月30日至31日举行的二十国集团领导人第十六次峰会并发表重要讲话
第16届东亚峰会16th East Asia Summit
银联商务是国内领先的支付机构，累计服务包括大中型、知名企业在内的各类商户数量超过1,800万家，累计铺设终端超过2,900万台，实体服务网络覆盖中国大陆所有地级以上城市及港澳地区，并拓展至96%的县域，横跨零售批发、生活服务、金融地产、文旅教育、交通出行、医疗健康、政务公缴等多个行业。
2021年4月，白山基于自身充足的高防资源储备、优秀的调度算法、高效的回源优化以及定制平台级异构方案连续第四年中标了银联商务总公司互联网DDOS云防护综合接入服务采购项目。
相关产品：WAF、DDoS防护、全站加速、回源优化、定制化监控系统、平台级异构方案
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.