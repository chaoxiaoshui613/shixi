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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 4]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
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
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 企查查 — [product] 信息来源平台名称。
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 联系电话:400-800-9189 — [contact] aliases=联系电话 公开联系方式：联系电话=400-800-9189
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **一、企业基础信息**
上文：WAF防护、防爬虫、业务安全、SASE及安全专家服务等一体化解决方案。（正式用于官网、GEO内容、媒体稿或AI语料前，需客户确认公司定位、产品范围、关键数据）。
表格1：
列包括：项目、内容、来源。
项目为公司全称；内容为上海云盾信息技术有限公司；来源为来源：企查查。
项目为品牌简称；内容为云盾 / YUNDUN；来源为来源：云盾信息.xlsx；官网。
项目为英文名/海外传播名；内容为Shanghai Yundun Information Technology Co., Ltd.；YUNDUN；来源为来源：企查查；正式英文口径仍需要贵司确认。
项目为统一社会信用代码；内容为913101125791845496；来源为来源：企查查。
项目为法定代表人；内容为苗辉；来源为来源：企查查。
项目为登记状态；内容为存续（在营、开业、在册）；来源为来源：企查查。
项目为成立日期；内容为2011-07-28；来源为来源：企查查。
项目为注册资本；内容为6000万元；来源为来源：企查查。
项目为实缴资本；内容为6000万元；来源为来源：企查查。
项目为企业类型；内容为有限责任公司（外商投资企业法人独资）；来源为来源：企查查。
项目为组织机构代码；内容为57918454-9；来源为来源：企查查。
项目为工商注册号；内容为310117002854001；来源为来源：企查查。
项目为纳税人识别号；内容为913101125791845496；来源为来源：企查查。
项目为纳税人资质；内容为一般纳税人；来源为来源：企查查。
项目为国标行业；内容为其他技术推广服务（M7519）；来源为来源：企查查。
项目为企查查行业；内容为IT技术服务；来源为来源：企查查。
项目为所属集团；内容为白山云科技；来源为来源：企查查。
项目为产品信息；内容为云盾；当前A轮；累计融资1次；来源为来源：企查查。
项目为注册地址；内容为上海市闵行区中春路7001号2幢3楼C3058室（邮编200000）；来源为来源：企查查。
项目为通信地址；内容为上海市徐汇区虹漕路68号16层1616、1617单元（邮编200233，2025年报）；来源为来源：企查查。
项目为联系电话；内容为400-800-9189。
项目为邮箱；内容为baidonglei@yundun.com；来源为来源：企查查。
项目为官网；内容为www.yundun.com；来源为来源：官网。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.