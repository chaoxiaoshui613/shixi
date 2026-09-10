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

Document: Web安全加速操作手册.pdf [part 25]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 控制台 — [concept] 管理SDK配置的Web界面
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 泛域名 — [concept] 支持添加的域名类型，可覆盖所有次级域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 子域名 — [concept] 主域名下的二级或更次级域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 缓存 — [concept] 缓存数据
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 预热刷新 — [concept] 预热和刷新缓存的功能
  - 缓存预热 — [concept] 一种预先将内容缓存到节点以提升访问速度的功能
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.4.1. 新增/修改配置模板
点击【新增模板】按钮，进入“新增配置模板”页面；
新增模板后，点击【修改】按钮，进入“修改配置模板”窗口。
## 5.4.2. 绑定至业务
在【Web安全加速-配置模板】处点击“绑定至业务”按钮，进入“业务绑定”页面；
## 5.5. 证书管理
登录云盾控制台，选择【云安全加速—Web 安全加速—证书管理】
## 5.5.1. 申购证书
点击申购按钮，弹出申购证书窗口，输入需要申购证书的域名，点击确认按 钮即可；
➢ 申请证书前请保证域名已接入 WEB 安全加速；
➢ 如您需要为泛域名申购证书，请确保泛域名的主域名已接入 DNS安全加速；
➢ 免费证书只支持 Let‘s Encrypt 的域名型证书，有效期为 3 个月，到期自动续签；
## 5.5.2. 上传证书
点击【上传自有证书】按钮，进入“创建证书”窗口，在弹窗中填写证书名称并上传证书；
证书名称支持 4-50 位的汉字、英文字母、数字、特殊字符；
上传证书支持手动输入证书、上传文件提交证书公钥和私钥；
注意：
➢ 证书可以重复上传，但是证书名称不可重复。
➢ 证书支持手动输入、文件上传 2 种方式。
➢ 如您的证书需要被多个 Web 安全加速-业务列表中子域名使用，请您上传多次不同名称的相同证书，以保证您的使用。
## 5.5.3. 下载证书
在证书列表中选择想要下载的证书，点击下载按钮即可；
## 5.5.4. 证书关联
证书关联业务时，仅针对证书绑定的且已经添加到 Web安全加速-业务列表中的域名；
## 5.5.5. 编辑证书
对证书信息编辑时，新证书绑定域名需包含原证书所绑定的域名；
注意：
➢ 仅支持上传托管的证书进行编辑；
➢ 在修改时， \*.demo.com 包含 www.demo.com
## 5.5.6. 删除证书
客户可根据需要选中需要删除的证书，点击删除即可，但已绑定域名的证书不允许删除；
## 5.6. 任务列表
登录云盾控制台，选择【云安全加速—Web 安全加速—任务列表】
## 5.6.1. 批量任务
展示批量配置任务与模板配置任务及详情；
## 5.6.3. 缓存预热
展示预热刷新任务进度及详情
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.