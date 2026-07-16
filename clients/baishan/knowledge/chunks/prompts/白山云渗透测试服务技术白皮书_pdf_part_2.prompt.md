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

Document: 白山云渗透测试服务技术白皮书.pdf (part 2/2)

---BEGIN DOCUMENT CHUNK---
贵州白山云科技股份有限公司 APP类渗透测试用例库示例： 五 相关工具 . 本章节列出部分常见的渗透测试工具，但并不能完整包括真实环境下全部渗透测试工具。 信息收集工具 5.1 信息收集工具 工具名称 官方地址 Nessus http://www.tenable.com/ Nmap http://nmap.org/ httprecon http://www.computec.ch/projekte/httprecon/ nikto http://cirt.net/nikto2 AWVS https://www.acunetix.com/vulnerability-scanner/download NC http://joncraton.org/files/nc111nt.zip Sqlmap http://sqlmap.org/ 溢出及口令破解工具 5.2 溢出及口令破解工具 -15-

# 六.服务输出
贵州白山云科技股份有限公司 工具名称 官方地址 Metasploit http://www.metasploit.com/ PowerSploit https://github.com/mattifestation/PowerSploit Hydra http://freeworld.thc.org/thc-hydra/ JohntheRipper http://www.openwall.com/john/ mimikatz http://blog.gentilkiwi.com/mimikatz 漏洞挖掘工具 5.3 WEB WEB漏洞挖掘工具 工具名称 官方地址 BurpSuite http://portswigger.net/burp/ OWASP ZAP https://github.com/zaproxy/zaproxy/wiki/Downloads Fiddler http://www.fiddler2.com/fiddler2/ Perl http://www.perl.org/ 白山云 Web扫描器 白山云自研 OWASP 标准 web 扫描器 六 服务输出 . 通过对服务结果综合分析，统一输出《安全渗透测试报告》。内容包括安全渗透测试的测试目 标、测试依据、测试结论、测试计划、漏洞名称、漏洞描述、漏洞危害、漏洞简述、测试过程、修 复建议及整体安全建议等。 -16-

---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.