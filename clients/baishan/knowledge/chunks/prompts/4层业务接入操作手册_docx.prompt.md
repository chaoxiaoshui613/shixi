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

Document: 4层业务接入操作手册.docx

---BEGIN DOCUMENT---
 （文档开头）
一般的域名业务为七层转发，在web安全加速那边添加配置接入 而用户的实际业务是通过：ip+端口 这种形式访问的，属于四层业务 如： 1.1.1.1:80 Q:所有ip+端口形式访问的都是四层业务吗？ A：不是的，如果用户的ip+端口的访问形式是直接在浏览器中输入的，那么也是属于七层的，比如在浏览器中输入：http://1.1.1.2:80/index.html 这种，属于七层业务，且无法接入我司防护 只有在app内，api接口调用，或者软件内部，直接针对 ip+端口发起网络请求的业务，属于四层业务，比如在代码中：socket（1.1.1.2,80），这种业务可以接入，通过tcp安全加速来接入 Q:什么样的四层业务客户可以接入我们？ A:业务可以修改代码，本身具有一定的代码修改能力的客户才行，因为四层转发要修改软件内部代码 Q:代码中如何修改？ A:有两种方式： 在代码中原本直接发起网络请求的地方，将原本对源ip+端口发起网络请求的代码，改成对 cname值 +端口发起网络请求 先在代码中，通过代码将cname值解析出来高防ip，接着在原本发起网络请求的地方，对解析出来的高防ip+端口发起网络请求，此方法，要新增监听代码，来实时判断cname值解析的ip是否有变动 Q:如何接入四层业务？ A: 第一步，开通tcp套餐，分配节点，根据用户业务形态，分配海外或者国内节点，套餐默认转发规则为50条，扩容50条一组起步 第二步，添加转发规则 第三步，解析，每个tcp套餐都有一个cname值，将此cname值提供给客户，需要客户在代码中进行代码的调整 第四步，测试，我们能做的是测试节点到源端口是否通，通的即可，业务需要用户自行测试，可以通过日志来联调，排查用户转发是否正常 日志：tcp-access-xxxx-xx-xx

---END DOCUMENT---

Extract industry terms. Return ONLY valid JSON per the schema.