"""Probe: find a request param that disables reasoning on deepseek-v4-flash."""
import json
import os
import sys
from pathlib import Path
from urllib import request

ROOT_DIR = Path(__file__).resolve().parents[2]
base = os.environ.get("DOC2GEO_API_URL", "http://192.168.77.99:3000")
key = os.environ.get("DOC2GEO_API_KEY", "")
url = base.rstrip("/") + "/v1/chat/completions"

if not key:
    raise SystemExit("DOC2GEO_API_KEY is required")

prompts_dir = ROOT_DIR / "clients/songliangtest/knowledge/chunks/facts"
candidates = sorted(prompts_dir.glob("*.fact.prompt.md"))
prompt_file = candidates[0]
text = prompt_file.read_text(encoding="utf-8")
sep = "\n\n---\n\n"
system, _, user = text.partition(sep)


def call(label: str, extra: dict) -> None:
    body = {
        "model": "deepseek-v4-flash",
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.0,
        "max_tokens": 8192,
    }
    body.update(extra)
    req = request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
        method="POST",
    )
    try:
        resp = request.urlopen(req, timeout=300)
        data = json.loads(resp.read().decode())
    except Exception as e:
        print(f"[{label}] ERR {type(e).__name__}: {e}")
        return
    msg = data.get("choices", [{}])[0].get("message", {})
    usage = data.get("usage", {})
    content = msg.get("content") or ""
    rc = msg.get("reasoning_content") or ""
    print(f"[{label}] extra={json.dumps(extra, ensure_ascii=False)}")
    print(f"    content_len={len(content)} | reasoning_len={len(rc)}")
    print(f"    usage={json.dumps(usage, ensure_ascii=False)}")
    print(f"    content_head={content[:150]!r}")
    print()


call("thinking_disabled", {"thinking": {"type": "disabled"}})
call("chat_template_thinking_false", {"chat_template_kwargs": {"thinking": False}})
call("reasoning_effort_minimal", {"reasoning_effort": "minimal"})
call("enable_thinking_false", {"enable_thinking": False})
