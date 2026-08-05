from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ingest.llm.client import LLMClient

from .diagnostics import _tail
from .models import Diagnosis


ALLOWED_ACTIONS = {
    "retry_step",
    "cleanup_temp_sources",
    "reset_repair_status",
    "invoke_claude",
    "invoke_pi",
    "needs_human_fix",
}


class LLMDiagnoser:
    """Use the configured project LLM as a second-opinion diagnoser.

    The model only proposes a structured action. PolicyGuard still decides
    whether that action may run.
    """

    def __init__(self, client_dir: Path):
        self.client_dir = client_dir
        self.knowledge = client_dir / "knowledge"
        self.llm = LLMClient()

    def diagnose(self, rule_diagnosis: Diagnosis) -> Diagnosis:
        context = self._context(rule_diagnosis)
        system = (
            "You are a cautious doc2geo pipeline operations diagnostician. "
            "Classify the failure and recommend exactly one safe next action. "
            "You must not suggest deleting raw documents, clearing all Neo4j data, "
            "dropping Milvus collections, installing system packages, or editing secrets. "
            "Return only JSON."
        )
        user = (
            "Existing rule-based diagnosis:\n"
            f"{json.dumps(_diagnosis_dict(rule_diagnosis), ensure_ascii=False, indent=2)}\n\n"
            "Failure context:\n"
            f"{json.dumps(context, ensure_ascii=False, indent=2)[:24000]}\n\n"
            "Return JSON with this schema:\n"
            "{\n"
            '  "error_class": "short_snake_case",\n'
            '  "confidence": 0.0,\n'
            '  "evidence": ["short evidence strings"],\n'
            '  "recommended_action": "retry_step|cleanup_temp_sources|reset_repair_status|invoke_pi|invoke_claude|needs_human_fix",\n'
            '  "requires_human": true,\n'
            '  "reason": "brief explanation"\n'
            "}\n"
        )
        try:
            content = self.llm.chat(system=system, user=user, temperature=0.0, max_tokens=4096).content
            data = _extract_json(content)
        except Exception as exc:
            details = dict(rule_diagnosis.details)
            details["llm_diagnosis_error"] = str(exc)
            return Diagnosis(
                rule_diagnosis.failed_step,
                rule_diagnosis.error_class,
                rule_diagnosis.confidence,
                [*rule_diagnosis.evidence, "LLM diagnosis failed"],
                rule_diagnosis.recommended_action,
                rule_diagnosis.requires_human,
                details,
            )

        action = str(data.get("recommended_action") or rule_diagnosis.recommended_action)
        if action not in ALLOWED_ACTIONS:
            action = "needs_human_fix"
        confidence = _float(data.get("confidence"), rule_diagnosis.confidence)
        evidence = data.get("evidence") if isinstance(data.get("evidence"), list) else []
        details = dict(rule_diagnosis.details)
        details["rule_error_class"] = rule_diagnosis.error_class
        details["llm_reason"] = data.get("reason", "")
        details["llm_model"] = self.llm.model
        return Diagnosis(
            failed_step=rule_diagnosis.failed_step,
            error_class=str(data.get("error_class") or rule_diagnosis.error_class),
            confidence=confidence,
            evidence=[str(x) for x in evidence] or rule_diagnosis.evidence,
            recommended_action=action,
            requires_human=bool(data.get("requires_human", action == "needs_human_fix")),
            details=details,
        )

    def _context(self, diagnosis: Diagnosis) -> dict[str, Any]:
        log_path = self.knowledge / ".pipeline_logs" / f"{diagnosis.failed_step}.log"
        state_path = self.knowledge / ".pipeline_state.json"
        context: dict[str, Any] = {
            "client_dir": str(self.client_dir),
            "failed_step": diagnosis.failed_step,
            "log_tail": _tail(log_path, 16000),
            "state_tail": _tail(state_path, 8000),
        }
        for name in (
            "failed_gaps.json",
            "import/unresolved_edges.json",
            "ingest_summary.json",
            "knowledge_graph_repair_report.json",
        ):
            path = self.knowledge / name
            if path.exists():
                context[name] = _tail(path, 8000)
        return context


def _diagnosis_dict(diagnosis: Diagnosis) -> dict[str, Any]:
    return {
        "failed_step": diagnosis.failed_step,
        "error_class": diagnosis.error_class,
        "confidence": diagnosis.confidence,
        "evidence": diagnosis.evidence,
        "recommended_action": diagnosis.recommended_action,
        "requires_human": diagnosis.requires_human,
        "details": diagnosis.details,
    }


def _extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            data = json.loads(text[start:end + 1])
            return data if isinstance(data, dict) else {}
    return {}


def _float(value: Any, default: float) -> float:
    try:
        return max(0.0, min(1.0, float(value)))
    except (TypeError, ValueError):
        return default
