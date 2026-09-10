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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 10]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO27017 — [acronym] aliases=云服务信息安全控制实施指引 云服务信息安全控制实施指引国际标准。
  - ISO27701 — [acronym] aliases=隐私信息管理体系认证 隐私信息管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - ISO9001 — [concept] 质量管理体系国际标准
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 攻防实战演练 — [concept] 模拟真实攻防场景的实战演练活动
  - PCI-DSS — [acronym] aliases=支付卡行业数据安全标准 支付卡行业数据安全标准
  - ISO27018 — [concept] 个人可识别信息安全管理体系认证标准
  - ISO37301 — [concept] 合规管理体系认证标准
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - SD-WAN方案 — [product] 软件定义广域网解决方案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - 网络安全攻防实战演练 — [concept] 网络安全攻防实战演练活动
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - ISO — [acronym] 国际标准化组织认证
  - 德勤 — [product] 全球知名的专业服务机构
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 互联网百强 — [concept] 中国互联网企业百强评选
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## PCI-DSS(支付卡行业数据安全标准)认证
 ISO 27001 信息安全管理体系认证
 ISO 27017 云服务信息安全控制实施指引
 ISO 27701 隐私信息管理体系认证
 ISO 20000 IT服务管理体系认证
 ISO 22301 业务连续性管理体系认证
 ISO 9001 质量管理体系认证
 ISO 27018 个人可识别(PII)信息安全管理体系认证
 ISO 37301 合规管理体系认证
零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖 
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖 
入选 IDC 首次发布的边缘云报告-《中国边缘云研究2021》 
2021年荣获信通院可信云 SASE成熟度（首批）先进级 认证 
入选“2020年度中国 互联网百强 企业” 
2019年起，连续4年蝉联工信部可信云 CDN AAA级 最高级别认证 
2018年起，连续3年进入 Gartner 全球CDN服务市场指南报告 
2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
中华人民共和国成立70周年
• 在历年国家级、世界级重大活动期间，提供网络安全保障服务。
• 在2022年 网络安全攻防实战演练 中，为20余家企事业单位及政府部门一站式解决方案，保障客户在攻防演练期间 “零事故”。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.