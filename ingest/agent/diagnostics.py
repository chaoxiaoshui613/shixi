from __future__ import annotations

import json
import re
from pathlib import Path

from .models import Diagnosis


def _tail(path: Path, max_chars: int = 12000) -> str:
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    return text[-max_chars:]


class DiagnosticAgent:
    """Rule-first classifier for common doc2geo pipeline failures."""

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

        def hit(pattern: str, label: str) -> bool:
            if re.search(pattern, log, re.I):
                evidence.append(label)
                return True
            return False

        if hit(r"No module named ['\"]?([^'\"\s]+)", "missing python dependency"):
            return Diagnosis(step, "dependency_missing", 0.95, evidence, "needs_human_fix", True)
        if hit(
            r"missing client directory|is missing|API Key not found|password.*missing|"
            r"HTTP 403.*no access to model|token has no access to model|model .*not found|unknown model",
            "missing or invalid config",
        ):
            return Diagnosis(step, "config_missing", 0.9, evidence, "needs_human_fix", True)
        if hit(r"gbk.*can't encode|UnicodeEncodeError|codec can't encode", "console encoding failure"):
            return Diagnosis(step, "encoding_error", 0.9, evidence, "retry_step")
        if hit(r"~\$.*Package not found|Ignored temporary|Office.*temporary", "office temporary file"):
            return Diagnosis(step, "source_temp_file", 0.9, evidence, "cleanup_temp_sources")
        if hit(
            r"所有模型均失败|HTTP 429|HTTP 5\d\d|timed out|timeout|empty response|"
            r"JSONDecodeError|RemoteDisconnected|connection reset|Max retries exceeded",
            "transient model/network failure",
        ):
            return Diagnosis(step, "llm_transient_failure", 0.8, evidence, "retry_step")
        if hit(
            r"MinerU API connection failed|MinerU API failed HTTP 5\d\d|Milvus|Neo4j|"
            r"ServiceUnavailable|SessionExpired|connection refused|Connect failed|failed to connect",
            "external service connection failure",
        ):
            return Diagnosis(step, "connection_failure", 0.75, evidence, "retry_step")
        if hit(r"Path .* not found|embedding model.*not found|bge-base-zh.*not found", "embedding path missing"):
            return Diagnosis(step, "embedding_model_missing", 0.9, evidence, "needs_human_fix", True)
        if hit(r"Repair candidates:\s*0 rejected edge", "no repair candidates"):
            details = self._repair_status_details()
            if details.get("rejected_with_status", 0) > 0:
                evidence.append("rejected edges already have repair_status")
                return Diagnosis(step, "stale_repair_status", 0.85, evidence, "reset_repair_status", True, details)
        if hit(r"unresolved_edges\.json|无法匹配|unresolved", "unresolved neo4j edges"):
            return Diagnosis(step, "neo4j_unresolved_edges", 0.8, evidence, "needs_human_fix", True)
        if hit(r"Traceback|KeyError|TypeError|ValueError|RuntimeError", "python traceback"):
            return Diagnosis(step, "unknown_code_error", 0.65, evidence, "invoke_pi", True)

        evidence.append("no known pattern matched")
        return Diagnosis(step, "unknown_error", 0.3, evidence, "invoke_pi", True)

    def _repair_status_details(self) -> dict:
        path = self.knowledge / "knowledge_graph_enhanced.json"
        if not path.exists():
            return {}
        kg = json.loads(path.read_text(encoding="utf-8"))
        rejected = [edge for edge in kg.get("edges", []) if edge.get("audit_verdict") == "reject"]
        with_status = [edge for edge in rejected if edge.get("repair_status")]
        repaired = [edge for edge in kg.get("edges", []) if edge.get("confidence") == "ai_repaired"]
        return {
            "rejected": len(rejected),
            "rejected_with_status": len(with_status),
            "ai_repaired": len(repaired),
        }
