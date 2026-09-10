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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 23]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 中汇通航 — [product] aliases=杭州中汇通航航空科技有限公司 竞品之一，侧重警用无人机管控与防御反制集成
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制
  - 靖安科技 — [product] 竞品之一，侧重国防/态势感知与大模型智能体指控
  - 山东博远 — [product] aliases=博远 竞品之一，有“一网统飞”数字监管平台
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 交管垂直方案 — [product] 新空安公司针对交通管理领域的垂直解决方案。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
上文：态深度适配。
• 对风筝线（大翼航空）：风筝线强在低空监视与侦测反制多源硬件融合；新空安强在行业应用平台层（接处警、巡检、交管执法闭环）与60+场景化解决方案。
• 对靖安科技：靖安侧重国防/态势感知与大模型智能体指控、融资超两亿；新空安侧重警政融合的实战落地与“平台+数据+服务”全周期体系，客户实战案例更聚焦于政务与交管。
• 对山东博远：博远有“一网统飞”数字监管平台、20余款载荷与50余种算法；新空安差异在于交管垂直应用（云警系统）、合肥“一网统飞”全国样板先发落地、以及AI Agent与算法自进化能力。
• 对中汇通航：中汇侧重警用无人机管控与防御反制集成（14省150+项目）；新空安差异在于飞行作业+反制监测一体化的双网双平台架构、以及交管违法取证执法闭环能力。
竞品尚未覆盖/新空安独有的能力点：算法自进化平台、AI Agent低空智能助手、云警系统交管垂直全流程执法闭环、合肥“一网统飞”改革样板、全国首家无人机机场接处警全自动侦察系统。
**七、其他（★）**
表格：所需信息 填写区 公司画册/产品手册PDF（用于提取文字内容） 另附 媒体报道标题及链接列表 已知媒体报道线索：①2024年7月央视报道合肥交警联合新空安研发无人机交通快处新模式； ②圆象低空产业观察《空中交警出圈！“新空安低空数智平台+交管垂直方案”入选安徽低空经济省级重点成果》（2026-04-26，yuanxiangsky.com/N/1131.html）； ③百度百科“新空安”词条； ④巢湖防汛、政务综合飞行、大型安保活动等案例多次获大疆行业应用推荐； ⑤大疆行业应用官网生态方案目录收录新空安无人机管理平台（enterprise.dji.com/cn/ecosystem/kongan-xinkong）。 融资事件（如有，提供时间、轮次、金额） 无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。 标准制定参与情况（如有，提供标准名称、类别） 无
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.