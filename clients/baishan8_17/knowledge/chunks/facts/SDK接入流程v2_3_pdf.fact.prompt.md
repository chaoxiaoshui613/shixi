You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: SDK接入流程v2.3.pdf

Known glossary terms (reference these as subjects):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 转发规则 — [concept] 四层业务中配置的转发规则，默认50条
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - AccessKey — [concept] 访问密钥，用于SDK初始化认证
  - UUID — [acronym] 通用唯一标识符，用于唯一标识设备或会话
  - init接口 — [concept] aliases=INIT SDK初始化接口，传入accesskey和UUID
  - getServerIPAndPort接口 — [concept] aliases=getServerIPAndPort 获取本地代理IP及端口的接口
  - getClientIP接口 — [concept] aliases=getClientIP 获取客户端真实IP的接口
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 域名+端口转发 — [concept] 转发规则配置方式之一，使用域名和端口组合
  - 本地代理 — [concept] SDK在本地建立的代理服务
  - X-Forwarded-For — [concept] HTTP请求头，用于传递客户端真实IP
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - armeabi — [concept] Android ARM架构的ABI
  - armeabi-v7a — [concept] Android ARMv7架构的ABI
  - X86 — [concept] 安卓CPU架构之一
  - framework — [concept] iOS SDK提供的集成形式之一
  - 互联网业务安全访问 — [concept] 控制台功能入口名称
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
  - 初始化SDK — [concept] SDK的初始化操作
  - 安全代理 — [concept] 用于隐藏源IP的代理服务
  - 七层转发 — [concept] 基于OSI七层模型的转发方式
  - 四层转发 — [concept] 基于OSI四层模型的转发方式
  - IOSSDK — [product] iOS平台的SDK
  - .a — [concept] iOS静态库文件格式
  - XCode — [product] 苹果公司的开发工具
  - libappvest.a — [product] AppVest的静态库文件
  - LIBZ — [product] zlib压缩库
  - AppVest — [product] SDK的类名或产品名
  - appvest.jar — [product] AppVest的jar包文件
  - 安全代理IP — [concept] 安全代理的IP地址
  - 安全代理端口 — [concept] 安全代理的端口号
  - 业务数据 — [concept] 业务相关的数据
  - 网络层异常 — [concept] 网络层出现的异常情况
  - WindowsSDK — [product] 面向Windows操作系统的软件开发工具包
  - 集成验收 — [concept] 系统集成后的验收测试环节
  - 热点共享 — [concept] 将电脑网络共享为WiFi热点的功能
  - 灰度测试 — [concept] 小范围试运行的测试方式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 缓存 — [concept] 缓存数据
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 高防 — [jargon] 高防IP或高防服务
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - .NET — [product] 微软公司的软件开发框架
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 互联网 — [concept] 全球性的计算机网络系统
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 目录
DK 接入流程 ... ......1 
一．集成前准备.. .....1 
1.转发规则配置. 
2.获取 AccessKey 跟 UUID .. ..4 
二．集成接入. ......5 
1.集成接入流程..... ....5 
2.集成注意事项... ...5 
三.各平台接入示例... .....6 
1.Android.... ........6 
2.IOS ..... ........7 
3.Windows SDK ........ .......9 
四．集成验收.... ....10
## 一．集成前准备
开始集成前建议先对自身业务做下梳理，确认下哪些业务需要接入 SDK，明确对应的业务端口、域名以及业务服务器 IP。
注意：业务服务器 IP 必须未在公网上解析暴露过，无法通过解析获取，最好是能跟其他的业务隔离开
## 1.转发规则配置
从【互联网业务安全访问】进入，【安全加速 SDK】选择相应的SDK套餐，点击【管理】进入配置界面，进行转发规则的配置与维护
## 配置说明：
【域名】：用于标识转发规则，无实际意义，对应域名配置可随机构造，无需备案，无需解析；可用于区分相同转发端口，不同源IP 的场景
【端口】：SDK 转发端口，不同的业务采用不同的转发端口，可结合域名标识一起区分不同的业务场景。
【负载均衡模式】：轮询、多个源的情况下，回源负载均衡；IP哈希，同一个客户端 IP回源IP 固定为一个。
【备注】：用于备注转发规则明细等。
【源类型】：IP，回源为IP；域名，回源为域名。如果IP不变的情况下建议采用 IP的形式。
【源配置】：配置回源 IP以及对应的回原端口，该端口为真实业务端口。
控制台转发规则配置方式分为两种：
## 2） 域名+端口转发
注意：1、转发端口跟源端口不用一一对应关系，即可以配置为转发端口 80，源端口 80，也可配置转发端口88，源端口 80。
2、域名仅做标识用，可以是真实业务域名，也可以是虚拟的域名，无需备案，无需解析。
## 2.获取 AccessKey 跟 UUID
Accesskey 获取：控制台对应套餐可直接复制
## 1.集成接入流程
调用2 个必须的接口即可。如下，Dest\_port 为业务端口，Domain为业务关联域名。
1）调用 init 接口初始化，传入参数 accesskey、UUID（两个参数必填，必须调用）。客户端启动后尽快初始化，且初始化一次就好。
2）调用 getServerIPAndPort 接口获取本地代理 IP 以及端口（必须调用）。
仅配置端口转发：getServerIPAndPort（"","Dest\_Port"）;
配置域名+端口转发：getServerIPAndPort（"Domain","Dest\_Port"）;
3）调用接口getClientIP获取客户端真实IP（根据业务选择是否调用，非必须）。
通过 HTTP 协议中请求头 X-Forwarded-For 或者 TCP 中封装到业务数据回源。传递IP 的 http 的请求头可根据自身业务自定义，SDK 也支持自动获取客户端 IP，具体可见《SDK 自动获取真实 IP.pdf》
4）和本地代理建立链接，发送请求。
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
## 1.Android
运行环境:Android 4.1 及以上系统版本
表格：名称 上 修改日期 类型 大小 armeabi 2019\7\14 17:00 文件夹 armeabi-v7a 2019\7\14 17:00 文件夹 x86 2019\7\14 17:00 文件夹 appvest.jar 2019\5\31 17:27 JAR 文件 12 KB
Android 接入流程接口示例
① 初始化 SDK（将获取到的 accesskey 跟 uuid 传入接口）：
int res = AppVest.init("\$accesskey", " \$uuid");
/\*初始化失败\*/
Log.w("MainActivity", "appvest init failed");
return;
② 获取安全代理的 IP 和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参
数传空字符串即可）
SecurityConnection conn =
AppVest.getServerIPAndPort("www.your-domian.com", 80);
if (conn.getServerPort() == -1) { /\* 获取安全代理 IP 和端口失败 \*/
return;
③ 通②中的IP 和端口建立连接，发送接收业务数据
connect(conn.getServerIP(), conn.getServerPort());
2.IOS
运行环境：iOS 8.0 及以上系统版本。
数传空字符串即可）
1）将 IOS SDK 加到应用工程。IOS SDK 提供 framework 和.a 两个版本，选择其其中一个即可
使用 XCode 打开应用工程，将 appvest\_framework 或者 libappvest.a 添加到工程中。由
于我们的SDK依赖于 libz，需要将这个库也添加进来。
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
## 四．集成验收
1、客户端抓包分析，源 IP 是否暴露。（需要一个可共享热点网络的电脑，安装抓包软件，如 wireshark）。将 PC 的热点共享出来（wifi 热点软件或者系统自带热点功能），手机连热点网络，打开抓包软件，再开启软件，将所有业务测试几遍，看是否能过抓到业务源 IP。复核有无其他域名解析到源 IP 的情况，如有建议业务隔离。
2、获取真实 IP，业务上确认下是否正常获取到用户真实 IP，获取失败可能得到的是高防节点 IP，可提供 IP 同技术确认。
3、业务上线前测试，建议上线前多做测试，可灰度测试2\~3 天，再进行全局更新。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.