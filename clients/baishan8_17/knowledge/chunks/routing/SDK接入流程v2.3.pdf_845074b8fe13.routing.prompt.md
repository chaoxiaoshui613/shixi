You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: SDK接入流程v2.3.pdf
Document title: SDK接入流程v2.3
Headings:
- SDK 接入流程
- 目录
- 一．集成前准备
- 1.转发规则配置
- 配置说明：
- 1） 端口转发
- 2） 域名+端口转发
- 2.获取 AccessKey 跟 UUID
- 二．集成接入
- 1.集成接入流程
- 2.集成注意事项
- 三.各平台接入示例
- 1.Android
- 3.Windows SDK
- 四．集成验收

---BEGIN CONTENT SAMPLE---
[Page: 1]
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

[Page: 1]
## 一．集成前准备
开始集成前建议先对自身业务做下梳理，确认下哪些业务需要接入 SDK，明确对应的业务端口、域名以及业务服务器 IP。
注意：业务服务器 IP 必须未在公网上解析暴露过，无法通过解析获取，最好是能跟其他的业务隔离开

[Page: 1]
## 1.转发规则配置
从【互联网业务安全访问】进入，【安全加速 SDK】选择相应的SDK套餐，点击【管理】进入配置界面，进行转发规则的配置与维护

[Page: 2]
## 配置说明：
【域名】：用于标识转发规则，无实际意义，对应域名配置可随机构造，无需备案，无需解析；可用于区分相同转发端口，不同源IP 的场景
【端口】：SDK 转发端口，不同的业务采用不同的转发端口，可结合域名标识一起区分不同的业务场景。
【负载均衡模式】：轮询、多个源的情况下，回源负载均衡；IP哈希，同一个客户端 IP回源IP 固定为一个。
【备注】：用于备注转发规则明细等。
【源类型】：IP，回源为IP；域名，回源为域名。如果IP不变的情况下建议采用 IP的形式。
【源配置】：配置回源 IP以及对应的回原端口，该端口为真实业务端口。
控制台转发规则配置方式分为两种：

[Page: 3]
## 2） 域名+端口转发
注意：1、转发端口跟源端口不用一一对应关系，即可以配置为转发端口 80，源端口 80，也可配置转发端口88，源端口 80。
2、域名仅做标识用，可以是真实业务域名，也可以是虚拟的域名，无需备案，无需解析。

[Page: 4]
## 2.获取 AccessKey 跟 UUID
Accesskey 获取：控制台对应套餐可直接复制

[Page: 5]
## 1.集成接入流程
调用2 个必须的接口即可。如下，Dest\_port 为业务端口，Domain为业务关联域名。
1）调用 init 接口初始化，传入参数 accesskey、UUID（两个参数必填，必须调用）。客户端启动后尽快初始化，且初始化一次就好。
2）调用 getServerIPAndPort 接口获取本地代理 IP 以及端口（必须调用）。
仅配置端口转发：getServerIPAndPort（"","Dest\_Port"）;
配置域名+端口转发：getServerIPAndPort（"Domain","Dest\_Port"）;
3）调用接口getClientIP获取客户端真实IP（根据业务选择是否调用，非必须）。
通过 HTTP 协议中请求头 X-Forwarded-For 或者 TCP 中封装到业务数据回源。传递IP 的 http 的请求头可根据自身业务自定义，SDK 也支持自动获取客户端 IP，具体可见《SDK 自动获取真实 IP.pdf》
4）和本地代理建立链接，发送请求。

[Page: 5]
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

[Page: 6]
## 三.各平台接入示例
以下示例介绍接入 SDK 必须的两个接口，完整调用可以看完整代码示例

[Page: 6]

[... middle omitted ...]

名称 上为x86；修改日期为2019\7\14 17:00；类型为文件夹。
名称 上为appvest.jar；修改日期为2019\5\31 17:27；类型为JAR 文件；大小为12 KB。

[Page: 9]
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

[Page: 10]
## 四．集成验收
1、客户端抓包分析，源 IP 是否暴露。（需要一个可共享热点网络的电脑，安装抓包软件，如 wireshark）。将 PC 的热点共享出来（wifi 热点软件或者系统自带热点功能），手机连热点网络，打开抓包软件，再开启软件，将所有业务测试几遍，看是否能过抓到业务源 IP。复核有无其他域名解析到源 IP 的情况，如有建议业务隔离。
2、获取真实 IP，业务上确认下是否正常获取到用户真实 IP，获取失败可能得到的是高防节点 IP，可提供 IP 同技术确认。
3、业务上线前测试，建议上线前多做测试，可灰度测试2\~3 天，再进行全局更新。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.