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

Document: SDK接入流程v2.3.pdf [part 1]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 转发规则 — [concept] 四层业务中配置的转发规则，默认50条
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - AccessKey — [concept] 访问密钥，用于SDK初始化认证
  - UUID — [acronym] 通用唯一标识符，用于唯一标识设备或会话
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 域名+端口转发 — [concept] 转发规则配置方式之一，使用域名和端口组合
  - 互联网业务安全访问 — [concept] 控制台功能入口名称
  - 控制台 — [concept] 管理SDK配置的Web界面
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - WindowsSDK — [product] 面向Windows操作系统的软件开发工具包
  - 集成验收 — [concept] 系统集成后的验收测试环节
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 互联网 — [concept] 全球性的计算机网络系统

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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.