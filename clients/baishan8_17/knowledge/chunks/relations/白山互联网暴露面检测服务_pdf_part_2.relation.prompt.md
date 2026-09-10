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

Document: 白山互联网暴露面检测服务.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 整改加固 — [concept] 对安全问题整改和加固的过程
  - 白山YUNDUN安全服务 — [product] aliases=白山YUNDUN安全服务体系 白山云科技提供的安全服务整体体系
  - 漏洞扫描服务 — [product] 基于漏洞库对主机、数据库、应用系统进行漏洞扫描的服务
  - 反钓鱼监测和关停服务 — [product] 发现和关停反钓鱼网站及仿冒APP的安全服务
  - 安全巡检与加固服务 — [product] 对客户业务进行安全检查并帮助加固的服务
  - 基线检查 — [concept] 检查主机、中间件、数据库、网络设备配置基线的安全检测方法
  - 日志审计 — [concept] 对日志进行审计以识别安全事件和潜在威胁
  - 暴露面梳理 — [concept] 梳理系统暴露面以识别安全风险
  - 漏洞发现 — [concept] 发现系统漏洞的过程
  - HVV — [acronym] 重要时期（如护网行动）的缩写
  - 反钓鱼网站 — [concept] 仿冒合法网站的钓鱼网站
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全巡检 — [concept] 对业务服务进行安全检查的过程
  - 安全防御 — [concept] 防御网络攻击的能力
  - 应急响应能力 — [concept] 应对安全事件的能力
  - 勒索病毒 — [concept] 一种恶意软件，感染后勒索用户
  - 网站篡改 — [concept] 对网站内容进行恶意修改的行为
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 反网络钓鱼安全服务 — [product] 包含反钓鱼网站和仿冒APP发现与关停的一站式服务
  - 应急预案 — [concept] 针对潜在安全事件制定的应对方案
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - IT资产 — [concept] 企业暴露在互联网上的信息技术资产
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 平台代码 — [concept] 平台源代码，作为暴露面检测对象
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 云盘 — [concept] 云存储服务，作为暴露面检测对象
  - 社区 — [concept] 网络社区，作为暴露面检测对象
  - 漏洞库 — [concept] 存储已知漏洞信息的数据库
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 等保咨询 — [contact] 提供等级保护相关的咨询服务

---BEGIN DOCUMENT---
## 01 白山YUNDUN安全服务体系
上文：非法攻击，抑制事件的影响扩散。 HAN 培训类 安全意识培训 种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。
表格1：
列包括：服务分类、安全服务、服务介绍。
服务分类为咨询规划类；安全服务为等保一体化服务；服务介绍为帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。。
服务分类为白山云科技安全评估类CLOU；安全服务为互联网暴露面检测服务；服务介绍为对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。。
服务分类为漏洞扫描服务；安全服务为基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。。
服务分类为渗透测试服务；安全服务为渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B。
服务分类为反钓鱼监测和关停服务；安全服务为站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。。
服务分类为安全巡检与加固服务；安全服务为针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。。
服务分类为攻防演练服务D；安全服务为模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。。
服务分类为重保应急类；安全服务为重保服务；服务介绍为重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。。
服务分类为应急响应服务；安全服务为事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN。
服务分类为培训类；安全服务为安全意识培训；服务介绍为种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.