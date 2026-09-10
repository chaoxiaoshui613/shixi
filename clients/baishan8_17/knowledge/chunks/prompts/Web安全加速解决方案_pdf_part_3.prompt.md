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

Document: Web安全加速解决方案.pdf (part 3/4)

---BEGIN DOCUMENT CHUNK---
• 支持IPv6授权体系和IPv6天窗改造，实现全面IPv6升级

## 多协议支持
支持HTTP、HTTPS、WebSocket等多种协议，其中HTTPS支持HTSP、OCSP机制，支持TLS多版本兼容和SNI回源能力

## 非标端口支持
除了默认的80、443、8080、8443以及平台预留端口外，可以根据客户业务需求支持其它非标端口

## 回源优化
• 支持轮询、IP哈希、COOKIE粘住等多种回源策略
• 支持回源长连接，减轻高并发请求回源压力
• 支持回源健康检查，根据监控策略自动屏蔽异常源站

## 页面智能优化
• 支持Gzip压缩和页面智能优化，减少传输内容，提高网页访问速度
• 支持WebP自适应，缩小图片大小，提高图片渲染速度
• 支持错误状态码优化，响应定制友好页面，提升用户体验
汇聚白山顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可，包括：两会、国庆、HW、重大活动、安全运营等。
售后服务
产品托管
渗透测试
X重保护航
应急响应
责任共担、联合运营
Web安全加速实践篇

## 场景1：保护并加速网站/Web应用程序
表格：场景 在线电商 门户网站 小程序 H5
《国民经济和社会发展第十三个五年规划纲要》(2016-2020年)《推进互联网协议第六版(IPv6)规模部署行动计划》
表格1：
列包括：场景、在线电商、门户网站、小程序、H5。

## 场景2：顺应政策及市场趋势，零改动升级IPv6
• IPv4/IPv6双栈
实现同应用同时服务IPv4和IPv6用户，平稳过渡IPv4和IPv6共存的时期
• 落实政策指标
集安全、加速、高可用于一体，满足各项政策验证指标
• “天窗”深度改造 全面改造“天窗”问题，根据网页灵活定制改造方案，实现源站零改动

## “没有网络安全就没有国家安全”
由于日趋复杂的国家安全形势和网络空间主权斗争，各政府、企事业单位的网站及核心业务信息系统在一些重要活动期间往往面临更严峻的网络安全挑战。
解决方案：

## 纵深防御
DDoS不计量兜底防护
云WAF+0Day漏洞应急响应解决漏洞攻击
Bot管理、网页快照实现防爬防篡改

## 可用性监控
业务可用性监控+可视化推演大屏

## 立体灾备
全方位监控实现故障快速切换
智能回源策略保障源站可用性
智能备源功能实现源站永久在线

## 专家服务
专业安全专家和服务团队在线值守+驻场服务+应急响应
实践场景：
护网行动
重保（两会/阅兵/建党“100周年”）
最佳实践：
中华人民共和国中央人民政府www.gov.cn
中华人民共和国公安部
Web安全加速案例篇

## 典型案例1：中国政府网
白山基于全球1700+节点、80T储备带宽，通过自身技术力量和专属的专家团队为中国政府网构建纵深安全加速动态保障体系，为两会重点保驾护航。在会前、会中、会后三个阶段做了充足的准备预案。两会期间全国用户访问体验优秀、0次事故、流量突发时服务平稳。
相关产品：WAF、DDoS防护、全站加速、智能路由、DNS防护、智能备源、7\*24小时专家服务、运营可视化
关键实施成果
安全事故
0次
相比未加速性能提升
200%
源站减压
87%
持续在线的高可用服务
99.9%
中华人民共和国中央人民政府www.gov.cn
简繁EN注册登录
国务院
总理
新闻
政策
互动
服务
数据
国情
国家政务服务平台
习近平将出席二十国集团领导人第十六次峰会
国家主席习近平将在北京以视频方式出席10月30日至31日举行的二十国集团领导人第十六次峰会并发表重要讲话
第16届东亚峰会16th East Asia Summit
银联商务是国内领先的支付机构，累计服务包括大中型、知名企业在内的各类商户数量超过1,800万家，累计铺设终端超过2,900万台，实体服务网络覆盖中国大陆所有地级以上城市及港澳地区，并拓展至96%的县域，横跨零售批发、生活服务、金融地产、文旅教育、交通出行、医疗健康、政务公缴等多个行业。
2021年4月，白山基于自身充足的高防资源储备、优秀的调度算法、高效的回源优化以及定制平台级异构方案连续第四年中标了银联商务总公司互联网DDOS云防护综合接入服务采购项目。
相关产品：WAF、DDoS防护、全站加速、回源优化、定制化监控系统、平台级异构方案

## 关键实施成果
独享资源套餐
12组
涉及域名
500+
非标端口转发
450+
日均处理请求
1.3亿次
首页
新闻
产品
解决方案
关于我们
000 
01010
数据安全管理给敏感数据多上一把锁，对信息安全多上一份心
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.