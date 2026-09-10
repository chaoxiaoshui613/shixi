import json

data = json.load(open(r'e:\work\doc2geo\clients\huanwei8_28\knowledge\chunks\text_sections.json', 'r', encoding='utf-8'))

for i, sec in enumerate(data):
    heading = sec.get('heading', '')
    paras = sec.get('paragraphs', [])
    para_text = ' '.join(p if isinstance(p, str) else p.get('text','') for p in paras)
    has_contact = any(k in para_text for k in ['热线', '邮箱', '地址', '备案', 'HOTLINE', 'ADRESS', 'PHONE'])
    print(f"[{i:2d}] heading={heading!r}  has_contact={has_contact}  para_len={len(para_text)}")
    if has_contact:
        print(f"     text: {para_text[:200]}")
