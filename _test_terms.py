import sys, json, os
sys.path.insert(0, ".")
from ingest.llm.client import LLMClient
from ingest.term_extraction.orchestrator import SYSTEM_PROMPT, extract_json_from_response
import glob
os.environ["LLM_API_KEY"] = os.environ.get("DOC2GEO_API_KEY", "")
os.environ["LLM_BASE_URL"] = os.environ.get("DOC2GEO_API_URL", "")
os.environ.setdefault("LLM_MODEL", os.environ.get("DOC2GEO_MODEL", ""))
print("base_url:", os.environ.get("LLM_BASE_URL"), "model:", os.environ.get("LLM_MODEL"))
p = glob.glob(r"clients/songliangtest/knowledge/chunks/prompts/*md.prompt.md")[0]
content = open(p, encoding="utf-8").read()
user_prompt = content.split("\n---\n\n", 1)[1]
for attempt in range(3):
    try:
        resp = LLMClient(model="deepseek-v4-flash").chat(system=SYSTEM_PROMPT, user=user_prompt, max_tokens=8192)
        print(f"attempt {attempt}: len={len(resp.content)} tokens={resp.output_tokens}")
        parsed = json.loads(extract_json_from_response(resp.content))
        print(f"  OK terms={len(parsed.get('terms', []))}")
        open("_ok_response.json", "w", encoding="utf-8").write(resp.content)
        break
    except Exception as e:
        print(f"attempt {attempt}: FAILED {type(e).__name__}: {e}")
