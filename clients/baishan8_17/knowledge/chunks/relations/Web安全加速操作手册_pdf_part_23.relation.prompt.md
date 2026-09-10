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

Document: Web安全加速操作手册.pdf [part 23]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 精准访问控制规则 — [concept] 用于精准访问控制的核心规则，由匹配条件和处置方式构成
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - 追加 — [concept] 在现有基础上新增的添加方式
  - 批量删除 — [concept] 一种操作，用于批量删除配置。
  - NS接入 — [concept] 通过NS（Name Server）方式接入域名的模式
  - TCP安全加速套餐 — [product] 一种安全加速服务套餐，针对TCP协议
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击

---BEGIN DOCUMENT---
## 5.1.10.2..17. 内容安全-内容替换
内容替换批量配置支持保留原配置、OFF、默认、自定义、混合模式；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭内容替换；
默认：所选域名的内容替换配置均修改为默认；
自定义：所选域名的内容替换配置均修改为自定义，支持追加或覆盖添加敏感词；
混合模式：所选域名的内容替换配置均修改为混合模式，支持追加或覆盖添加敏感词；
防盗链批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭防盗链；
ON：所选域名均开启防盗链，且支持对防盗链追加/覆盖添加策略；
区域屏蔽批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭区域屏蔽；
ON：所选域名均开启区域屏蔽，且支持修改屏蔽模式、区域、访问控制时间策略；
防CC批量配置支持保留原配置、OFF、默认、普通、严格、验证码模式；
## 5.1.10.2..21. 业务安全-源站保护
源站保护批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭源站保护；
ON：所选域名均开启源站保护，且支持修改回源请求数；
## 5.1.10.2..22. 精准访问控制
精准访问控制批量配置支持保留原配置、ON、OFF；
其中保留原配置：所选域名不做任何配置修改；
OFF：所选域名均关闭精准访问控制；
ON：所选域名均开启精准访问控制，且支持追加、覆盖添加精准访问控制规则；
追加：即在已有规则的基础上新增精准访问控制策略；
覆盖添加：即删除已有规则后再新增精准访问控制策略；
新增规则操作请参考精准访问控制配置；
## 5.1.10.3. 批量删除
客户输入需要删除的域名，点击提交按钮，会生成一条批量任务，任务详情请前往任务列表中查看；
其中使用 NS接入的域名需要先修改为回源、已添加至 TCP 安全加速套餐的需要先解除与TCP 安全加速套餐的绑定关系方可删除成功。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.