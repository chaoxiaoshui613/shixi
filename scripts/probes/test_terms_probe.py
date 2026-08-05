import glob
import json
import os
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from ingest.llm.client import LLMClient
from ingest.term_extraction.orchestrator import SYSTEM_PROMPT, extract_json_from_response

os.environ["LLM_API_KEY"] = os.environ.get("DOC2GEO_API_KEY", "")
os.environ["LLM_BASE_URL"] = os.environ.get("DOC2GEO_API_URL", "")
os.environ.setdefault("LLM_MODEL", os.environ.get("DOC2GEO_MODEL", ""))

print("base_url:", os.environ.get("LLM_BASE_URL"), "model:", os.environ.get("LLM_MODEL"))

prompt_pattern = ROOT_DIR / "clients/songliangtest/knowledge/chunks/prompts/*md.prompt.md"
prompt_file = glob.glob(str(prompt_pattern))[0]
content = Path(prompt_file).read_text(encoding="utf-8")
user_prompt = content.split("\n---\n\n", 1)[1]

for attempt in range(3):
    try:
        resp = LLMClient(model="deepseek-v4-flash").chat(
            system=SYSTEM_PROMPT,
            user=user_prompt,
            max_tokens=8192,
        )
        print(f"attempt {attempt}: len={len(resp.content)} tokens={resp.output_tokens}")
        parsed = json.loads(extract_json_from_response(resp.content))
        print(f"  OK terms={len(parsed.get('terms', []))}")
        out = ROOT_DIR / "sources/debug_outputs/ok_response.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(resp.content, encoding="utf-8")
        break
    except Exception as error:
        print(f"attempt {attempt}: FAILED {type(error).__name__}: {error}")
