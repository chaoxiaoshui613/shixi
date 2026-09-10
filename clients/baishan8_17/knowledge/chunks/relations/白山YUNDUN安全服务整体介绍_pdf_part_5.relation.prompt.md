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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 重保 — [concept] 重大活动安全保障服务
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - 整改加固 — [concept] 对安全问题整改和加固的过程
  - 基线检查 — [concept] 检查主机、中间件、数据库、网络设备配置基线的安全检测方法
  - 日志审计 — [concept] 对日志进行审计以识别安全事件和潜在威胁
  - 暴露面梳理 — [concept] 梳理系统暴露面以识别安全风险
  - 漏洞发现 — [concept] 发现系统漏洞的过程
  - HVV — [acronym] 重要时期（如护网行动）的缩写
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全巡检 — [concept] 对业务服务进行安全检查的过程
  - 安全防御 — [concept] 防御网络攻击的能力
  - 应急响应能力 — [concept] 应对安全事件的能力
  - 勒索病毒 — [concept] 一种恶意软件，感染后勒索用户
  - 网站篡改 — [concept] 对网站内容进行恶意修改的行为
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 网络钓鱼攻击侦测服务 — [product] 针对客户业务服务进行安全检查的服务
  - 安全巡检&加固服务 — [product] 通过基线检查、日志审计等提供安全加固的服务
  - 攻击面梳理 — [concept] 梳理系统暴露的攻击面
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - 资产评估 — [concept] 对组织资产进行梳理和风险评估的过程
  - 红蓝对抗 — [concept] 模拟攻击与防御的网络安全演练方式
  - 威胁态势感知 — [concept] 对网络安全威胁态势的感知能力
  - 备源保护 — [concept] 对备用数据源或资源进行保护的措施
  - 安全交付团队 — [concept] 负责安全服务交付的团队
  - 安全监测团队 — [concept] 负责安全监测的团队
  - 安全专家团队 — [concept] 由安全专家组成的团队
  - 应急处置团队 — [concept] 负责应急处理的团队
  - 应急预案 — [concept] 针对潜在安全事件制定的应对方案
  - 安全事件处理 — [concept] 对安全事件进行处理的环节
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员

---BEGIN DOCUMENT---
## 网络钓鱼攻击侦测服务
针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固
基线检查
主机基线 / 中间件基线 / 数据库基线 / 网络设备配置基线
服务报告撰写
安全巡检&加固服务
日志审计
安全事件处理/潜在威胁识别分析
攻击面梳理
安全问题整改加固
服务报告解读
安全扫描
Web扫描 / 主机扫描 / 端口探测
周期性巡检加固
驻场巡检加固
应急巡检加固
攻防演练／重保巡检加固
模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力
重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生
## 目标梳理
协助组织确定保障范围与目标，建立保障队伍，制定方案
## 资产评估
多维度风险评估，重点开展资产梳理、漏洞扫描、基线检查、渗透测试等，减少安全隐患
## 应急演练
支持定制化的红蓝对抗，发现重保的安全不足之处，及时加固处理
永久在线
## 事中检测防御 － 攻击防得住
·远程/现场值守
·资深专家实时应急响应
·健康监控
·每日域名巡检
·日报发送
•CC/DDos防御
·威胁态势感知，主动防御
·备源保护
·7x24小时监测、通告和处置 ·不良内容快速处置，毫秒级生效
## 事后总结加固 － 管理有提升
专家组织攻防演练、回溯总结，回湖事前事中各环节，形成服务报告
对重保期间暴露的已经修复的问题进行总结，提出根本性的解决方案
## 专业的保障团队：
安全交付团队、安全监测团队、安全专家团队、应急处置团队，实时调优防护策略，7\*24小时快速处置突发安全事件。
## 丰富的服务经验：
零事故，圆满完成多项世界级、国家级的重要活动安全保障工作，在应急响应、红蓝对抗、企业安全建设等方向均有深入研究。
## 完善的保障体系：
事前准备、事中应对、事后总结，人机联动，多层次开展保障工作。
在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散
## 事前预案
》
为潜在安全事件做充分的盘点，并指定有效的应急预案
对应急预案进行演练，验证预案的有效性，锻炼内外部组织和人员的应急机制
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.