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

Document: Web安全加速操作手册.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 显隐性转发 — [concept] 一种将请求自动重定向到指定 URL 的功能
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源HOST — [concept] 自定义回源时访问的 WEB 服务器域名
  - Range回源 — [concept] 支持 Range 请求的回源功能，可提高缓存命中率
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 缓存命中率 — [concept] 缓存命中的比例
  - 响应速度 — [concept] 系统响应的速度
  - 缓存 — [concept] 缓存数据
  - 接入模式 — [concept] 域名接入的方式
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - ISO — [acronym] 国际标准化组织认证
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速网络 — [contact] Web安全加速的网络类型
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.1. 显隐性转发
【Web 安全加速-业务列表】点击更多按钮，弹出显隐性转发按钮，点击显隐性转发按钮后，弹出显隐性转发配置窗口；
将请求自动重定向到指定 URL；
开启该功能后，控制台内相关功能配置将不再生效
表格：网站 接入状态/服务状态 接入模式 域名节点调究 操作 ① 审核中 0 CNAME O NS 回源√ 控制台 更多 © 未接入 O CNAME O NS WEB安全加速网络 控制台更多 0 未启用 CNAME NS 0 O 回源 显隐性转发
表格1：
列包括：网站、接入状态/服务状态、接入模式、域名节点调究、操作。
接入状态/服务状态为① 审核中；接入模式为0 CNAME O NS；域名节点调究为回源√；操作为控制台 更多。
接入状态/服务状态为© 未接入；接入模式为O CNAME O NS；域名节点调究为WEB安全加速网络；操作为控制台更多。
接入状态/服务状态为0 未启用；接入模式为CNAME NS 0 O；域名节点调究为回源；操作为显隐性转发。
## 5.1.2. 回源配置
【Web安全加速-业务列表】点击【控制台】按钮，进入【回源配置】；
## 5.1.2.1.源站设置
支持指定回源地址和监听端口，支持回源到 IP 及域名。具体信息请参考快速接入-源站设置；
## 5.1.2.2.回源 HOST
自定义 Web安全加速节点取源站数据时所需访问的 WEB 服务器域名；
## 5.1.2.3.Range 回源
需要源站支持 Range请求，开启后可以按块缓存，按需回源，提高缓存命中率和相应速度；
Range 回源 需要源站支持Ranqe请求，开启后可以按块缓存，按需回源，提高缓存命中率和响应速度 
OFF 
只对下面这些文件后缀名生效 
视频：AVI,MP4、RMVBFLV、WMV,MOV,3GP、ASF、MPG,F4V、MKV,VOB、M3U8、TS、DAT、RM 
音频：MP3、OGG、M4A、WMA、AIF、AU 
安装包：APK、ZIP、EXE、RAR、IPA、PXL、DEB、SIS、JAR、XAP 
其他: SO. CUE. CCD. MDS. IMG. 7Z. CAB. DHP. GZ. ISO. MPO. PBCV. PXL. ONP. P00, XY. XY2
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.