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

Document: 4层业务接入操作手册.docx

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 四层业务 — [concept] 通过IP加端口形式访问的业务类型，属于四层转发
  - 七层业务 — [concept] 通过域名或浏览器直接输入IP加端口访问的业务类型，属于七层转发
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - tcp套餐 — [product] 提供四层转发服务的套餐，包含节点分配和转发规则
  - cname值 — [concept] 用于解析高防IP的CNAME记录值，客户需在代码中调整
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 转发规则 — [concept] 四层业务中配置的转发规则，默认50条
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - 七层转发 — [concept] 基于OSI七层模型的转发方式
  - 四层转发 — [concept] 基于OSI四层模型的转发方式
  - .a — [concept] iOS静态库文件格式
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 源IP — [concept] 源站的 IP 地址
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
（文档开头）
一般的域名业务为七层转发，在web安全加速那边添加配置接入
而用户的实际业务是通过：ip+端口 这种形式访问的，属于四层业务
如： 1.1.1.1:80
**Q:所有ip+端口形式访问的都是四层业务吗？**
A：不是的，如果用户的ip+端口的访问形式是直接在浏览器中输入的，那么也是属于七层的，比如在浏览器中输入：[http://1.1.1.2:80/index.html](http://1.1.1.2:80/index.html) 这种，属于七层业务，且无法接入我司防护
只有在app内，api接口调用，或者软件内部，直接针对 ip+端口发起网络请求的业务，属于四层业务，比如在代码中：socket（1.1.1.2,80），这种业务可以接入，通过tcp安全加速来接入
**Q:什么样的四层业务客户可以接入我们？**
A:业务可以修改代码，本身具有一定的代码修改能力的客户才行，因为四层转发要修改软件内部代码
**Q:代码中如何修改？**
A:有两种方式：
• - 在代码中原本直接发起网络请求的地方，将原本对源ip+端口发起网络请求的代码，改成对 cname值 +端口发起网络请求
• - 先在代码中，通过代码将cname值解析出来高防ip，接着在原本发起网络请求的地方，对解析出来的高防ip+端口发起网络请求，此方法，要新增监听代码，来实时判断cname值解析的ip是否有变动
**Q:如何接入四层业务？**
A:
第一步，开通tcp套餐，分配节点，根据用户业务形态，分配海外或者国内节点，套餐默认转发规则为50条，扩容50条一组起步
第二步，添加转发规则
第三步，解析，每个tcp套餐都有一个cname值，将此cname值提供给客户，需要客户在代码中进行代码的调整
第四步，测试，我们能做的是测试节点到源端口是否通，通的即可，业务需要用户自行测试，可以通过日志来联调，排查用户转发是否正常
日志：tcp-access-xxxx-xx-xx
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.