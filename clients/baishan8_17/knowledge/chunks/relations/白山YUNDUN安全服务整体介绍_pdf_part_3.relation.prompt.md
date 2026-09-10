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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 整改加固 — [concept] 对安全问题整改和加固的过程
  - 反钓鱼网站 — [concept] 仿冒合法网站的钓鱼网站
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 反网络钓鱼安全服务 — [product] 包含反钓鱼网站和仿冒APP发现与关停的一站式服务
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IT资产 — [concept] 企业暴露在互联网上的信息技术资产
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 平台代码 — [concept] 平台源代码，作为暴露面检测对象
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 云盘 — [concept] 云存储服务，作为暴露面检测对象
  - 社区 — [concept] 网络社区，作为暴露面检测对象
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 疑似泄露代码校验 — [concept] 对疑似泄露的代码进行验证
  - 疑似文档校验 — [concept] 对疑似泄露的文档进行验证
  - 疑似信息系统校验 — [concept] 对疑似暴露的信息系统进行验证
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 等保咨询 — [contact] 提供等级保护相关的咨询服务

---BEGIN DOCUMENT---
## 02安全服务介绍
帮助企业客户通过国家等级保护测评 ，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固
表格：等级 分级定义 适用系统 白云科技BAISAANC 信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益 OUD不重要系统 第二级 信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全 一般重要系统 第三级 信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害 比较重要系统 斗技BAISH第四级HAN OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害 非常重要系统 第五级 信息系统受到破坏后，会对国家安全造成特别严重损害 极度重要系统
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议
监测采集
组织检测
暴露风险检测
报告和辅导
检测逻辑和流程
本组织
系统／应用
域名
公开网络
二级组织
IP
人员信息
服务报告
隐匿网络
疑似泄露代码校验
代码平台
三级组织
端口
安全建议
疑似文档校验
疑似信息系统校验
社区
云盘
定期进行互联网暴露面检测服务，根据建议进行暴露面收敛，可有效提升黑客攻击成本
系基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性
以企业IT资产为核心，提供全面、快速、精准的漏洞扫描及风险监测服务，帮助企业持续地发现暴露在互联网边界上的常见安全风险。
渗透测试服务：通过模拟黑客入侵方式，以人工测试为主，以工具为辅，在保证整个渗透测试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提升服务安全能力
一站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.