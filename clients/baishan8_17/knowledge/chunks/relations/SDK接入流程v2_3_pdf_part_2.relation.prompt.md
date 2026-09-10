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

Document: SDK接入流程v2.3.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - AccessKey — [concept] 访问密钥，用于SDK初始化认证
  - UUID — [acronym] 通用唯一标识符，用于唯一标识设备或会话
  - init接口 — [concept] aliases=INIT SDK初始化接口，传入accesskey和UUID
  - getServerIPAndPort接口 — [concept] aliases=getServerIPAndPort 获取本地代理IP及端口的接口
  - getClientIP接口 — [concept] aliases=getClientIP 获取客户端真实IP的接口
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 域名+端口转发 — [concept] 转发规则配置方式之一，使用域名和端口组合
  - 本地代理 — [concept] SDK在本地建立的代理服务
  - X-Forwarded-For — [concept] HTTP请求头，用于传递客户端真实IP
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 业务数据 — [concept] 业务相关的数据
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景

---BEGIN DOCUMENT---
## 1.集成接入流程
调用2 个必须的接口即可。如下，Dest\_port 为业务端口，Domain为业务关联域名。
1）调用 init 接口初始化，传入参数 accesskey、UUID（两个参数必填，必须调用）。客户端启动后尽快初始化，且初始化一次就好。
2）调用 getServerIPAndPort 接口获取本地代理 IP 以及端口（必须调用）。
仅配置端口转发：getServerIPAndPort（"","Dest\_Port"）;
配置域名+端口转发：getServerIPAndPort（"Domain","Dest\_Port"）;
3）调用接口getClientIP获取客户端真实IP（根据业务选择是否调用，非必须）。
通过 HTTP 协议中请求头 X-Forwarded-For 或者 TCP 中封装到业务数据回源。传递IP 的 http 的请求头可根据自身业务自定义，SDK 也支持自动获取客户端 IP，具体可见《SDK 自动获取真实 IP.pdf》
4）和本地代理建立链接，发送请求。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.