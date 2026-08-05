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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 1] [subpart 1] [subpart 1]

Known glossary terms (reference these as subjects):
  - 国际短信 — [concept] 面向海外国家和地区发送的短信服务，需与各国运营商对接，常用于验证码、通知和营销场景。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 出海企业 — [jargon] 指将产品或服务拓展到海外市场的中国企业，需要解决跨境通信、用户验证等合规与触达问题。
  - 金融科技 — [concept] 用技术手段改造金融服务的行业，涉及移动支付、数字银行、风控等业务。
  - 国际语音 — [concept] 面向海外用户的语音通话服务，如验证码播报和客服沟通。
  - DID — [acronym] 直拨入网号码，作为全球虚拟号码用于外呼显号与接听。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
## **颂量ITNIO TECH**
**深圳市颂量科技有限公司** **www.itniotech.cn** 01 公司介绍 03 行业案例 02 产品服务 04 我们的优势

## **一、 公司介绍**
**颂量ITNIO TECH**拥有一支深耕行业近20年的核心团队，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人，专注于为全球出海企业提供一站式多渠道**智能验证、营销及通知解决方案**。我们融合了**国际短信、国际语音、DID全球虚拟号码、云呼叫中心**等多个主流通讯渠道，助力出海企业轻松连接全球。 目前，颂量已为跨境电商、金融科技、社交娱乐、国际物流等行业的5,000余家企业提供服务，与店小秘**BigSeller**、技威时代、澎贝数科PalmPay等行业知名企业都达成了合作。

### **20年**
**云通讯行业沉淀**

### **600+团队**
**产研占比达40%**

### **10+**
**全球分支机构**

### **7\*24\*365**
**专业客户服务**

### **5,000+**
**全球服务企业**

### **200+**
**服务国家和地区** 03

## **二、 产品服务**
ITNIO TECH产品和服务

### **语音产品**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.