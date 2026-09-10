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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 18]

Known glossary terms (extract relations ONLY between these):
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - 可信云企业级SaaS认证 — [jargon] 针对企业级SaaS服务的可信云认证
  - 公安部销售许可证 — [jargon] 公安部颁发的销售许可证
  - CSASTAR认证 — [concept] 云安全联盟推出的云安全评估认证
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 专精特新中小企业 — [concept] 具有专业化、精细化、特色化、新颖化特征的中小企业资质
  - ICP备案 — [concept] 互联网信息服务备案
  - 公安备案 — [concept] 公安机关要求的网站备案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - ISO — [acronym] 国际标准化组织认证
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全防护系统 — [contact] Web安全防护系统产品
  - Web安全防护系统公安部销售许可证 — [contact] 公安部颁发的Web安全防护系统销售许可证明

---BEGIN DOCUMENT---
## **七、知识产权与资质荣誉**
表格：类型 名称/事实 待填写项 资质/认证 可信云企业级SaaS认证 证书编号、认证机构、有效期待填写 资质/认证 CSA STAR认证 证书编号、认证范围、有效期待填写 体系认证 ISO20000、ISO27001、ISO9001、ISO22301 证书编号、认证机构、有效期待填写 企业资质 高新技术企业 证书编号、有效期、主体名称待填写 企业资质 专精特新中小企业 认定部门、批次、证明文件待填写 产品许可 Web安全防护系统公安部销售许可证 许可证编号、产品全称、有效期待填写 备案/许可 ICP备案、增值电信业务经营许可证、公安备案 核准当前官网页脚与证照编号待填写 知识产权 专利、软著、商标、标准、检测报告 名称、编号、权利人、状态、查询链接待填写 行业协会/标准 企业标准/行业标准/协会会员 标准号、参与身份、协会名称待填写
表格1：
列包括：类型、名称/事实、待填写项。
类型为资质/认证；名称/事实为可信云企业级SaaS认证；待填写项为证书编号、认证机构、有效期待填写。
类型为资质/认证；名称/事实为CSA STAR认证；待填写项为证书编号、认证范围、有效期待填写。
类型为体系认证；名称/事实为ISO20000、ISO27001、ISO9001、ISO22301；待填写项为证书编号、认证机构、有效期待填写。
类型为企业资质；名称/事实为高新技术企业；待填写项为证书编号、有效期、主体名称待填写。
类型为企业资质；名称/事实为专精特新中小企业；待填写项为认定部门、批次、证明文件待填写。
类型为产品许可；名称/事实为Web安全防护系统公安部销售许可证；待填写项为许可证编号、产品全称、有效期待填写。
类型为备案/许可；名称/事实为ICP备案、增值电信业务经营许可证、公安备案；待填写项为核准当前官网页脚与证照编号待填写。
类型为知识产权；名称/事实为专利、软著、商标、标准、检测报告；待填写项为名称、编号、权利人、状态、查询链接待填写。
类型为行业协会/标准；名称/事实为企业标准/行业标准/协会会员；待填写项为标准号、参与身份、协会名称待填写。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.