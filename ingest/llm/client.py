"""Lightweight OpenAI-compatible LLM API client.

Picks up config from environment:
  LLM_API_KEY      — default $DEEPSEEK_API_KEY
  LLM_BASE_URL     — default https://api.deepseek.com/v1
  LLM_MODEL        — default deepseek-chat

Also falls back to ANTHROPIC_MODEL / ANTHROPIC_BASE_URL for
backwards compatibility with existing project config.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass
from urllib import request, error as urllib_error


def _env_int(name: str, default: int) -> int:
    value = os.environ.get(name, "").strip()
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_reasoning_effort(stage: str, default: str | None = None) -> str | None:
    """Read the reasoning mode for one pipeline stage from environment."""
    key = f"DOC2GEO_{stage.upper()}_REASONING_EFFORT"
    value = os.environ.get(key, os.environ.get("DOC2GEO_LLM_REASONING_EFFORT", default or ""))
    value = (value or "").strip().lower()
    if value in {"", "default", "auto"}:
        return None
    if value in {"none", "off", "false", "0", "disabled"}:
        return "none"
    return value


def reasoning_request_options(reasoning_effort: str | None) -> dict:
    """Build provider-compatible reasoning options for request bodies."""
    if reasoning_effort == "none":
        return {"thinking": {"type": "disabled"}}
    if reasoning_effort:
        return {
            "thinking": {"type": "enabled"},
            "reasoning_effort": reasoning_effort,
        }
    return {}


@dataclass
class LLMResponse:
    content: str
    input_tokens: int
    output_tokens: int
    total_tokens: int
    model: str
    latency_ms: int
    finish_reason: str = ""
    reasoning_content: str = ""


class LLMClient:
    """Minimal OpenAI-compatible chat completions client.

    No external dependencies — uses stdlib urllib only.
    """

    def __init__(
        self,
        model: str | None = None,
        base_url: str | None = None,
        api_key: str | None = None,
        timeout_s: int = 120,
    ):
        self.model = model or os.environ.get("LLM_MODEL") or os.environ.get("ANTHROPIC_MODEL") or "deepseek-chat"
        base = base_url or os.environ.get("LLM_BASE_URL") or os.environ.get("ANTHROPIC_BASE_URL") or "https://api.deepseek.com/v1"
        self.base_url = base.rstrip("/")
        self.api_key = api_key or os.environ.get("LLM_API_KEY") or os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("ANTHROPIC_API_KEY") or ""
        self.timeout_s = _env_int("DOC2GEO_LLM_TIMEOUT", timeout_s)

        if not self.api_key:
            print("[WARN] LLM API key not found. Set LLM_API_KEY / DEEPSEEK_API_KEY / ANTHROPIC_API_KEY")

    def chat(
        self,
        system: str,
        user: str,
        temperature: float = 0.1,
        max_tokens: int = 8192,
        reasoning_effort: str | None = None,
    ) -> LLMResponse:
        """Send a chat completion request. Returns parsed response with token counts.

        reasoning_effort: control thinking depth for reasoning models (e.g. deepseek-v4-flash).
            "none"  — disable thinking entirely via thinking.type=disabled
                      (officially documented way; recommended for structured extraction)
            "high"  — deep thinking (officially documented)
            "max"   — maximum thinking (officially documented)
            None    — model default (thinking enabled, effort=high for V4-Flash)

        Note: deepseek-v4-flash defaults to thinking mode. Thinking shares the
        max_tokens budget between reasoning_content and content, so reasoning
        can consume the entire budget and leave content empty. Passing
        reasoning_effort="none" disables thinking via the official
        thinking.type=disabled parameter.
        See: https://api-docs.deepseek.com/guides/thinking_mode
        """
        # Accept both OpenAI root URLs (http://host:port) and URLs already
        # ending in /v1. This matches article_generation/evaluate.py.
        endpoint = "/chat/completions" if self.base_url.endswith("/v1") else "/v1/chat/completions"
        url = f"{self.base_url}{endpoint}"

        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        t0 = time.monotonic()
        try:
            try:
                resp = self._open_chat_request(url, body, reasoning_effort)
            except urllib_error.HTTPError as e:
                status = e.code
                raw_error = e.read().decode(errors="replace")
                if reasoning_effort and status == 400:
                    print("[WARN] LLM reasoning options rejected; retrying without thinking parameters")
                    resp = self._open_chat_request(url, body, None)
                else:
                    raise RuntimeError(f"LLM API error (HTTP {status}): {raw_error[:500]}")
            raw = resp.read().decode()
        except urllib_error.HTTPError as e:
            status = e.code
            raw = e.read().decode(errors="replace")
            raise RuntimeError(
                f"LLM API error (HTTP {status}): {raw[:500]}"
            )
        except urllib_error.URLError as e:
            raise RuntimeError(f"LLM API connection failed: {e.reason}")

        t1 = time.monotonic()
        latency = int((t1 - t0) * 1000)

        data = json.loads(raw)

        choice = data["choices"][0]
        message = choice.get("message", {})
        usage = data.get("usage", {})
        return LLMResponse(
            content=message.get("content") or "",
            input_tokens=usage.get("prompt_tokens", 0),
            output_tokens=usage.get("completion_tokens", 0),
            total_tokens=usage.get("total_tokens", 0),
            model=data.get("model", self.model),
            latency_ms=latency,
            finish_reason=choice.get("finish_reason") or "",
            reasoning_content=message.get("reasoning_content") or "",
        )

    def _open_chat_request(self, url: str, body: dict, reasoning_effort: str | None):
        payload = dict(body)
        payload.update(reasoning_request_options(reasoning_effort))
        req = request.Request(
            url,
            data=json.dumps(payload).encode(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        return request.urlopen(req, timeout=self.timeout_s)
