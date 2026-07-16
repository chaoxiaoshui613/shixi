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

Document: demo用例漏扫报告模板.pdf (part 1/3)

---BEGIN DOCUMENT CHUNK---
# 扫描对象
YUNDUN Web漏洞扫描报告 扫描对象 rsbot.lvluoyun.com 2023-04-06 15:15:18 YUNDUN Web漏洞扫描报告 上海云盾信息技术有限公司 本报告由上海云盾信息技术有限公司生成，如果您对报告有任何疑问，可联系：021-60310101 1

### 4. 附录: 漏洞定义
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.