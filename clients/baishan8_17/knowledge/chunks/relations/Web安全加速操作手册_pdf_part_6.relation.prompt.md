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

Document: Web安全加速操作手册.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - cname值 — [concept] 用于解析高防IP的CNAME记录值，客户需在代码中调整
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - A记录 — [concept] 将域名解析到IP地址的DNS记录类型
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - YUNDUNDNS — [product] YUNDUN提供的DNS服务器名称
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - DNSpod — [product] 一个DNS服务提供商
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 加速域名 — [concept] 用于加速的域名，支持泛域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 域名审核 — [concept] 对添加的域名进行人工审核的过程
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - CNAME模式 — [concept] 通过CNAME记录实现网站加速的接入方式
  - CNAME域名 — [concept] 分配给用户的CNAME别名域名
  - NS模式 — [concept] 通过托管到YUNDUN DNS安全加速实现网站加速的接入方式
  - 显隐性转发 — [concept] 一种将请求自动重定向到指定 URL 的功能
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 域名节点调度 — [concept] 批量修改域名节点状态的功能
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速网络 — [contact] Web安全加速的网络类型
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 4.3.2. 接入方式
➢ CNAME 模式
该模式下，网站审核通过后，您将被分配一个 CNAME 域名，通过在您
的DNS服务商添加该CNAME记录，则可实现网站加速。具体步骤如下：
a) 域名审核通过后，在网站列表开启功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）；
b) 点击复制分配给您的 CNAME 别名，至您的域名 DNS 服务商处，如万网、阿里云解析、DNSPod、新网），添加该 CNAME 记录。
## ➢ NS 模式
该模式的使用前提是，须将网站托管到 YUNDUN DNS 安全加速，且已添加 A 记录或 CNAME 记录。开启功能开关（域名节点调度处，回源状态设置为 Web 安全加速网络），则控制域名解析到 Web 安全加速节点；关闭功能开关（域名节点调度处，状态设置回源），域名解析恢复到您在YUNDUN -云安全加速-DNS安全加速处添加的设置。
a) 将域名托管到 YUNDUN DNS 安全加速，并添加相应主机头的 A 记录或 CNAME 记录，详见 DNS 安全加速操作文档；
b) 网站审核通过后，选择 NS模式，并开启网站功能开关（域名节点调度处，回源状态设置为 Web安全加速网络）。
## 4.4. 开启加速开关
验证 Web 安全加速服务是否生效：在添加完 CNAME 记录或开启 NS 模式后，一般会在 3-5 分钟生效。您可以本地 ping 所添加的加速域名，ping 出的结果为对应的CNAME 值或解析到Web安全加速节点，即表示 Web 安全加速功能生效。
## 5.1. 业务列表
在Web安全加速网站控制台，支持对添加的加速域名，进行【显隐性转发】【回源配置】、【性能优化】、【高级配置】、【应用安全】、【内容安全】、【业务安全】、【精准访问控制】、【网络安全】设置。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.