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

Document: SDK接入流程v2.3.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - AccessKey — [concept] 访问密钥，用于SDK初始化认证
  - UUID — [acronym] 通用唯一标识符，用于唯一标识设备或会话
  - init接口 — [concept] aliases=INIT SDK初始化接口，传入accesskey和UUID
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - armeabi — [concept] Android ARM架构的ABI
  - armeabi-v7a — [concept] Android ARMv7架构的ABI
  - X86 — [concept] 安卓CPU架构之一
  - Android — [concept] 安卓操作系统平台
  - 初始化SDK — [concept] SDK的初始化操作
  - 安全代理 — [concept] 用于隐藏源IP的代理服务
  - 七层转发 — [concept] 基于OSI七层模型的转发方式
  - 四层转发 — [concept] 基于OSI四层模型的转发方式
  - IOSSDK — [product] iOS平台的SDK
  - .a — [concept] iOS静态库文件格式
  - LIBZ — [product] zlib压缩库
  - AppVest — [product] SDK的类名或产品名
  - appvest.jar — [product] AppVest的jar包文件
  - 安全代理IP — [concept] 安全代理的IP地址
  - 安全代理端口 — [concept] 安全代理的端口号
  - 业务数据 — [concept] 业务相关的数据
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - .NET — [product] 微软公司的软件开发框架
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景

---BEGIN DOCUMENT---
## 1.Android
上文：依赖于 libz，需要将这个库也添加进来。
2）IOS SDK 接入流程接口示例
① 初始化 SDK （将获取到的 accesskey 跟 uuid 传入接口）
AppVest \*appvest = [[AppVest alloc] init]; 
int rc = [appvest init: @"\$accesskey" uuid: @" \$uuid"]; 
if (rc != 0) { 
return; /\* 初始化失败 \*/ 
}
② 获取安全代理的 IP 和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参
if (rc != 0) { 
return; /\* 获取安全代理 IP 和端口失败 \*/ 
}
```javascript
sockaddr_in serAddr;
serAddr.sin_family = AF_INET;
serAddr.sin_port = htons(conn.port); /* conn.port 为安全代理端口 */
serAddr.sin_addr.S_un.S_addr = inet_addr(conn.ip); /* conn.ip 为安全代理 IP
```
③ 通②中的IP 和端口建立连接，发送接收业务数据
```javascript
connect(conn.ip, conn.port);
```
表格1：
列包括：名称 上、修改日期、类型、大小。
名称 上为armeabi；修改日期为2019\7\14 17:00；类型为文件夹。
名称 上为armeabi-v7a；修改日期为2019\7\14 17:00；类型为文件夹。
名称 上为x86；修改日期为2019\7\14 17:00；类型为文件夹。
名称 上为appvest.jar；修改日期为2019\5\31 17:27；类型为JAR 文件；大小为12 KB。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.