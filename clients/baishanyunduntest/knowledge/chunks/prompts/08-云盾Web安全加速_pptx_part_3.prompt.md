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

Document: 08-云盾Web安全加速.pptx (part 3/3)

---BEGIN DOCUMENT CHUNK---
支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制

### **处置动作**
支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式

## **目录**
**YUNDUN简介** **Web安全加速** **资质荣誉与客户案例**

## **客户案例**
**互联网** **金融** **医疗** **教育** **企业** **政府** **通信** **上海申康医院发展中心** **中国国际进口博览会** **福建省公安厅** **四川省公安厅** **国家国防科技工业局**

---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.