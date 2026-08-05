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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 2] [subpart 1]

Known glossary terms (reference these as subjects):
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母码，用于验证用户身份或手机号归属，常见于注册、登录、交易确认等场景。
  - 营销短信 — [concept] 企业向用户批量发送的推广类短信，用于新品宣传、促销活动等，是短信服务中的一种业务类型。
  - ERP — [acronym] 企业资源计划系统，将订单、库存、财务、进销存等业务流程统一管理，跨境电商常使用ERP管理多平台业务。
  - 回填率 — [concept] 用户收到验证码后实际填写并提交的比例，回填率越高说明验证环节的用户体验越好、通道触达越可信。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。

---BEGIN DOCUMENT---
• - 应用颂量营销短信进行新品推广，**新品触达范围更广**；
• - 使用颂量短信验证码，**东南亚各国回填率提升至80%以上**。 10

## **3.1 行业案例-BigSeller**
**客户**：**BigSeller** **行业**：跨境电商 **概况**：店小秘旗下**专为东南亚卖家打造的本土电商ERP**，主要为卖家提供采集搬家、产品刊登、订单处理、进销存管理等多服务，目前**年处理订单量超15亿**，年处理订单交易额超过**134亿美金**。 方案应用 **应用区域：东南亚地区** 短信验证码 **颂量方案**： 达成效果 • - 颂量短信验证码，留存更多真实用户数据和信息，用户**数据真实性提高60%**；
• - 通过电话与用户沟通，**二次沟通的成功率提高至80%**。 11

## **3.1 行业案例-澎贝数科PalmPay**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.