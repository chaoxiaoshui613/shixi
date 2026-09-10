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

Document: 白山云零信任Access2.0.pdf (part 6/8)

---BEGIN DOCUMENT CHUNK---
对比项为安全；细分项为权限维度；VPN为网络维度，全部开放；Access为应用维度，按需最小化授权。
对比项为资源保护；细分项为需要暴露VPN资源；VPN为资源隐藏。
对比项为授权模式；细分项为静态一次性授权；VPN为基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等）。
对比项为可视化；细分项为简单可见性；VPN为用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见。
对比项为性能；细分项为多数据中心连接；VPN为绕路，云上不支持硬件部署；Access为直连，不绕路。
对比项为隧道分离；细分项为全隧道模式，访问互联网受限；VPN为按需进行隧道分拆，只有需要的流量才进入企业。
对比项为访问方式；细分项为客户端和服务直连，由网络运营商路由，涉及跨网；VPN为边缘就近访问，更智能、更轻量化、访问加速。
对比项为可靠性；细分项为负载受限，冗余性差；VPN为可用性高，性能更优，按需适配服务资源。
对比项为部署维护；细分项为配置部署；VPN为架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本；Access为不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低。
对比项为扩展性；细分项为变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。；VPN为快速扩展，增加连接器资源即可。
对比项为管理；细分项为不同安全服务不同专用管理界面；VPN为不同安全服务，统一管理界面。
对比项为安全维护；细分项为排错、监控漏洞、应用补丁、安装升级，上手成本高；VPN为内部应用漏洞免疫，按需更新服务，降低上手成本。
对比项为用户体验；细分项为易用性；VPN为简单易用，但需要手动维护访问资源、客户端等；Access为简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口。
对比项为延时；细分项为互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳；VPN为专网接入，低延时访问隧道分离，业务直连，访问体验好。
对比项为成本；细分项为财务支出；VPN为硬件购买，提前购买；Access为无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报。
对比项为人员成本；细分项为专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间。
表格2：
列包括：、白山云零信任、其他常见零信任。
第1列为网络能力；白山云零信任为借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接；其他常见零信任为通常无网络优化能力，难以保障偏远地区访问体验。
第1列为• 1000+全球边缘节点；白山云零信任为• 无边缘节点建设。
第1列为智能路由和和多协议层加速；白山云零信任为• 缺少网络层加速能力积累。
第1列为免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容；白山云零信任为网关部署复杂，维护升级成本高，动辄数月。
第1列为运维成本；白山云零信任为• 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供；其他常见零信任为·通常需要自行部署零信任节点，先期部署实施成本高；。
第1列为节点，白山云统一部署代维；；白山云零信任为• 客户承担节点维护和升级成本。
第1列为• 免节点维护和升级，白山云全网自动升级；白山云零信任为• 扩容成本高，通常需要升级甚至替换节点网关设备。
第1列为• 节点带宽秒级扩容。
第1列为安全兜底；白山云零信任为10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底；其他常见零信任为安全积累不足，同时需要考虑零信任产品自身安全风险。
第1列为• 连接器出向机制，可关闭所有入向端口，实现内网彻底隐身；白山云零信任为• 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险。
第1列为• 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全；白山云零信任为•历史安全能力积累未与现有零信任体系融合，能力割裂独立。
第1列为• 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动；白山云零信任为• 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风。
第1列为升级，无需担心零信任产品自身安全风险；白山云零信任为险；同时产品漏洞风险需要运维手动升级修复。
第1列为办公体验；白山云零信任为免客户端和客户端模式按需组合 • 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能；其他常见零信任为大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书。
第1列为打开浏览器的终端中便捷访问内部Web应用。
第1列为报价透明简单，按用户数+带宽收费，高性价比；白山云零信任为报价复杂昂贵，硬件设备+多套系统授权。
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.