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

Document: Web安全加速操作手册.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - 黑客渗透 — [concept] 黑客对系统的渗透攻击。
  - AI+语义+智能规则多引擎 — [concept] aliases=AI+语义+规则多引擎 结合AI、语义分析和智能规则的多引擎驱动机制
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - Bot风险管理 — [concept] 针对爬虫Bot的安全风险管理功能
  - 智能人机识别 — [concept] 智能区分人类用户和机器人的技术
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 泛域名 — [concept] 支持添加的域名类型，可覆盖所有次级域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 子域名 — [concept] 主域名下的二级或更次级域名
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 替身的攻防思想 — [concept] 一种安全防护理念，通过替身方式抵御攻击
  - 大数据 — [concept] 用于安全分析的技术
  - AI技术 — [concept] 人工智能技术，用于安全防护
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 添加网站 — [concept] 将网站接入Web安全加速的操作
  - 加速域名 — [concept] 用于加速的域名，支持泛域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 技术支持 — [concept] 提供技术帮助的团队
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - 付费版套餐 — [product] Web安全加速的付费服务套餐
  - 缓存 — [concept] 缓存数据
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 清理缓存 — [concept] 清除缓存的操作
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 带宽峰值 — [concept] 带宽使用的最高值指标
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 协议优化 — [concept] 优化网络协议以提升性能
  - 内容优化 — [concept] 对内容进行优化以提升访问体验。
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - Web/API — [contact] 在线业务类型，指Web应用和API接口
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - YUNDUNWeb安全防护解决方案 — [contact] 针对Web/API在线业务的一站式安全解决方案
  - Web安全加速体验版套餐 — [contact] Web安全加速的体验版套餐，域名添加无限制但功能模块有限
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 一、 产品说明
表格：文档目的 说明“Web安全加速”的操作流程。 文档概要 本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等 文档读者 销售、售后、客户 名词解释 无
表格1：
列包括：文档目的、说明“Web安全加速”的操作流程。。
文档目的为文档概要；说明“Web安全加速”的操作流程。为本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等。
文档目的为文档读者；说明“Web安全加速”的操作流程。为销售、售后、客户。
文档目的为名词解释；说明“Web安全加速”的操作流程。为无。
## 二、 产品定位
YUNDUN Web 安全防护解决方案是针对 Web/API 等在线业务提供的一站式安全解决方案。以替身的攻防思想，基于大数据、AI技术和健壮的全球网络资源，一站式解决在线业务的应用漏洞、黑客渗透、爬虫 Bot、DDoS 等安全威胁，满足合规要求，并可保持或提高服务质量，全面提高用户体验。目前方案支持IPv4/IPv6 双栈自适应。
## 三、 产品特色
➢ 性能优化：前端优化、链路优化；
➢ 移动优化：协议优化，内容优化，高效链路；
➢ 统计报告：精细化的服务统计报表，提供原始日志下载；
➢ 免费 5Mbps/月的带宽峰值，不限流量，节点根据网站信誉度分配；
➢ AI+语义+智能规则多引擎驱动，支持定向威胁诱捕；
➢ 网站快照，内容防篡改，多次大型网络安保无一被黑；
➢ Bot风险管理、智能人机识别、精细化访问控制；
## 四、 快速接入
将网站快速接入 Web 安全加速，具体步骤如下：
## 4.1.1. 添加网站
登录上海云盾控制台，选择【云安全加速--Web 安全加速—业务列表】，点击【添加网站】按钮，在弹出的窗口中输入域名，点击添加按钮；
## 4.1.2. 加速域名说明
➢ 支持泛域名添加，添加后将实现对其所有次级域名加速的效果；
➢ 加速域名不支持重复添加，若遇到“域名已经存在”的问题，请联系技术支持处理；
➢ Web 安全加速体验版套餐支持添加域名无限制，但功能配置模块有限；
➢ Web安全加速付费版套餐默认仅能添加 10个域名（1 个主域名、9 个子域名），但支持更多功能配置；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.