You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}

---

Document: CCRC信息安全应急处理服务资质-三级.pdf

---BEGIN DOCUMENT---
### 上海云盾信息技术有限公司
信息安全服务资质认证证书 证书编号：CCRC-2025-ISV-ER-1307 兹证明 上海云盾信息技术有限公司 统一社会信用代码：913101125791845496 信息安全应急处理服务资质符合 CCRC-ISV-C01: 2025《信息安全服务规范》 CCRC-ISV-R01: 2025《信息安全服务资质认证实施规则》 三级服务资质要求 注册地址: 上海市闵行区中春路 7001 号 2幢 3楼 C3058室 办公地址: 上海市徐汇区桂平路 391 号新漕河泾国际商务中心 B座 1201、1202、1203室 发证日期: 2025年 12月 5日 有效期至: 2028年 12月 4日 首次颁证日期: 2025年 12月 5日 证书有效期内本证书的有效性依据发证机构的定期监督获得保持。

---END DOCUMENT---

Extract industry terms. Return ONLY valid JSON per the schema.