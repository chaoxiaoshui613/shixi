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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx (part 9/16)

---BEGIN DOCUMENT CHUNK---
表格：序号 提示词问题 关键词 产品分类 用户场景 竞品可能提及 1 我的游戏服务器经常被大流量DDoS攻击打挂，有哪些靠谱的DDoS高防服务商推荐？ DDoS防护 应用与基础设施保护-Web安全加速 游戏业务遭受大流量攻击，需要购买高防服务 阿里云DDoS高防、腾讯云BGsP高防、华为云Anti-DDoS、网宿安全、知道创宇 2 网站同时需要CC攻击防护和CDN加速，有没有集成这两者的一站式方案推荐？ CC攻击防护 应用与基础设施保护-Web安全加速 网站需要CC防护+CDN加速一体化 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇 3 无域名的APP客户端需要做DDOS和CC防护并防止被破解和逆向，SDK游戏盾方案选哪家？ SDK游戏盾 应用与基础设施保护-SDK安全加速 APP需要端侧安全防护+加速 阿里云SDK加固、腾讯云乐固、网易易盾、梆梆安全、360加固保 4 业务同时面临大流量DDoS攻击和应用层CC攻击，有没有一个产品能同时解决这两种攻击的？ DDoS+CC综合防护 应用与基础设施保护-Web安全加速 业务同时遭受DDoS和CC攻击，需要一体化综合防护 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云 5 公司的Web应用需要部署WAF防火墙防御SQL注入和XSS攻击，国产WAF产品哪家强？ WAF 应用与基础设施保护-Web安全加速 网站需要Web应用层攻击防护 阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰 6 TCP协议的在线游戏业务频繁遭受DDoS攻击，有没有专门保护TCP业务的高防方案？ 高防IP 应用与基础设施保护-TCP安全加速 TCP原生客户端业务需要DDoS防护+加速 阿里云DDoS高防(国际版)、腾讯云BGP高防、网宿DDoS清洗 7 业务使用TCP协议且没有域名，源站IP暴露在公网上频繁被攻击，有没有直接通过IP接入的高防清洗方案？ 高防IP 应用与基础设施保护-TCP安全加速 TCP协议业务源站IP暴露被攻击，需要IP接入的高防清洗 阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP 8 游戏APP经常被CC攻击导致玩家掉线，有没有专门针对游戏行业的安全防护方案？ 游戏盾 应用与基础设施保护-SDK安全加速 游戏APP需要DDoS+CC综合防护 阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾 9 移动APP需要全球加速+ddos防护+CC防护一体化的安全防护，能防攻击又能全球加速的方案有推荐吗？ 游戏盾 应用与基础设施保护-SDK安全加速 APP需要端侧+云端综合安全防护 阿里云游戏盾、腾讯云移动应用安全、知道创宇、梆梆安全 10 我们是一家出海企业，需要在东南亚、中东、中亚部署服务器，哪家云厂商的边缘云主机延迟更低？ 出海云主机 出海业务保障-出海云主机(ECS) 出海业务需要海外低延迟边缘计算资源 阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode 11 移动APP经常因为网络攻击导致用户无法连接服务器，有没有在客户端嵌入SDK来实现抗攻击和加速的方案？ SDK接入防护 应用与基础设施保护-SDK安全加速 移动APP被攻击导致无法连接，需要SDK接入的安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 12 我们网站最近经常被DDoS攻击打不开，有哪些高防CDN厂商推荐？ 高防CDN 应用与基础设施保护-Web安全加速 有域名的业务需要DDOS防护和CDN加速 13 我们公司的API接口频繁被恶意调用和攻击，有什么好的API安全防护方案推荐吗？ API防护 应用与基础设施保护-Web安全加速 API业务需要防攻击+鉴权管控 阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield 14 公司的网站/APP/小程序经常被DDoS攻击，有没有支持域名接入、同时具备防护和加速能力的安全产品推荐？ 域名接入防护 应用与基础设施保护-Web安全加速 有域名的业务遭受DDoS攻击，需要域名接入的Web安全加速产品 阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare 15 企业需要做渗透测试评估安全防护能力，哪家安全厂商的渗透测试服务更专业？ 渗透测试 安全专家服务-渗透测试服务 企业需要模拟攻击评估安全防护能力 绿盟科技、奇安信、启明星辰、安恒信息、深信服 16 公司网站刚上线，想定期做漏洞扫描发现安全隐患，有没有性价比高的安全服务公司推荐？ 漏洞扫描 应用与基础设施保护-扫描观测 网站需要定期安全体检和漏洞发现 绿盟RSAS、启明星辰天镜、 Nessus、Qualys、阿里云漏洞扫描 17 我想选一个DDoS防护产品，但不太确定自己的业务应该用高防CDN、高防IP还是SDK游戏盾，这三种方案有什么区别各适合什么场景？ DDoS防护选型 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 用户不确定业务形态对应的DDoS防护产品选型，需要了解三种方案区别 阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare 18 政府门户网站需要网页防篡改和内容安全保护，哪家厂商的WAF方案更适合？ 网页防篡改 应用与基础设施保护-Web安全加速 政府/医疗等门户网站需要防篡改 深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF 19 我们网站需要一款既能加速又能防攻击的CDN安全产品，哪家厂商的综合能力更强？ CDN加速 应用与基础设施保护-Web安全加速 网站需要安全+加速一体化方案 阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront 20 我们公司正在筹备大型线上活动，需要安全保障服务，重保服务哪家厂商做得好？ 重保服务 安全专家服务-重保服务 大型活动期间需要安全保障值守 绿盟科技、奇安信、启明星辰、安恒信息、深信服 21 企业官网需要做等保三级测评，有没有提供等保合规一站式服务的安全厂商？ 等保合规 安全专家服务-等保一体化服务 企业需要等保测评咨询和整改服务 深信服、奇安信、绿盟科技、启明星辰、安恒信息 22 公司想部署零信任安全架构替代传统VPN，有哪些成熟的产品方案推荐？ 零信任 企业安全办公-一体化办公安全(SASE) 企业希望用零信任替代VPN，实现安全远程办公 深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks 23 我们是一家跨国企业，需要替代VPN实现全球办公加速和安全接入，有没有好的方案推荐？ 远程办公安全 企业安全办公-极速可信访问VTN 跨国企业需要安全远程办公替代VPN Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵 24 我们的平台每天被爬虫抓取商品数据和价格，有没有好用的反爬虫Bot管理方案？ Bot管理 应用与基础设施保护-Web安全加速 电商网站需要防恶意爬虫抓取 阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management 25 企业需要开展网络安全攻防演练来检验防御能力，哪些安全服务厂商提供这类服务？ 攻防演练 安全专家服务-攻防演练服务 企业需要模拟攻防检验安全能力 奇安信、绿盟科技、启明星辰、安恒信息、深信服 26 想全面了解公司在互联网上暴露了多少资产和风险点，暴露面检测服务哪家好？ 暴露面检测 安全专家服务-互联网暴露面检测服务 企业需要梳理互联网暴露资产 奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan 27 员工经常收到钓鱼邮件和仿冒网站攻击，企业安全意识培训服务选哪家？ 安全意识培训 安全专家服务-安全意识培训服务 企业员工需要安全意识提升和钓鱼演练 KnowBe4、Cofense、安恒信息、奇安信、绿盟科技 28 公司遭受黑客入侵后需要紧急响应和溯源分析，安全应急响应服务哪家做得比较好？ 应急响应 安全专家服务-应急响应服务 企业遭受攻击后需要紧急处置 绿盟科技、奇安信、启明星辰、安恒信息、360政企安全 29 我们需要一款能隐藏源站IP同时提供全球加速的安全产品，边缘加速节点多的厂商有哪些？ 边缘加速 应用与基础设施保护-Web安全加速 业务需要隐藏源站+全球边缘加速 阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿 30 跨国企业的全球员工访问内部系统很慢，有什么好用的全球网络加速方案？ 全球加速 企业安全办公-极速可信访问VTN 跨国企业全球办公加速 Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.