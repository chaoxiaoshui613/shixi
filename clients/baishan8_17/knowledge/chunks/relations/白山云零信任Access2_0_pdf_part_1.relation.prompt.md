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

Document: 白山云零信任Access2.0.pdf [part 1]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 白山云零信任Access2.0 — [product] aliases=Access2.0 白山云推出的基于零信任理念的安全产品，版本为2.0
  - 关键信息基础设施 — [concept] 国家网络安全法中的概念，指对国家安全、经济等至关重要的信息基础设施
  - 网络空间主权 — [concept] 国家在网络空间的主权概念
  - 网络安全战略 — [concept] 国家制定的网络安全方面的战略
  - 网络安全风险 — [concept] 来自境内外的网络安全风险
  - 网络运行安全 — [concept] 网络安全法中的概念，指网络运行方面的安全
  - 网络信息安全 — [concept] 网络安全法中的概念，指网络信息方面的安全
  - 监测预警 — [concept] 网络安全法中的概念，指对网络安全风险的监测和预警
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - 总则 — [concept] 法律文件中的总则部分
  - 附则 — [concept] 法律文件中的附则部分
  - 网络安全保障体系 — [concept] 用于保障网络安全的体系
  - 网络安全保护能力 — [concept] 保护网络安全的能力
  - 网络安全政策 — [concept] 国家制定的网络安全政策
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - Access2.0 — [product] 白山云零信任产品的版本名称

---BEGIN DOCUMENT---
## 白山云零信任Access2.0
基于零信任理念的全新安全架构体系
2 0 2 3 年 1 月
## 目录
背景和挑战 
基于零信任的解决方案 
应用场景及实践案例 
关于白山
## 01 背景和挑战
数字化时代下的挑战国家政策/市场预测
## 数字化时代企业IT架构变化
网络边界逐渐消失，传统安全架构无法满足业务发展需求
## 数字化时代新IT架构带来的挑战
数据泄露非法攻击“内鬼”影子资产层层跳转资源维护换网掉线访问延时内部员工外部伙伴内外资源行为管控
传统方式已经无法满足新IT架构的变化。安全和用户体验如何平衡？牺牲安全提升用户体验，还是降低用户体验提升安全性？
## 中华人民共和国网络安全法
(2016年11月7日第十二届全国人民代表大会常务委员会第二十四次会议通过）
目 录
健康发展，制定本法。
第一章总 则
第二章 网络安全支持与促进营、维护和使用网络，以及网络安全的监督管理，适用本法。
第三章 网络运行安全第一节 一般规定
第二节 关键信息基础设施的运行安全第四章 网络信息安全
第五章 监测预警与应急处置第六章 法律责任
第七章 附 则
全人才，建立健全网络安全保障体系，提高网络安全保护能力。
第一章 总 则
第一条为了保障网络安全，维护网络空间主权和国家安全、社会公共利益，保护公民、法人和其他组织的合法权益，促进经济社会信息化
第四条 国家制定并不断完善网络安全战略，明确保障网络安全的基本要求和主要目标，提出重点领域的网络安全政策、工作任务和措施。
第五条国家采取措施，监测、防御、处置来源于中华人民共和国境内外的网络安全风险和— 899 —
## 中华人民共和国主席令
第五十三号
《中华人民共和国网络安全法》已由中华人民共和国第十二届全国人民代表大会常务委员会第二十四次会议于2016年11月7日通过，现予公布，自2017年6月1日起施行。
中华人民共和国主席习近平2016年11月7日
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.