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

Document: SDK接入流程v2.3.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - AccessKey — [concept] 访问密钥，用于SDK初始化认证
  - UUID — [acronym] 通用唯一标识符，用于唯一标识设备或会话
  - init接口 — [concept] aliases=INIT SDK初始化接口，传入accesskey和UUID
  - getServerIPAndPort接口 — [concept] aliases=getServerIPAndPort 获取本地代理IP及端口的接口
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 安全代理 — [concept] 用于隐藏源IP的代理服务
  - 七层转发 — [concept] 基于OSI七层模型的转发方式
  - 四层转发 — [concept] 基于OSI四层模型的转发方式
  - .a — [concept] iOS静态库文件格式
  - 业务数据 — [concept] 业务相关的数据
  - WindowsSDK — [product] 面向Windows操作系统的软件开发工具包
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - Windows — [concept] 微软公司开发的操作系统
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景

---BEGIN DOCUMENT---
## 3.Windows SDK
运行环境：XP 以及XP 以上的操作系统。
① 初始化（将获取到的 accesskey 跟 uuid 传入接口）
int rc = init("\$accesskey", "\$uuid");
```javascript
if (rc != 0) {
```
printf("初始化失败！\n");
return -1;
② 获取安全代理的 IP 和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参
数传空字符串即可）
```c
security_connection_t conn;
int rc = getServerIPAndPort(&conn, "www.your-domain.com", 80);
if (rc != 0) {
return -1;
}
```
③ 通②中的IP 和端口建立连接，发送接收业务数据。
```c
if (connect(sockfd, (sockaddr *)&serAddr, sizeof(serAddr)) == SOCKET_ERROR)
{
printf("connect error !");
closesocket(sockfd);
WSACleanup();
return -1;
}
char *buffer = "GET / HTTP/1.1\r\n"
"Connection: close\r\n"
"Host: www.your-domian.com\r\n\r\n";
rc = send(sockfd, buffer, strlen(buffer), 0);
if (rc == -1) {
printf("send data failed\n");
WSACleanup();
return -1;
}
```
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.