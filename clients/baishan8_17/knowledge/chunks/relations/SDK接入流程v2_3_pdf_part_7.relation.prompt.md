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

Document: SDK接入流程v2.3.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 集成验收 — [concept] 系统集成后的验收测试环节
  - 热点共享 — [concept] 将电脑网络共享为WiFi热点的功能
  - 灰度测试 — [concept] 小范围试运行的测试方式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源IP — [concept] 源站的 IP 地址
  - 高防 — [jargon] 高防IP或高防服务

---BEGIN DOCUMENT---
## 四．集成验收
1、客户端抓包分析，源 IP 是否暴露。（需要一个可共享热点网络的电脑，安装抓包软件，如 wireshark）。将 PC 的热点共享出来（wifi 热点软件或者系统自带热点功能），手机连热点网络，打开抓包软件，再开启软件，将所有业务测试几遍，看是否能过抓到业务源 IP。复核有无其他域名解析到源 IP 的情况，如有建议业务隔离。
2、获取真实 IP，业务上确认下是否正常获取到用户真实 IP，获取失败可能得到的是高防节点 IP，可提供 IP 同技术确认。
3、业务上线前测试，建议上线前多做测试，可灰度测试2\~3 天，再进行全局更新。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.