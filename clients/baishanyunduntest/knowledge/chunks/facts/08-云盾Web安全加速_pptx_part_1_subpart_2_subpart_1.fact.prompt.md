You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 08-云盾Web安全加速.pptx [part 1] [subpart 2] [subpart 1]

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 上海云盾信息技术有限公司推出的云安全服务平台，提供Web安全加速、DDoS防护、Bot管理等功能。
  - 纵深安全加速 — [concept] 云盾提出的安全理念，融合纵深防御与CDN加速，在多个层面部署防护措施并优化访问体验。
  - DDoS — [acronym] 分布式拒绝服务攻击，攻击者控制大量机器向目标发送请求，使其资源耗尽而无法提供正常服务。
  - 抗DDoS — [concept] 用于抵御DDoS攻击的防护能力，通常通过流量检测和清洗实现。
  - 安全加速 — [concept] 将安全防护能力（如WAF、DDoS清洗）与CDN加速服务结合，在加速的同时保障安全。
  - 云盾 — [product] 阿里云推出的云安全产品系列，涵盖DDoS防护、Web应用防火墙等多种安全能力，品牌名常直接用于指代其Web安全加速服务。

---BEGIN DOCUMENT---
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务

### **2010至2019**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.