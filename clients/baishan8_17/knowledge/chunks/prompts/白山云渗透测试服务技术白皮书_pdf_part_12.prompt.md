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

Document: 白山云渗透测试服务技术白皮书.pdf (part 12/12)

---BEGIN DOCUMENT CHUNK---
工具名称为NC；官方地址为http://joncraton.org/files/nc111nt.zip。
工具名称为Sqlmap；官方地址为http://sqlmap.org/。

## 5.2 溢出及口令破解工具
溢出及口令破解工具
贵州白山云科技股份有限公司
表格：工具名称 官方地址 Metasploit http://www.metasploit.com/ PowerSploit https://github.com/mattifestation/PowerSploit Hydra http://freeworld.thc.org/thc-hydra/ John the Ripper http://www.openwall.com/john/ mimikatz http://blog.gentilkiwi.com/mimikatz
表格1：
列包括：工具名称、官方地址。
工具名称为Metasploit；官方地址为http://www.metasploit.com/。
工具名称为PowerSploit；官方地址为https://github.com/mattifestation/PowerSploit。
工具名称为Hydra；官方地址为http://freeworld.thc.org/thc-hydra/。
工具名称为John the Ripper；官方地址为http://www.openwall.com/john/。
工具名称为mimikatz；官方地址为http://blog.gentilkiwi.com/mimikatz。

## 5.3 WEB 漏洞挖掘工具
表格：工具名称 官方地址 BurpSuite http://portswigger.net/burp/ OWASP ZAP https://github.com/zaproxy/zaproxy/wiki/Downloads Fiddler http://www.fiddler2.com/fiddler2/ Perl http://www.perl.org/ 白山云 Web 扫描器 白山云自研OWASP 标准web 扫描器
表格1：
列包括：工具名称、官方地址。
工具名称为BurpSuite；官方地址为http://portswigger.net/burp/。
工具名称为OWASP ZAP；官方地址为https://github.com/zaproxy/zaproxy/wiki/Downloads。
工具名称为Fiddler；官方地址为http://www.fiddler2.com/fiddler2/。
工具名称为Perl；官方地址为http://www.perl.org/。
工具名称为白山云 Web 扫描器；官方地址为白山云自研OWASP 标准web 扫描器。

## 六.服务输出
通过对服务结果综合分析，统一输出《安全渗透测试报告》。内容包括安全渗透测试的测试目标、测试依据、测试结论、测试计划、漏洞名称、漏洞描述、漏洞危害、漏洞简述、测试过程、修复建议及整体安全建议等。

---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.