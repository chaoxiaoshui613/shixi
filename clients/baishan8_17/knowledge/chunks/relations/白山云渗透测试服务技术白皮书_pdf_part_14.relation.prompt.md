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

Document: 白山云渗透测试服务技术白皮书.pdf [part 14]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 渗透测试模型 — [concept] 描述渗透测试从五个方面进行测试的框架
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 目标对象的选择 — [concept] 选择测试目标对象的过程
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - 主机安全检测 — [concept] 对主机设备进行安全漏洞检测的过程
  - 主机漏洞扫描 — [concept] 扫描主机设备以发现安全漏洞的技术
  - 远程缓冲区溢出 — [concept] 远程利用缓冲区溢出漏洞的攻击类型
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 网络安全检测 — [concept] 对网络设备进行安全漏洞检测的过程
  - 网络设备漏洞扫描 — [concept] 扫描网络设备以发现安全漏洞的技术
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 文档 — [concept] 文档文件，作为暴露面检测对象

---BEGIN DOCUMENT---
## 3.6.5 监控措施
针对每一系统进行测试前，测试人员都会告知被测试系统管理员，并且在测试过程中会随时关注目标系统的负荷等信息，在渗透测试过程中如果出现被测试系统未响应的情况或其它异常，会立即停止测试工作并联系客户相关人员，在确定原因后并等待正常回复系统，采取必要的预防措施（如调整测试策略等），才可以继续进行。
## 3.6.6 目标对象的选择
为更大程度的避免风险的产生，渗透测试还经常选择对备份系统进行测试。因为备份系统与在线系统所安装的应用和承载的数据差异较小，而其稳定性要求又比在线系统低，因此， 选择对备份系统进行测试也是规避风险的一种常见方式。
## 3.6.7 操作记录
测试人员会在测试过程中形成操作记录文档，以便出现意外后进行追溯。
## 3.6.8 沟通
测试过程中，确定测试人员和客户方配合人员的联系方式，便于及时沟通并解决工程中的难点。
## 4.1 渗透测试模型
渗透测试从应用安全、主机安全、网络安全、 数据安全和安全意识五个方面对信息系统进行测试。 通过模拟黑客攻击，绕过现有的安全防护措施，利用发现的安全漏洞，渗透至信息系统中。下面从这五个方面来阐述渗透测试的过程中的测试内容。
##  应用安全检测
应用安全检测主要采用 Web 扫描等方式对信息系统的应用程序进行探测，发现 SQL 注入、跨站脚本等应用安全漏洞。通过利用这些漏洞，获取应用系统的普通用户、管理员账号口令等敏感信息。在获取一定权限之后，可以对信息系统造成一定的威胁，例如网页篡改、钓鱼、挂马等。
##  主机安全检测
主机安全检测主要采用主机漏洞扫描方式对信息系统的主机设备进行探测，发现远程缓冲区溢出、弱口令等漏洞。通过利用这些漏洞，获取主机的系统控制权限。在获取主机控制权限后，可能对信息系统造成极大威胁，甚至进一步影响到整个内部网络系统中的其他信息系统。
##  网络安全检测
网络安全检测主要采用网络设备漏洞扫描方式对信息系统的网络设备进行探测，发现拒绝服务、弱口令等漏洞。通过利用这些漏洞，可能造成网络拥塞并获取网络设备的控制权限， 甚至对信息系统所在的整个网络造成威胁，造成严重的影响。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.