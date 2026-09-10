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

Document: SDK接入流程v2.3.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - getServerIPAndPort接口 — [concept] aliases=getServerIPAndPort 获取本地代理IP及端口的接口
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 本地代理 — [concept] SDK在本地建立的代理服务
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - armeabi — [concept] Android ARM架构的ABI
  - armeabi-v7a — [concept] Android ARMv7架构的ABI
  - X86 — [concept] 安卓CPU架构之一
  - framework — [concept] iOS SDK提供的集成形式之一
  - 控制台 — [concept] 管理SDK配置的Web界面
  - 断线重连 — [concept] 网络断开后重新建立连接的过程
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - TCP转发 — [concept] 基于TCP协议的数据转发方式
  - 心跳机制 — [concept] 用于检测连接状态的机制
  - SDK节点 — [concept] SDK运行所依赖的节点
  - 源安全策略 — [concept] 针对源的安全策略配置
  - java代码混淆 — [concept] 对Java代码进行混淆处理
  - SDK的jar包 — [product] SDK的jar包文件
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - 业务数据 — [concept] 业务相关的数据
  - 网络层异常 — [concept] 网络层出现的异常情况
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 缓存 — [concept] 缓存数据
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - websocket — [contact] WebSocket，一种全双工通信协议。

---BEGIN DOCUMENT---
## 2.集成注意事项
1） 安卓、IOS、PC 端，不论 http、tcp、websocket 每次发起请求 、 断线重连以及都要重新调用 getServerIPAndPort，不可以缓存之前的返回结果。因为系统可能会关闭本地代理端口，没有重新调用接口直接建联将建联失败，导致业务异常。
2）向本地代理发起 HTTP 请求时，需要设置请求头中的 host 为真实的业务域名，（业务源服务器如果没有做域名映射绑定，一般可以不用设置）。
3）SDK 不支持证书校验，https 的请求需要取消证书校验。客户端在校验证书的时候会校验证书关联的域名，接入 SDK 后请求变成了 https://127.0.0.1:1234/这种形式，证书校验会出错，取消证书校验不影响 SSL 加密。
4）SDK 端提供 armeabi ， armeabi-v7a ， x86.这三个可以兼容所有安卓设备，有其他第三方 SDK 需要保持库文件一致，否则可能会导致程序崩溃。
5）支持封禁模拟器，默认为允许，有需求联系技术配置或者登陆控制台配置精准访问控制（精准访问控制仅支持 20190808 以上的 SDK 版本）。
6）ios 我们提供了.a 和framework，集成其中之一即可。
7）心跳机制：心跳机制要通过业务层面做判断，接入 sdk 后，业务数据走的是 TCP 转发，单纯看网络连通性并不准确，实际可能跟 sdk、sdk 节点网络正常，但是源响应异常的情况下是无法通过网络连通来判断。
8）客户端的网络处理需更健壮，在网络层异常时（异常断开断开或者超时），不能直接掉线或者异常闪退，应尽快重连重试，尽量不去提醒用户，避免用户网络不稳定时频繁提示将影响用户体验。
9）SDK节点较多且会不定期变动，建议关闭源安全策略。
10）如果 Android 项目做了 java 代码混淆，请确保不要混淆 SDK 的 jar 包，否则应用启动时会异常。项目混淆配置（若设置了代码混淆）里加上：
-keep class com.cf.msc.sdk.\*\*{\*;}
## 三.各平台接入示例
以下示例介绍接入 SDK 必须的两个接口，完整调用可以看完整代码示例
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.