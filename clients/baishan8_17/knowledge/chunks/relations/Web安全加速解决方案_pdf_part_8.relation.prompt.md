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

Document: Web安全加速解决方案.pdf [part 8]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - 上海久事公共交通集团有限公司 — [concept] aliases=原巴士公交集团 一家国有独资专业从事城市公交客运的大型骨干企业，下辖5家区域性公交营运企业。
  - 统一边缘云安全平台 — [product] 白山提供的统一边缘云安全平台，用于提供云防和态势感知等安全防护。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 重保驻场 — [product] 重大活动期间提供原厂驻场的安全保障服务。
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - 运营可视化 — [product] 将运营状态可视化展示的服务或功能。
  - 在线高可用 — [concept] 系统在线运行的高可用性指标。
  - 年度攻防演练 — [concept] 每年进行的网络安全攻防演练活动。
  - Allinone产品设计理念 — [concept] 一种产品设计理念，强调一体化集成。
  - 多租户 — [concept] 支持多个租户共享同一系统资源的架构特性。
  - 云原生 — [concept] 一种基于云计算架构的应用开发和部署理念。
  - 虚拟化 — [concept] 将物理资源抽象为虚拟资源的技术。
  - 重保 — [concept] 重大活动安全保障服务
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 驻场服务 — [product] 派驻人员现场提供安全服务
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 关键实施成果
独享资源套餐
12组
涉及域名
500+
非标端口转发
450+
日均处理请求
1.3亿次
首页
新闻
产品
解决方案
关于我们
000 
01010
数据安全管理给敏感数据多上一把锁，对信息安全多上一份心
上海久事公共交通集团有限公司(原巴士公交集团)是一家国有独资专业从事城市公交客运的大型骨干企业，公司下辖5家区域性公交营运企业。一直以来，公交都在全面加强网站安全保护⼯作，加强网站安全监测、测评和检查，查找网站安全风险和技术隐患并及时整改，提高网站抵御攻击破坏的能力。
2022年10月，白山基于统一边缘云安全平台中标久事公交信息系统网络安全服务采购项目，在隐藏久事公交源站的同时，为HTTP、HTTPS、TCP等业务系统提供云防和态势感知安全防护，显著提高久事公交各业务系统的整体安全建设水平。
相关产品： WAF、DDoS防护、态势感知、重保驻场、应急演练、7\*24小时专家服务、运营可视化
关键实施成果
业务系统接入
50+
Ipv6规模化部署
0改造
在线高可用
99.9%
年度攻防演练
2次
上海久事公共交通集团有限公司SHANGHAI JIUSHI PUBLIC TRANSPORTATION GROUP CO.,LTD
新闻中心
乘客服务
乘客呼声
公交文化
招聘信息
安全为起点，服务无终点
All in one产品设计理念，丰富产品矩阵，简单易用且支持多租户下高性能、高可用、高扩展性
汇聚应用、网络、端点、大数据、AI、云原生、虚拟化等全栈人才，并形成统一管理矩阵
基础资源
专家服务
行业经验
核心产品
组织人才
1700+边缘节点，提供全球访问一致性的用户体验
提供7\*24小时专家运营服务，重大活动原厂驻场服务，以及深度定制开发能力
超1000+客户成功服务经验，聚焦三大领域，覆盖全行业
## 打造更高速、更安全、更经济的数字体验
A 白山云科技BAISHANCLOUD
白山云科技有限公司
Copyright © 2015-2024 Baishan. All rights reserved.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.