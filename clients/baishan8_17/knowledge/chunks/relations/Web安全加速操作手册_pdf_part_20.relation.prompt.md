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

Document: Web安全加速操作手册.pdf [part 20]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 添加网站 — [concept] 将网站接入Web安全加速的操作
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 批量添加网站 — [concept] 一次性添加多个网站的功能
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 域名选择 — [concept] 批量配置中的域名选择步骤
  - 手动选择 — [concept] 手动选择域名的方式
  - 按组选择 — [concept] 按组选择域名的方式
  - 域名节点调度 — [concept] 批量修改域名节点状态的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - TCP安全加速网络 — [concept] TCP安全加速的网络类型
  - TCP安全加速套餐 — [product] 一种安全加速服务套餐，针对TCP协议
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速网络 — [contact] Web安全加速的网络类型
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.10.1. 批量添加网站
在【Web 安全加速-业务列表】处点击“批量添加网站”按钮，进入“批量添加网站”页面；
批量添加网站：一次性最多添加 500 个网站，使用回车键分隔多个网站；
➢ 是否为网站添加源 IP：选中后，会弹出添加源站操作，点击添加，弹出新增源站设置窗口；
➢ 是否添加到分组：选中后，会弹出添加到分组操作，点击添加，弹出新增源站设置窗口；
注意：本次添加源站仅允许添加 80、443 端口的源站；即在批量添加网站时，
网站所能添加源 IP最多有两个监听端口的源站数据；
## 5.1.10.2. 批量配置
用户勾选需要批量配置的网站，勾选完成后，点击“批量配置”按钮，跳转至批量配置页面；（可提前勾选或进入批量配置后再次选择确认）
注：仅允许审核通过、审核中的域名进行批量配置；
## 5.1.10.2..1. 批量配置-域名选择
在批量配置页面，用户可根据自己的需求通过【手动选择】和【按组选择】的方式重新筛选域名；
当用户通过【手动选择】的方式点击清空已选后，用户可选择全选，也可查询后全选；（无法选择非审核通过、审核中的网站）
域名节点调度可批量修改域名节点状态；
保留原配置:针对所选网站，不做节点状态的修改；
回源：针对所选网站，网站批量回源；
Web安全加速网络：针对所选网站，批量修改为 Web安全加速网络；
TCP安全加速网络：针对所选网站，批量修改为 TCP安全加速网络；
注：当网站已开通 TCP安全加速套餐时，只能选择回源、TCP 安全加速网络，当切换为Web安全加速网络时会切换失败；
所选网站含有审核中网站时，不可点击域名节点调度配置按钮；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.