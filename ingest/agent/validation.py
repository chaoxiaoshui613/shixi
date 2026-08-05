from __future__ import annotations

import json
from pathlib import Path

from .models import ValidationResult


class ValidationAgent:
    def __init__(self, client_dir: Path):
        self.client_dir = client_dir
        self.knowledge = client_dir / "knowledge"

    def validate_step(self, step: str) -> ValidationResult:
        checks: list[str] = []
        state_path = self.knowledge / ".pipeline_state.json"
        if not state_path.exists():
            return ValidationResult(False, checks, "pipeline state file missing")
        state = json.loads(state_path.read_text(encoding="utf-8"))
        entry = state.get("steps", {}).get(step, {})
        if entry.get("status") != "succeeded":
            return ValidationResult(False, checks, f"{step} status is {entry.get('status')}")
        checks.append(f"{step} marked succeeded")

        if step == "ingest":
            summary_path = self.knowledge / "ingest_summary.json"
            sections_path = self.knowledge / "chunks" / "text_sections.json"
            if not summary_path.exists() or not sections_path.exists():
                return ValidationResult(False, checks, "ingest output files missing")
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            if summary.get("files_failed", 0) != 0:
                return ValidationResult(False, checks, "ingest_summary files_failed != 0")
            checks.append("ingest outputs exist and files_failed == 0")

        return ValidationResult(True, checks, "validation passed")
