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

Document: Web安全加速解决方案.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 漏洞入侵防护 — [concept] 检测和处置针对Web系统脆弱性入侵行为的功能。
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - DDoS攻击防护 — [concept] 基于自研ADS系统清洗DDoS攻击的功能。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - SD-WAN方案 — [product] 软件定义广域网解决方案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - Shell — [concept] 操作系统的命令行解释器
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - 德勤 — [product] 全球知名的专业服务机构
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - WebShell检测 — [contact] 基于双向流量检测引擎识别WebShell的功能。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 屡获权威认证
• 2024年，再度上榜 “中国互联网综合实力前百家企业”
• 入选 Gartner 《2024边缘分发平台市场指南》
• IDC 《中国边缘云市场跟踪研究，2023H2》显示，白山云市场占有率位居中国边缘公有云市场独立边缘云服务商第2
• IDC 《中国安全访问服务边缘（SASE）技术评估，2024》显示，白山云SASE在所有维度均超行业平均水平，其中网络、场景化、服务支撑能力获满分
• 2023，第四届 贵州省省长质量奖 提名奖
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
• 2021年，荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 2019年起，连续6年获得工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续4年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
Web安全加速产品篇
## Web安全加速整体介绍
产品介绍：专注保护网站/APP/API等Web业务免遭Web攻击、漏洞利用、系统入侵、篡改、后门和DDoS攻击等威胁的安全防护产品。通过将流量引至边缘节点进行威胁检测和处置以保障源站的安全性和可用性。
计费关键指标：域名数量、边缘节点带宽、非标需求
## 功能：
u 漏洞入侵防护：基于语义分析、规则和机器学习三大引擎，检测和处置针对Web系统脆弱性的入侵行为
Web蜜网：作为一种欺骗防御技术，诱捕攻击者攻击手段和新型攻击手法，获取入侵蜜网的攻击者的威胁特征，助力精准溯源及优化防御规则
u WebShell检测：基于双向流量检测引擎，精确识别WebShell
u CC攻击防护：基于CC智能引擎，配合基线学习和访客鉴权，提供灵活可配置的精准访问控制策略，有效缓解CC攻击；支持安全专家协作
u DDoS攻击防护：基于自研ADS系统，全力清洗DDoS攻击
u 内容安全：过滤和替换应用系统中的敏感信息，支持定制专属敏感词库，避免因敏感信息导致业务系统被关停的风险
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.