You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}

---

Document: SDK接入流程v2.3.pdf

---BEGIN DOCUMENT---
### 1.转发规则配置
SDK 接入流程 目录 SDK接入流程 ........................................................................................................................... 1 一．集成前准备 ............................................................................................................... 1 1.转发规则配置 ........................................................................................................ 1 2.获取AccessKey跟UUID ....................................................................................... 4 二．集成接入 ................................................................................................................... 5 1.集成接入流程 ........................................................................................................ 5 2.集成注意事项 ........................................................................................................ 5 三.各平台接入示例 .......................................................................................................... 6 1.Android ................................................................................................................... 6 2.IOS .......................................................................................................................... 7 3.Windows SDK ......................................................................................................... 9 四．集成验收 ................................................................................................................. 10 一．集成前准备 开始集成前建议先对自身业务做下梳理，确认下哪些业务需要接入SDK，明确对应的业 务端口、域名以及业务服务器IP。 注意：业务服务器IP必须未在公网上解析暴露过，无法通过解析获取，最好是能跟其 他的业务隔离开 1.转发规则配置 从【互联网业务安全访问】进入，【安全加速SDK】选择相应的SDK套餐，点击【管理】 进入配置界面，进行转发规则的配置与维护 配置说明： 【域名】：用于标识转发规则，无实际意义，对应域名配置可随机构造，无需备案，无 需解析；可用于区分相同转发端口，不同源IP的场景 【端口】：SDK转发端口，不同的业务采用不同的转发端口，可结合域名标识一起区分 不同的业务场景。 【负载均衡模式】：轮询、多个源的情况下，回源负载均衡；IP哈希，同一个客户端IP 回源IP固定为一个。 【备注】：用于备注转发规则明细等。 【源类型】：IP，回源为IP；域名，回源为域名。如果IP不变的情况下建议采用IP的 形式。 【源配置】：配置回源IP以及对应的回原端口，该端口为真实业务端口。 控制台转发规则配置方式分为两种： 1） 端口转发 2） 域名+端口转发

### 2.获取AccessKey 跟UUID
注意：1、转发端口跟源端口不用一一对应关系，即可以配置为转发端口80，源端口80，也 可配置转发端口88，源端口80。 2、域名仅做标识用，可以是真实业务域名，也可以是虚拟的域名，无需备案，无需 解析。 2.获取 AccessKey 跟 UUID Accesskey获取：控制台对应套餐可直接复制 UUID获取：联系技术人员。

### 2.集成注意事项
二．集成接入 1.集成接入流程 调用2个必须的接口即可。如下，Dest_port为业务端口，Domain为业务关联域名。 1）调用init接口初始化，传入参数accesskey、UUID（两个参数必填，必须调用）。 客户端启动后尽快初始化，且初始化一次就好。 2）调用getServerIPAndPort接口获取本地代理IP以及端口（必须调用）。 仅配置端口转发：getServerIPAndPort（"","Dest_Port"）; 配置域名+端口转发：getServerIPAndPort（"Domain","Dest_Port"）; 3）调用接口getClientIP获取客户端真实IP（根据业务选择是否调用，非必须）。 通过HTTP协议中请求头X-Forwarded-For或者TCP中封装到业务数据回源。传递 IP的http的请求头可根据自身业务自定义，SDK也支持自动获取客户端IP，具体可见 《SDK自动获取真实IP.pdf》 4）和本地代理建立链接，发送请求。 2.集成注意事项 1） 安卓、IOS、PC端，不论http、tcp、websocket每次发起请求、断线重连以及 ios在锁屏恢恢复程序 都要重新调用getServerIPAndPort，不可以缓存之前的返回结 果。因为系统可能会关闭本地代理端口，没有重新调用接口直接建联将建联失败，导致业务 异常。 2）向本地代理发起HTTP请求时，需要设置请求头中的host为真实的业务域名，（业务 源服务器如果没有做域名映射绑定，一般可以不用设置）。

