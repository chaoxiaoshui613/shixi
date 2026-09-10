You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 一种感应式宠物饮水机.pdf

Known glossary terms (reference these as subjects):
  - L — [concept] 火线
  - N — [concept] 零线
  - 实用新型专利证书 — [concept] 国家知识产权局颁发的证明实用新型专利权授予的证书。
  - 实用新型专利 — [concept] 中国专利法下的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 专利号 — [concept] 专利的唯一标识编号，本专利的专利号为ZL2020 30740587.6。
  - 专利申请日 — [concept] 提交专利申请的日期，本专利为2020年12月03日。
  - 专利权人 — [concept] 享有专利权的主体，通常是专利的持有者。
  - 东莞市优普宠爱电子科技有限公司 — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 授权公告日 — [concept] 专利授权并公告的日期，本专利为2021年04月23日。
  - 授权公告号 — [concept] 专利授权公告的编号，本专利为CN 306489392 S。
  - 国家知识产权局 — [product] 中国负责专利等知识产权事务的政府机构
  - 专利登记簿 — [concept] 记录专利权法律状态（如转移、质押、无效等）的官方登记簿
  - 申请人 — [concept] 提交专利申请的个人或单位。
  - 发明人 — [concept] 对发明创造作出实质性贡献的人
  - 印花税 — [concept] 对经济活动和经济交往中书立、领受具有法律效力的凭证的行为所征收的一种税
  - 代扣专用章 — [concept] 用于代扣税款时加盖的专用印章。
  - 专利证书记载专利权登记时的法律状况 — [concept] 专利证书的法律状况说明
  - 专利权的转移 — [concept] 专利权从一方转移给另一方的法律行为。
  - 质押 — [concept] 将专利权作为担保物进行质押的行为。
  - 无效 — [concept] 专利权被宣告无效的法律状态。
  - 终止 — [concept] 专利权因法定原因而终止。
  - 恢复 — [concept] 专利权因特定原因被恢复。
  - 专利权人的姓名或名称 — [concept] 专利权人信息变更的法律概念
  - 国籍 — [concept] 专利权人国籍变更的法律概念
  - 地址变更 — [concept] 专利权人地址变更的法律概念
  - 证书号 — [concept] 专利证书的编号标识。
  - 专利年费 — [concept] aliases=年费 专利权人为维持专利权有效而需定期缴纳的费用。
  - 专利法 — [concept] 中国规范专利权的法律，此处指《中华人民共和国专利法》
  - 实用新型 — [concept] 中国专利法中的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 专利权 — [concept] 专利权人对其发明创造享有的专有权利。
  - 专利权期限 — [concept] 专利权的有效期限
  - 杨友明 — [product] aliases=YoumiYang,杨友明先生 公司创始人，技术型连续创业者
  - 感应式宠物饮水机 — [product] 一种通过感应方式为宠物提供饮水的设备
  - 初步审查 — [concept] 专利审查程序中的初步审查阶段
  - 实施细则 — [concept] aliases=实施细 为实施专利法而制定的具体规定。
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物饮水机 — [product] 一种用于宠物饮水的装置，本专利的实用新型名称。
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 专利证书 — [concept] 证明专利权授予的官方文件。
  - 专利登记 — [concept] 在专利登记簿上记录专利相关事项的行为。
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 地址:523000 — [contact] aliases=地址 公开联系方式：地 址=523000

---BEGIN DOCUMENT---
# 实用新型专利证书
实用新型名称：一种感应式宠物饮水机
发明人：杨友明
专利号：ZL 2020 2 2609197.2
专利申请日：2020年11月12日
专利权人：东莞市优普宠爱电子科技有限公司
地 址：523000广东省东莞市万江街道清水凹路2号3栋301室
授权公告日：2021年08月03日
授权公告号：CN213848191 U
国家知识产权局依照中华人民共和国专利法经过初步审查，决定授予专利权，颁发实用新型专利证书并在专利登记簿上予以登记。专利权自授权公告之日起生效。专利权期限为十年，自申请日起算。
专利证书记载专利权登记时的法律状况。专利权的转移、质押、无效、终止、恢复和专利权人的姓名或名称、国籍、地址变更等事项记载在专利登记簿上。
国家知识产权局
证书号第13858138号
国国家税务总局北京市海淀区税务局
印花税
权局
代扣专用章
家
知
专利权人应当依照专利法及其实施细则规定缴纳年费。本专利的年费应当在每年11月12日前缴纳。未按照规定缴纳年费的，专利权自应当缴纳年费期满之日起终止。
申请日时本专利记载的申请人、发明人信息如下：
申请人：
东莞市优普宠爱电子科技有限公司
## 发明人：
杨友明
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.