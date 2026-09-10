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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 8]

Known glossary terms (extract relations ONLY between these):
  - 三级 — [concept] 该资质认证的等级，表示三级
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 安全事件管理 — [concept] 对安全事件进行监控、响应和处理的管理过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 暴露面梳理 — [concept] 梳理系统暴露面以识别安全风险
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全巡检 — [concept] 对业务服务进行安全检查的过程
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 安全事件应急处置流程 — [concept] 处理安全事件的应急流程
  - 假冒钓鱼网站侦测 — [concept] 对假冒钓鱼网站进行主动侦测
  - 钓鱼网站监测 — [product] 监测钓鱼网站的服务
  - 钓鱼关停 — [product] 关停钓鱼网站或仿冒账号的服务
  - 安全事件评估 — [concept] 对安全事件进行评估的环节
  - 安全事件分析 — [concept] 对安全事件进行分析的环节
  - 安全事件处理 — [concept] 对安全事件进行处理的环节
  - 应急服务总结汇报 — [concept] 对应急服务进行总结汇报的环节
  - 脆弱性挖掘 — [concept] 挖掘系统脆弱性的服务环节
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 战后总结 — [concept] 安全服务中的战后总结环节
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 客户挑战
• 客户为集团企业，有较多二三级子公司，安全事件管理不统一，存在安全事件定义不标准、上报不及时、处理不快速、分析不到位、总结不彻底等问题。客户收益
• 沉淀了一套可行性强的安全事件应急处置流程，对各类攻击类型的事件应急方法进行了梳理和实操演练，提升了集团安全意识及安全规范。
## 客户背景
• 面对日益增加的假冒欺诈威胁，有必要建立主动反网络钓鱼的机制，为及时发现和停止各类恶意的线上渠道假冒欺诈行为，保证服务客户的用户信息和资金安全，避免因假冒欺诈事件导致服务客户信用声誉受损，由事后被动处置向事前和事中主动控制转变，同时满足行业监管部门的相关规范文件要求。
## 客户需求
监测需求
• 对互联网网站实施主动的假冒钓鱼网站侦测；对公开渠道的应用商店、下载站、分发平台等实施监测，并覆盖国内外的主要APP；商店市场、对微信公众号、支付宝生活号、微博博客账号、抖音快手账号等互联网信息发布和服务平台进行监测。
关停需求
• 境内假冒网站平均1天内关停，境外假冒网站平均2天内关停，仿冒App平均2天内关停，钓鱼公众号平均3天内冻结。
相关产品：钓鱼网站监测、仿冒App及公众号监测、钓鱼关停、7\*24小时专家服务… …
## 关键实施成果
安全事故
0次
钓鱼网站处置
取证封停
事件通知
1小时内
安全服务
7\*24小时不间断
## 安全事件评估
•授权委托
•5分钟响应
•评估影响
•恢复目标
## 安全事件分析
•分析原因
•还原攻击路径
## 安全事件处理
•恢复系统
•消除威胁
## 应急服务总结汇报
•总结结果
•安全加固
## 安全事件
• 内部服务器中挖矿病毒，找不到攻击路径，存在横向蔓延可能，甚至危害整个内网
## 应急响应服务收益
• 半天内确认攻击路径，明确病毒类型和影响面
• 一天内进行威胁消除
• 事后通过脆弱性检查，发现高中危漏洞\*13个，完成辅导加固
## 安全事件
• 学员信息泄露，大量学员遭受恶意诈骗，影响品牌口碑
## 应急响应服务收益
• 在几十个系统中，2小时定位到可疑泄露点，半天内进行有效封堵
• 1天内完成复杂系统架构梳理和攻击面盘点，辅导客户持续安全加固
## 01.脆弱性挖掘
• 暴露面梳理
• 漏洞挖掘
• 渗透测试
• 安全巡检
## 04.战后总结
• 总结报告
• 安全加固
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.