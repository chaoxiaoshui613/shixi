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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 运营商直连 — [jargon] 直接与电信运营商建立连接，减少中间环节，提高通信质量和稳定性。
  - 出海企业 — [jargon] 指将业务拓展到海外市场的中国企业，通常需要跨境通信服务。
  - VASP证书 — [acronym] 菲律宾虚拟资产服务提供商（Virtual Asset Service Provider）许可证，合规运营虚拟资产相关业务所需。
  - PSE证书 — [acronym] 印度尼西亚邮政服务提供商（Penyelenggara Sistem Elektronik）证书，电子系统运营合规认证。
  - ISO27001 — [acronym] 信息安全管理体系国际标准，规定组织建立、实施、维护和改进信息安全管理的要求。
  - ISO9001 — [acronym] 质量管理体系国际标准，规定组织满足客户要求和提升客户满意度的质量管理要求。
  - 智能验证 — [concept] 结合短信和语音等多种方式自动切换的验证方案，提升验证效率和稳定性。
  - 运营商直连通道 — [concept] 与电信运营商直接对接的通信线路，相比间接通道具有更高的送达率和稳定性。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 云安全联盟 — [concept] 国际性云计算安全组织，致力于推广云安全最佳实践和标准，大中华区设有分会。
  - 通信资源 — [concept] 指短信、语音等通信服务所需的运营商网络资源，包括通道、号码等。
  - 菲律宾vasp证书 — [term] 自动从事实抽取创建（作为目标）: cpaas → certifies
  - 云安全联盟大中华区 — [term] 自动从事实抽取创建（作为目标）: cpaas → part_of
  - 印度尼西亚pse证书 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → certifies
  - iso27001信息安全管理体系认证 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → certifies
  - iso9001质量管理体系认证 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → certifies
  - 中国通信企业协会会员单位 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 云安全联盟大中华区会员单位 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 深圳市跨境电子商务协会理事单位 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 中国通信企业协会 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 深圳市跨境电子商务协会 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 智能验证解决方案 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → provides
  - 全球短信语音服务 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → provides

---BEGIN DOCUMENT---
## **4.1 全球10余个分支机构**
颂量的总部坐落于中国创新之都深圳，目前已在香港、美国、新加坡、菲律宾、印度尼西亚、尼日利亚等**10多个**国家和地区设立了**分支机构**。
**亚洲**
深圳、香港（中国）
新加坡
雅加达（印尼）
北宁（越南）
马尼拉（菲律宾）
达卡（孟加拉）
曼谷（泰国）
印度
**北美洲**
洛杉矶（美国）
圣保罗（巴西）
**非洲**
内罗毕（肯尼亚）
拉格斯（尼日利亚）
14
## **4.2 500+优质通信资源**
**颂量集合全球近1000家优质通信资源，快速为出海企业匹配所需通信资源。**
**重点优势资源国家与地区**
**（运营商直连通道）**
**东南亚**
印尼、越南、菲律宾、泰国
**中东**
沙特、阿联酋、土耳其
**拉美**
墨西哥、巴西、秘鲁、哥伦比亚
**非洲**
尼日利亚、肯尼亚、加纳、埃及
**南亚**
印度、孟加拉、巴基斯坦
......
仅展示部分案例
15
## **4.3 荣誉和行业认证**
**菲律宾VASP证书**
**印度尼西亚PSE证书**
**ISO27001信息安全管理体系认证**
**ISO9001质量管理体系认证**
**中国通信企业协会会员单位**
**云安全联盟大中华区会员单位**
**深圳市跨境电子商务协会理事单位**
16
CONTACT
深圳市颂量科技有限公司
深圳市龙华区利金城科技工业园T2座21楼
marketing@itniotech.com
400-999-8488
www.itniotech.cn
17
值得信赖的国际
智能验证解决方案提供商
*全球短信语音服务引领者*
THANK YOU！
18
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.