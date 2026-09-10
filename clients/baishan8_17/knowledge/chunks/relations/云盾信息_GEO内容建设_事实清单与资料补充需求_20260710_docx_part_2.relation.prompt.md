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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 统一社会信用代码 — [concept] 企业注册标识
  - 法定代表人 — [concept] 企业法定代表人的职位名称
  - 登记状态 — [concept] 企业工商登记状态
  - 成立日期 — [concept] 企业成立日期
  - 注册资本 — [concept] 企业注册资本
  - 实缴资本 — [concept] 企业实缴资本
  - 企业类型 — [concept] 企业类型分类
  - 组织机构代码 — [concept] 企业组织机构代码
  - 工商注册号 — [concept] 企业工商注册号
  - 纳税人识别号 — [concept] 纳税人识别号
  - 纳税人资质 — [concept] 纳税人资质分类
  - 国标行业 — [concept] 国家标准行业分类
  - 企查查行业 — [concept] 企查查平台行业分类
  - 所属集团 — [concept] 所属集团名称
  - 产品信息 — [concept] 产品信息
  - 注册地址 — [concept] 企业注册地址
  - 通信地址 — [concept] 企业通信地址
  - 经营范围 — [concept] 企业经营范围
  - 品牌定位 — [concept] 品牌定位
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 企查查 — [product] 信息来源平台名称。
  - AI驱动的安全加速专家 — [concept] 品牌定位描述。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 联系电话:400-800-9189 — [contact] aliases=联系电话 公开联系方式：联系电话=400-800-9189
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网

---BEGIN DOCUMENT---
## **一、企业基础信息**
表格：项目 内容 来源 公司全称 上海云盾信息技术有限公司 来源：企查查 品牌简称 云盾 / YUNDUN 来源：云盾信息.
xlsx；
官网 英文名/海外传播名 Shanghai Yundun Information Technology Co.
, Ltd.
；
YUNDUN 来源：企查查；
正式英文口径仍需要贵司确认 统一社会信用代码 913101125791845496 来源：企查查 法定代表人 苗辉 来源：企查查 登记状态 存续（在营、开业、在册） 来源：企查查 成立日期 2011-07-28 来源：企查查 注册资本 6000万元 来源：企查查 实缴资本 6000万元 来源：企查查 企业类型 有限责任公司（外商投资企业法人独资） 来源：企查查 组织机构代码 57918454-9 来源：企查查 工商注册号 310117002854001 来源：企查查 纳税人识别号 913101125791845496 来源：企查查 纳税人资质 一般纳税人 来源：企查查 国标行业 其他技术推广服务（M7519） 来源：企查查 企查查行业 IT技术服务 来源：企查查 所属集团 白山云科技 来源：企查查 产品信息 云盾；
当前A轮；
累计融资1次 来源：企查查 注册地址 上海市闵行区中春路7001号2幢3楼C3058室（邮编200000） 来源：企查查 通信地址 上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报） 来源：企查查 联系电话 400-800-9189 邮箱 baidonglei@yundun.
com 来源：企查查 官网 www.
yundun.
com 来源：官网 经营范围 信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；
电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；
计算机软硬件、安防监控设备批发零售。
【依法须经批准的项目，经相关部门批准后方可开展经营活动】 来源：企查查 品牌定位 AI驱动的安全加速专家 来源：云盾信息关键词问题.
xlsx；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.