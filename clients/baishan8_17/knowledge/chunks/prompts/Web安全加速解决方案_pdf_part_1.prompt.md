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

Document: Web安全加速解决方案.pdf (part 1/4)

---BEGIN DOCUMENT CHUNK---
## 白山云盾Web安全加速
全球互联|迅捷响应|安全可靠|敏捷创新
2024年12月
目录 TENTS 
白山云概况 
Web安全加速产品篇 
Web安全加速实践篇 
Web安全加速案例篇
白山云概况

## 关于白山云
白山云成立于2015年，作为创新的独立边缘云服务提供商，员工人数500+，技术人员占比65.8%，全球提供14地办公：贵阳(总部)、北京、厦门、上海、深圳、广州、成都、香港、迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡。
白山边缘云平台依托全球异构资源调度、全球高性能网络、边缘云原生技术和边缘安全技术四大核心技术，构建全球网络、安全、算力三位一体的边缘云平台。为企业提供全球网络基础设施服务、边缘算网一体化服务、内容和应用分发服务、网络安全服务、数字化转型API治理与安全服务。
目前，我们已建立了遍布全球的边缘网络，超过1700个边缘节点，储备带宽80T+，海外防御能力4.5T+，遍布海内外城市300+，每日处理全球请求数6000亿+，已覆盖政府以及能源、交通、金融、制造、医疗、地产、互联网、电商、游戏等众多行业，为1000+家企业客户提供安全可靠的高性能服务。

## 全球布局的分支与员工
500+
复合型创新人才
65.8%
技术人员占比

## 14地办公
贵阳（总部）、北京、厦门、上海、淮南、深圳、广州、香港
迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡

## 白山云八年历程
2015-2018
初创期CDN切入构建基础网络资源
抓住移动互联网及短视频行业红利切入头部 KA客户
• 通过CDN形成云资源的全国性布局
• 持续技术创新领跑行业
年收入突破 10亿元

## 2019-2022
发力安全，布局IoT产品矩阵化布局
云资源全球化扩张，重点覆盖东南亚
全资收购云盾安全，形成完整安全产品线
国家能源等IoT领域落地，形成完善垂直行业解决方案
年收入突破 20亿元

## 2023-2026
边缘云安全战略全面升级
• 一体化智能云安全平台正式发布
云资源全球化布局，拓展南美、中东、非洲、俄罗斯形成完整的全球化覆盖
• 大型政企行业及战略行业客户销售规模化增长
• 深入行业，工业互联网等领域形成突破
• 年目标收入突破 40亿元
• 安全+算力 9亿元
800
450
800+
87
已提交专利申请
450+
已获得专利
计算机软件
著作权
• 2017年，被认定为国家高新技术企业
• 2023年，入选国家知识产权优势企业
• 2024年，入选“民营企业发明专利500家”名单

## 参与行业机构、协会工作
亚洲视频行业协会
公共大数据国家重点实验室

## 推动行业标准制定
• 信通院-《边缘云Serverless容器平台技术能力要求》 | 《边缘函数应用场景与业务需求》 |《可信开源合规能力要求》 | 《专有云综合能力技术要求 》
• 中国通信标准化协会 -《算网融合产业运营管理体系研究报告》｜《SD-WAN 2.0技术与产业发展》
信通院、中国通信标准化协会-《SASE技术与应用场景白皮书》
• 中国产业互联网发展联盟-《零信任实战白皮书》 | 《零信任系统接口应用白皮书》 | 《零信任系统技术规范》 | 《零信任系统接口技术要求》
《零信任系统服务接口规范用户认证接口》

## 合规资质
• 国家信息安全等级保护三级认证
• CS2 信息系统建设和服务能力评估体系
• ISO 27001 信息安全管理体系认证
• ISO 27017云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证
• ISO 14001 环境管理体系认证
• 华为、麒麟软件、南大通用数据库、人大金仓、达梦数据、openEuler等兼容性认证

## 屡获权威认证
• 2024年，再度上榜 “中国互联网综合实力前百家企业”
• 入选 Gartner 《2024边缘分发平台市场指南》
• IDC 《中国边缘云市场跟踪研究，2023H2》显示，白山云市场占有率位居中国边缘公有云市场独立边缘云服务商第2
• IDC 《中国安全访问服务边缘（SASE）技术评估，2024》显示，白山云SASE在所有维度均超行业平均水平，其中网络、场景化、服务支撑能力获满分
• 2023，第四届 贵州省省长质量奖 提名奖
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.