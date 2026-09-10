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

Document: Web安全加速解决方案.pdf (part 2/4)

---BEGIN DOCUMENT CHUNK---
• 2021年，荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 2019年起，连续6年获得工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续4年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
Web安全加速产品篇

## Web安全加速整体介绍
产品介绍：专注保护网站/APP/API等Web业务免遭Web攻击、漏洞利用、系统入侵、篡改、后门和DDoS攻击等威胁的安全防护产品。通过将流量引至边缘节点进行威胁检测和处置以保障源站的安全性和可用性。
计费关键指标：域名数量、边缘节点带宽、非标需求

## 功能：
u 漏洞入侵防护：基于语义分析、规则和机器学习三大引擎，检测和处置针对Web系统脆弱性的入侵行为
Web蜜网：作为一种欺骗防御技术，诱捕攻击者攻击手段和新型攻击手法，获取入侵蜜网的攻击者的威胁特征，助力精准溯源及优化防御规则
u WebShell检测：基于双向流量检测引擎，精确识别WebShell
u CC攻击防护：基于CC智能引擎，配合基线学习和访客鉴权，提供灵活可配置的精准访问控制策略，有效缓解CC攻击；支持安全专家协作
u DDoS攻击防护：基于自研ADS系统，全力清洗DDoS攻击
u 内容安全：过滤和替换应用系统中的敏感信息，支持定制专属敏感词库，避免因敏感信息导致业务系统被关停的风险

## 场景：
u 网页基础防护：基于AI引擎+语义分析引擎+智能规则多引擎驱动，支持定向威胁诱捕，有效治理漏洞入侵、数据泄漏、CC攻击等安全风险（可结合CDN做安全加速）
u 流量攻击治理：为Web、APP等业务提供DDoS攻击等治理服务，爬虫流量管理，保障业务稳定可用（可结合态势感知做爬虫管理）
u 网页内容安全：避免重点时期因黑客入侵导致网页内容被恶意篡改的风险，过滤和替换网页敏感信息，全面提升内容安全性

## 价值：
u合规、一体化的安全建设：有效解决漏洞、攻击、泄漏等各类安全问题，满足等保测评等合规要求；
u全力防御，成本可控：DDoS攻击不计流量全力防护，成本可控；
及时、无感知漏洞响应：专业安全团队7\*24小时持续监测并响应，0day漏洞快速修复，用户无感知 白山云科技BAISHANCLOUD
漏洞攻击防护
Webshell
• 全面防护：SQL注入、XSS攻击、恶意扫描等各种攻击• 灵活处置：支持观察、拦截、封禁多种模式• 一键调整检测力度，应对不同业务场景• 涵盖CVE、OWASP、CNVD、0day等各种漏洞
• 智能算法模型• 私有Webshell特征库• 支持双向流量Webshell检测• 高风险攻击诱捕技术，防护未知威胁• 新型攻击分析和针对性防护• 多种部署模式支持

## 内容防盗链
• 保护网站资源不被盗用
• 支持IP、Referer、UA等多种黑白名单策略

## 区域屏蔽
• 根据特定业务需求，允许或禁止指定区域的用户访问
• 支持国家、国内各省市等维度

## 源站保护
• 限制回源请求数，降低源站压力
• 隐藏源站地址，防止绕过攻击

## CC防护
• 支持人机验证模式
• 支持不同防护力度级别，适配多种场景

## IP行为分析
• 大数据机器学习+千站千面
• 智能分析用户行为，针对性防护

## 访客鉴权
• 支持定制时间戳防盗链
• 支持域名路径维度的鉴权开关

## Bot行为管理
• 私有威胁情报库，区分正常Bot和恶意Bot流量
• 智能分析引擎，识别低频爬虫

## 网站快照
• 通过网站快照保障内容安全，实现内容防篡改和源站永久在线
• 支持分区域开启快照访问，区域细化到国家、省市粒度
• 支持分时间开启快照访问，适应不同时段实际需求
• 支持定时更新、全站5层内容抓取，保障快照可用性

## 内容替换
• 检测和替换敏感信息、反动言论和淫秽内容
• 支持定期专人维护更新的默认词库
• 支持定制专属词库及混合模式检测
01
防护能力
02
防护资源
03
防护类型
04
防护承诺
自研ADS清洗技术，联动运营商级防护策略，实现单节点抗DDoS能力不低于800G
高防清洗节点包含电信、联通、移动三大运营商以及BGP资源和海外资源，覆盖全球
支持四层、七层DDoS防护，可防护类型包括各类洪水攻击、反射类攻击、连接耗尽等
承诺提供全力不计量防护，不按攻击量级额外收费，客户不会产生额外升级成本

## 内容缓存加速
• 通过静态文件在边缘节点缓存以提高网站访问速度
• 支持文件预取、推送刷新等缓存管理功能
• 支持按文件类型缓存、共用缓存、去参数缓存等多种高级缓存策略配置

## IPv6升级
• 支持IPv4/IPv6双栈接入流量加速和防护，同时支持双栈回源
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.