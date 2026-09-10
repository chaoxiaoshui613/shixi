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

Document: Web安全加速解决方案.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 白名单 — [concept] 允许访问的域名或地区列表
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - 网页基础防护 — [concept] 基于多引擎驱动的网页安全防护场景。
  - 流量攻击治理 — [concept] 为Web、APP等业务提供DDoS攻击治理和爬虫管理的场景。
  - 网页内容安全 — [concept] 防止网页内容被篡改和过滤敏感信息的场景。
  - CNVD — [acronym] 国家信息安全漏洞共享平台的缩写。
  - 内容防盗链 — [concept] 保护网站资源不被盗用的功能。
  - IP行为分析 — [concept] 基于大数据机器学习分析用户行为的功能。
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 隐藏源站 — [concept] 隐藏源站IP以增强安全性的技术
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 等保测评 — [concept] 等级保护测评的简称
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Shell — [concept] 操作系统的命令行解释器
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - WebShell检测 — [contact] 基于双向流量检测引擎识别WebShell的功能。

---BEGIN DOCUMENT---
## 场景：
u 网页基础防护：基于AI引擎+语义分析引擎+智能规则多引擎驱动，支持定向威胁诱捕，有效治理漏洞入侵、数据泄漏、CC攻击等安全风险（可结合CDN做安全加速）
u 流量攻击治理：为Web、APP等业务提供DDoS攻击等治理服务，爬虫流量管理，保障业务稳定可用（可结合态势感知做爬虫管理）
u 网页内容安全：避免重点时期因黑客入侵导致网页内容被恶意篡改的风险，过滤和替换网页敏感信息，全面提升内容安全性
## 价值：
u合规、一体化的安全建设：有效解决漏洞、攻击、泄漏等各类安全问题，满足等保测评等合规要求；
u全力防御，成本可控：DDoS攻击不计流量全力防护，成本可控；
及时、无感知漏洞响应：专业安全团队7\*24小时持续监测并响应，0day漏洞快速修复，用户无感知 白山云科技BAISHANCLOUD
漏洞攻击防护
Webshell
• 全面防护：SQL注入、XSS攻击、恶意扫描等各种攻击• 灵活处置：支持观察、拦截、封禁多种模式• 一键调整检测力度，应对不同业务场景• 涵盖CVE、OWASP、CNVD、0day等各种漏洞
• 智能算法模型• 私有Webshell特征库• 支持双向流量Webshell检测• 高风险攻击诱捕技术，防护未知威胁• 新型攻击分析和针对性防护• 多种部署模式支持
## 内容防盗链
• 保护网站资源不被盗用
• 支持IP、Referer、UA等多种黑白名单策略
## 区域屏蔽
• 根据特定业务需求，允许或禁止指定区域的用户访问
• 支持国家、国内各省市等维度
## 源站保护
• 限制回源请求数，降低源站压力
• 隐藏源站地址，防止绕过攻击
## CC防护
• 支持人机验证模式
• 支持不同防护力度级别，适配多种场景
## IP行为分析
• 大数据机器学习+千站千面
• 智能分析用户行为，针对性防护
## 访客鉴权
• 支持定制时间戳防盗链
• 支持域名路径维度的鉴权开关
## Bot行为管理
• 私有威胁情报库，区分正常Bot和恶意Bot流量
• 智能分析引擎，识别低频爬虫
## 网站快照
• 通过网站快照保障内容安全，实现内容防篡改和源站永久在线
• 支持分区域开启快照访问，区域细化到国家、省市粒度
• 支持分时间开启快照访问，适应不同时段实际需求
• 支持定时更新、全站5层内容抓取，保障快照可用性
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.