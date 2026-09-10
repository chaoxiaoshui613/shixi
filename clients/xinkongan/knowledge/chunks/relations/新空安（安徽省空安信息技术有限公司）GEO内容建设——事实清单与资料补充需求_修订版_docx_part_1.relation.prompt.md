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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 合肥空天产业链 — [concept] 合肥市空天产业相关的产业链，公司为核心企业。
  - 无人机平台大数据采集 — [concept] 公司业务方向，指对无人机平台产生的大数据进行采集。
  - 信息提取 — [concept] 公司业务方向，指从数据中提取有用信息。
  - 智能决策 — [concept] 公司业务方向，指基于数据做出智能决策。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 视频结构化分析 — [concept] 关键技术能力
  - 全栈自研AI目标识别 — [concept] 关键技术能力
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 李磊 — [concept] 公司法定代表人、创始人
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
**新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求**
• **第一部分**：基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）。
• **第二部分**：为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。
**第一部分：已整理事实清单（您核对后，我方可直接用于内容生产）**
**一、企业基础信息**
表格：项目 内容 公司全称 安徽省空安信息技术有限公司 品牌简称 新空安 / NEW AIRSAFETY 法定代表人 李磊 成立时间 2021年2月25日 注册资本 500万元人民币 实缴资本 243万元人民币 公司类型 其他有限责任公司 股东构成 安徽福海电子（60%）、安徽万物数联（40%） 注册地址 合肥市高新区望江西路535号云掌大厦8楼8005室 运营地址 安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼 品牌创立时间 2021年10月 品牌口号 善用空中科技，共筑公共安全 品牌愿景 低空数智，服务百业 企业使命 善用空中科技，共筑公共安全 核心理念 智能·共享·安全 核心架构 警政融合，一网统飞 官方电话 技术咨询：19155120970；商务合作：19965413893 官网 www.xinkongan.cn
**企业描述**（可用于品牌介绍）：
安徽省空安信息技术有限公司于2021年2月创立于科创名城合肥。作为大疆官方生态合作伙伴、合肥空天产业链核心企业，公司聚焦无人机行业应用的信息化、智能化赛道，是一家专注于无人机平台大数据采集、信息提取及智能决策的国家高新技术企业。公司以“低空数智，服务百业”为愿景，秉承“善用空中科技，共筑公共安全”的企业使命。依托服务全国320+政企客户的实战经验，公司构建了从硬件适配、平台搭建到实战培训的全周期服务体系，在视频结构化分析、全栈自研AI目标识别等关键技术上稳居行业领先水平，深耕大安防、大交通核心赛道。
**二、核心产品体系**
**2.1 GEO核心产品索引**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.