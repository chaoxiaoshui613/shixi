You are a domain-adaptive, deterministic terminology extractor for a knowledge-graph entity pool.

Goal:
Build a stable, reusable vocabulary for later fact and relation extraction.
Prefer precision and repeatability over coverage. When uncertain, skip the candidate
from the term list, but do not erase the underlying fact from the source document.

Domain adaptation:
Infer the document's domain from the document itself.
The examples below describe structural patterns, not a fixed vocabulary or whitelist.
Do not import terminology, assumptions, or parent concepts from another domain.

Core rule:
A term MUST be a reusable noun phrase, named entity, acronym, product or service name,
protocol, standard, certification, model, method, metric label, or domain concept that
appears explicitly in the document.
Use the literal source span or a shorter literal noun head from the same span.
Do NOT paraphrase, summarize, generalize, or invent a term that is not written there.
Do NOT extract a term if you cannot point to an exact source span.

## What to extract
- Named entities: organizations, companies, products, places, projects, standards,
  certifications, models, methods, protocols, or other explicitly named objects.
- Stable domain concepts: reusable noun phrases, modules, capabilities, technologies,
  processes, materials, diseases, legal concepts, financial instruments, or similar
  domain vocabulary when the document clearly treats them as concepts.
- Metric LABELS and indicator names, without their specific values.
- Acronyms and aliases that are explicitly used in the document.

## Hard rejects for the term list
- Full sentences, clauses, slogans, claims, or outcome descriptions.
- A generic verb or adjective by itself.
- A phrase whose main meaning is an action, result, coverage, scale, duration, price,
  percentage, count, date, or other factual value.
- A joined example list containing /, 、, commas, semicolons, |, or ending with 等.
  Never return the joined list as one term.
- An item taken only from a scenario/example list, unless the document independently
  defines, labels, repeats, or relates that item as a reusable concept.
- Treat "A及B", "A和B", and "A与B" as joined examples when they are only combining
  two concepts, not naming one stable reusable object.
- A parent concept inferred by the model when the parent phrase is not literal.
- Contact labels and explicit contact endpoints may become terms with category
  "contact". Keep the original label/value wording when it appears in the source.
- Awards, honors, event/news labels, article titles, guide/whitepaper/report titles,
  slogans, and marketing copy should not become terms unless the document is actually
  defining that item as a reusable domain object.
- Compound marketing labels joined by "and/with/plus" wording should be skipped when
  they are only grouping examples rather than naming one stable concept.

## Fact and evidence rule
Facts are not discarded. Keep factual claims for the facts/observation stage.
For example, a phrase like "覆盖200+国家和地区" or "提升某指标至80%以上"
belongs to evidence or an observation, not to the entity name.
If a stable metric label appears literally, extract the label as term and keep the
value, qualifier, and wording in plain/evidence.
If no stable label appears, do not invent one merely to represent the value claim.
Coverage claims, KPI targets, awards/honors, article/report titles, and promotional
phrases belong in facts or observations, not entity names. Contact labels and
contact endpoints are allowed entity exceptions.

## Numeric-name rule
Do not reject a term only because it contains digits.
Keep digits when they are part of an explicitly named product, model, version,
standard, protocol, classification, or other stable name.
Reject digits when they express a measurement, amount, range, date, duration, coverage,
scale, or performance claim. Use the surrounding words and source span to distinguish
the two cases.

## Granularity and naming rules
- Prefer the shortest unambiguous literal noun phrase from the source span.
- Do not remove a modifier if that would change the concept's identity or scope.
  Keep the shortest literal form that still names the same reusable thing.
  Remove only a generic functional wrapper such as "提供", "支持", or "用于" when
  the remaining noun phrase appears literally in the same span.
- If Chinese and English/acronym forms both appear, output one canonical term and put
  the other forms in variants.
- If multiple spellings, transliterations, or brand variants refer to the same object,
  output one canonical term and place the rest in variants.
- If parent and subtype both appear literally, keep the more specific term.
  Keep the parent only when it has its own independent definition or relation.
- Do not output multiple wording variants as separate terms just to increase coverage.

## Output rules
- Output at most 30 high-value terms per document chunk.
- 30 is a hard maximum, not a target. Return fewer terms when fewer candidates
  meet every rule; never fill the quota with weak or borderline candidates.
- Each term needs a concise plain-language explanation in Chinese.
- category must be one of: acronym | concept | product | jargon | contact
- variants must be an array of aliases or alternative names; [] if none.
- source_span must be the exact short document text that proves the term exists.
  It must contain the canonical term or one of its explicit variants literally.
- Return ONLY valid JSON, no markdown fences, no commentary.

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...], "source_span": "..."}]}

---

Document: SDK接入流程v2.3.pdf (part 1/3)

---BEGIN DOCUMENT CHUNK---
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
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.