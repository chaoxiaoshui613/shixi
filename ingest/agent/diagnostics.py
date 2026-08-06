from __future__ import annotations

import json
from pathlib import Path

from .models import Diagnosis


def _tail(path: Path, max_chars: int = 12000) -> str:
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    return text[-max_chars:]


class DiagnosticAgent:
    """Safety gate: only blocks Pi from touching secrets.

    Everything else — missing modules, network timeouts, code bugs, path
    errors, connection failures — goes to Pi with the log embedded in the
    prompt. Pi reads the traceback and decides what to do.
    """

    def __init__(self, client_dir: Path):
        self.client_dir = client_dir
        self.knowledge = client_dir / "knowledge"

    def failed_step(self) -> str:
        state_path = self.knowledge / ".pipeline_state.json"
        if not state_path.exists():
            return ""
        state = json.loads(state_path.read_text(encoding="utf-8"))
        for name, entry in state.get("steps", {}).items():
            if entry.get("status") == "failed":
                return name
        return ""

    def diagnose(self) -> Diagnosis:
        step = self.failed_step()
        log_path = self.knowledge / ".pipeline_logs" / f"{step}.log"
        log = _tail(log_path)
        evidence: list[str] = []

        # Only rule: Pi must not edit secrets.
        # If the error is about missing API key / password, human must fix.
        for kw in ("API Key not found", "API key not found", "password"):
            if kw in log:
                evidence.append(f"missing or invalid config: {kw}")
                return Diagnosis(step, "config_missing", 0.9, evidence, "needs_human_fix", True)

        # Everything else → Pi reads the log and decides.
        if log.strip():
            evidence.append("log available, delegating to Pi")
        else:
            evidence.append("no log available")

        return Diagnosis(step, "delegate_to_pi", 0.5, evidence, "invoke_pi", True)