### 三.各平台接入示例
3）SDK不支持证书校验，https的请求需要取消证书校验。客户端在校验证书的时候会校 验证书关联的域名，接入SDK后请求变成了https://127.0.0.1:1234/这种形式，证书校验 会出错，取消证书校验不影响SSL加密。 4）SDK端提供 armeabi，armeabi-v7a，x86.这三个可以兼容所有安卓设备，有其 他第三方SDK需要保持库文件一致，否则可能会导致程序崩溃。 5）支持封禁模拟器，默认为允许，有需求联系技术配置或者登陆控制台配置精准访问控制 （精准访问控制仅支持20190808以上的SDK版本）。 6）ios我们提供了.a和framework，集成其中之一即可。 7）心跳机制：心跳机制要通过业务层面做判断，接入sdk后，业务数据走的是TCP转发， 单纯看网络连通性并不准确，实际可能跟sdk、sdk节点网络正常，但是源响应异常的情况 下是无法通过网络连通来判断。 8）客户端的网络处理需更健壮，在网络层异常时（异常断开断开或者超时），不能直接掉 线或者异常闪退，应尽快重连重试，尽量不去提醒用户，避免用户网络不稳定时频繁提示将 影响用户体验。 9）SDK节点较多且会不定期变动，建议关闭源安全策略。 10）如果Android项目做了java代码混淆，请确保不要混淆SDK的jar包，否则应用启 动时会异常。项目混淆配置（若设置了代码混淆）里加上： -keep class com.cf.msc.sdk.**{*;} 三.各平台接入示例 以下示例介绍接入SDK必须的两个接口，完整调用可以看完整代码示例 1.Android 运行环境:Android 4.1及以上系统版本 将Android SDK引入到工程中 Android 接入流程接口示例 ① 初始化SDK（将获取到的accesskey跟uuid传入接口）： int res = AppVest.init("$accesskey", " $uuid"); if (res == -1) { /*初始化失败*/ Log.w("MainActivity", "appvest init failed"); return; } ② 获取安全代理的IP和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参 数传空字符串即可） SecurityConnection conn = AppVest.getServerIPAndPort("www.your-domian.com", 80); if (conn.getServerPort() == -1) { /* 获取安全代理IP和端口失败 */ return; } ③ 通②中的IP和端口建立连接，发送接收业务数据 connect(conn.getServerIP(), conn.getServerPort()); 2.IOS 运行环境：iOS 8.0及以上系统版本。 1）将IOS SDK加到应用工程。IOS SDK提供framework和.a 两个版本，选择其其中一 个即可 使用XCode打开应用工程，将 appvest_framework或者libappvest.a添加到工程中。 由 于我们的SDK依赖于libz，需要将这个库也添加进来。 2）IOS SDK接入流程接口示例 ① 初始化SDK （将获取到的accesskey跟uuid传入接口） AppVest *appvest = [[AppVest alloc] init]; int rc = [appvest init: @"$accesskey" uuid: @" $uuid"]; if (rc != 0) { return; /* 初始化失败 */ } ② 获取安全代理的IP和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参 数传空字符串即可） security_connect_t conn; int rc = [apvest getServerIPAndPort: &conn, host:@"www.your-domaim.com", port:80]; if (rc != 0) { return; /* 获取安全代理IP和端口失败 */ } ③ 通②中的IP和端口建立连接，发送接收业务数据 connect(conn.ip, conn.port); 3.Windows SDK 运行环境：XP以及XP以上的操作系统。 ① 初始化（将获取到的accesskey跟uuid传入接口） int rc = init("$accesskey", "$uuid"); if (rc != 0) { printf("初始化失败！\n"); return -1; ② 获取安全代理的IP和端口（这里以对接配置为七层转发为例，如为四层转发则第一个参 数传空字符串即可） security_connection_t conn; int rc = getServerIPAndPort(&conn, "www.your-domain.com", 80); if (rc != 0) { return -1; } ③ 通②中的IP和端口建立连接，发送接收业务数据。 sockaddr_in serAddr; serAddr.sin_family = AF_INET; serAddr.sin_port = htons(conn.port); /* conn.port为安全代理端口 */ serAddr.sin_addr.S_un.S_addr = inet_addr(conn.ip); /* conn.ip为安全代理IP */

### 四．集成验收
if (connect(sockfd, (sockaddr *)&serAddr, sizeof(serAddr)) == SOCKET_ERROR) { printf("connect error !"); closesocket(sockfd); WSACleanup(); return -1; } char *buffer = "GET / HTTP/1.1\r\n" "Connection: close\r\n" "Host: www.your-domian.com\r\n\r\n"; rc = send(sockfd, buffer, strlen(buffer), 0); if (rc == -1) { printf("send data failed\n"); WSACleanup(); return -1; } 四．集成验收 1、客户端抓包分析，源IP是否暴露。（需要一个可共享热点网络的电脑，安装抓包软件， 如wireshark）。将PC的热点共享出来（wifi热点软件或者系统自带热点功能），手机连热 点网络，打开抓包软件，再开启软件，将所有业务测试几遍，看是否能过抓到业务源IP。 复核有无其他域名解析到源IP的情况，如有建议业务隔离。 2、获取真实IP，业务上确认下是否正常获取到用户真实IP，获取失败可能得到的是高防节 点IP，可提供IP同技术确认。 3、业务上线前测试，建议上线前多做测试，可灰度测试2~3天，再进行全局更新。

---END DOCUMENT---

Extract industry terms. Return ONLY valid JSON per the schema.