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

Document: Web安全加速技术白皮书 v2.0 20200423.docx (part 3/3)

---BEGIN DOCUMENT CHUNK---
(1) 添加域名。登录YUNDUN账号后，在Web安全加速的业务列表中选择“添加域名”。支持添加主域名、子域名和泛域名，不允许添加超过64位长度的域名。 (2) 设置回源。在控制台的回源配置中对源站进行设置，其中注意项目为： http 协议默认开 80、8080 端口，https 协议默认开 443、8443 端口，不可更改使用 除 80、8080 和 443、8443 端口指定协议外，其他允许使用的非标端口具有优先占用原则 回源到 IP 请填写服务器 IP 地址，回源到域名请填写对应域名（支持一条域名并且不能是源站域名本身） 使用HTTPS协议请上传 SSL&TLS 并开启 HTTPS，否则将影响站点正常访问 不支持端口：21, 22, 23, 25, 68, 135, 139, 445, 593, 873, 1068, 1111, 1434, 1871, 2121, 3208, 4331, 4334, 4444, 4510, 4557, 5152, 5153, 5154, 5554, 5800, 5900, 9995, 9996, 45050, 45060, 65432, 65050, 64150, 64151, 61081, 10050, 32767 (3) 等待审核。配置成功后，等待审核，在域名列表页面中可以查看到当前域名所使用的接入方式； (4) 审核通过后点击复制别名按钮，复制后转到该域名的DNS下修改解析记录，解析生效后，复制业务列表域名接入模式中CNAME旁边小图标； (5) 修改DNS解析记录。 DNSpod的DNS： 第一步，登陆自己域名的DNS账号，点击域名。 第二步.添加解析记录 例如：您要将www.test.com、test.com解析到红网卫士，只需删除www和@（@代表顶级域名test.com）的A记录，然后添加www和@的cname解析记录。（记录值为对应的红网卫士服务别名。） 新网DNS： 第一步，登陆http://dcp.xinnet.com，点击mydns ,点击添加别名解析记录。 例如：www.test.com 添加别名为www，别名主机为对应的红网卫士服务别名。 其他主机记录同上。 备注：新网DNS不支持@做别名解析。 万网DNS： 第一步，登陆我的万网账号，点击域名列表。 第二步，选择域名，点击域名解析。 第三步，新增相应的cname解析记录，记录值处输入YUNDUN服务别名（进行此操作前，需要删除要解析的主机记录的A记录）。 注1：如果您的域名提供商不在上述例子内，也可参考以上操作步骤。 注2：如果您的域名使用的DNS不支持@做别名解析，也可以只接入除@之外的其他主机记录。但这样操作的话，您域名的@记录并不在Web安全加速服务的保护范围内，黑客有可能由此绕过防护直接攻击您的源。我们建议您修改DNS，选择支持@做别名解析的DNS服务商，例如DNSpod，也可使用YUNDUN的免费DNS安全加速。 (6) 审核通过并等待解析生效后，可自行测试是否接入。 测试方法：使用ping命令，ping您的域名，返回Web安全加速节点IP即表明已接入Web安全加速服务。或用测试工具测试也可以。

---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.