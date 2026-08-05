from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from .models import ActionResult, AgentConfig, Diagnosis


class RepairAgent:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.client_dir = config.client_dir
        self.knowledge = self.client_dir / "knowledge"

    def execute(self, diagnosis: Diagnosis) -> ActionResult:
        action = diagnosis.recommended_action
        if action == "cleanup_temp_sources":
            return self.cleanup_temp_sources()
        if action == "retry_step":
            return ActionResult(action, "noop", "retry will be performed by PipelineSupervisor")
        if action == "reset_repair_status":
            return self.reset_repair_status()
        if action == "invoke_claude":
            return self.invoke_claude(diagnosis)
        if action == "invoke_pi":
            return self.invoke_pi(diagnosis)
        return ActionResult(action, "skipped", "no automatic repair implemented")

    def cleanup_temp_sources(self) -> ActionResult:
        raw_dir = self.client_dir / "raw_docs"
        removed = []
        for path in raw_dir.glob("~$*"):
            if path.is_file():
                path.unlink()
                removed.append(str(path))
        return ActionResult("cleanup_temp_sources", "changed" if removed else "noop", f"removed {len(removed)} temp files", removed)

    def reset_repair_status(self) -> ActionResult:
        path = self.knowledge / "knowledge_graph_enhanced.json"
        if not path.exists():
            return ActionResult("reset_repair_status", "failed", "knowledge_graph_enhanced.json not found")
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup = self.knowledge / f"knowledge_graph_enhanced.before_agent_reset_{stamp}.json"
        shutil.copy2(path, backup)

        kg = json.loads(path.read_text(encoding="utf-8"))
        kept_edges = []
        removed_repaired = 0
        cleared = 0
        for edge in kg.get("edges", []):
            if edge.get("confidence") == "ai_repaired":
                removed_repaired += 1
                continue
            if edge.get("audit_verdict") == "reject":
                for key in ("repair_status", "repair_reason", "repair_edge_id", "repair_error"):
                    if key in edge:
                        edge.pop(key, None)
                        cleared += 1
            kept_edges.append(edge)
        kg["edges"] = kept_edges
        path.write_text(json.dumps(kg, ensure_ascii=False, indent=2), encoding="utf-8")
        return ActionResult(
            "reset_repair_status",
            "changed",
            f"removed {removed_repaired} repaired candidates and cleared {cleared} repair fields",
            [str(path), str(backup)],
        )

    def invoke_claude(self, diagnosis: Diagnosis) -> ActionResult:
        log_path = self.knowledge / ".pipeline_logs" / f"{diagnosis.failed_step}.log"
        prompt = (
            "You are fixing a doc2geo pipeline failure.\n"
            f"Client dir: {self.client_dir}\n"
            f"Failed step: {diagnosis.failed_step}\n"
            f"Log file: {log_path}\n"
            "Rules: make the smallest code change, do not edit secrets, do not delete raw_docs, "
            "do not clear Neo4j or Milvus, run py_compile and a targeted retry.\n"
        )
        cmd = ["claude", "-p", prompt]
        try:
            result = subprocess.run(cmd, cwd=Path.cwd(), text=True, timeout=1800)
        except FileNotFoundError:
            return ActionResult("invoke_claude", "failed", "claude CLI not found")
        return ActionResult("invoke_claude", "completed" if result.returncode == 0 else "failed", f"claude exited {result.returncode}", commands_run=[cmd])

    def invoke_pi(self, diagnosis: Diagnosis) -> ActionResult:
        log_path = self.knowledge / ".pipeline_logs" / f"{diagnosis.failed_step}.log"
        workflow_path = Path.cwd() / "AGENTS.md"
        pipeline_context = (
            "Pipeline context:\n"
            "1. ingest: parse client raw_docs into knowledge/chunks/text_sections.json, "
            "knowledge/chunks/parameters.json, document_outline.json, and ingest_summary.json. "
            "MinerU may be used for PDF/PPT/DOC/Excel extraction and must preserve the project section/table schema.\n"
            "2. validate: check parsed sections/tables are usable before LLM extraction.\n"
            "3. terms: extract a client term glossary from parsed material; these terms become the main KG entity pool.\n"
            "4. facts: extract factual triples and add missing source/target entities when the material supports them.\n"
            "5. relations: extract concept relations and merge them into knowledge_graph.json.\n"
            "6. gaps: analyze semantic/structural KG gaps and write knowledge_gaps.json.\n"
            "7. fill_gaps: use the gap-fill model to create candidate observations/edges in knowledge_graph_enhanced.json.\n"
            "8. audit_relations: audit AI-generated gap-fill edges and mark pass/reject/pending.\n"
            "9. repair_relations: generate constrained repair candidates for rejected AI edges.\n"
            "10. audit_repairs: final-audit repair candidates; only passed edges may be exported.\n"
            "11. merge_export: export entities.csv and edges.csv; reject/pending edges must not be exported.\n"
            "12. neo4j_import: import only the current client_id data into Neo4j without deleting other clients.\n"
            "13. rag: build the current client's Milvus collection from text_sections.json.\n"
        )
        prompt = (
            "Strictly follow the doc2geo pipeline repair workflow.\n\n"
            f"Client dir: {self.client_dir}\n"
            f"Failed step: {diagnosis.failed_step}\n"
            f"Failure class: {diagnosis.error_class}\n"
            f"Evidence: {diagnosis.evidence}\n"
            f"Pipeline log file: {log_path}\n"
            f"Workflow file: {workflow_path}\n\n"
            f"{pipeline_context}\n"
            "Goal: make the current failed pipeline step pass with the smallest safe change.\n"
            "When fixing a step, preserve the downstream contract described above. Do not silence the current error "
            "by producing empty or schema-incompatible artifacts that will break later KG, Neo4j, or RAG steps.\n"
            "Required process: read the pipeline state and failed-step log, inspect only relevant code/data, "
            "apply the smallest fix, run py_compile for changed Python files, and run a targeted pipeline retry "
            f"from step {diagnosis.failed_step}.\n"
            "Hard bans: do not edit secrets, do not delete raw_docs except ~$ temporary files, do not clear Neo4j, "
            "do not drop Milvus collections, do not reinstall torch/CUDA/Docker, and do not run git reset/checkout.\n"
            "If the issue is external service/network only, do not modify code; report that retry is appropriate.\n"
        )
        env = self._pi_env()
        command = self._resolve_pi_command(env)
        cmd = [command, *self.config.pi_args, prompt]
        try:
            result = subprocess.run(cmd, cwd=Path.cwd(), text=True, timeout=1800, env=env)
        except FileNotFoundError:
            return ActionResult("invoke_pi", "failed", f"Pi Agent command not found: {self.config.pi_command}")
        return ActionResult(
            "invoke_pi",
            "completed" if result.returncode == 0 else "failed",
            f"pi exited {result.returncode}",
            commands_run=[cmd],
        )

    def _pi_env(self) -> dict[str, str]:
        env = os.environ.copy()
        api_key = env.get("DOC2GEO_API_KEY") or env.get("LLM_API_KEY")
        base_url = env.get("DOC2GEO_API_URL") or env.get("LLM_BASE_URL")
        model = env.get("DOC2GEO_MODEL") or env.get("DOC2GEO_LLM_MODEL") or env.get("LLM_MODEL")

        if api_key:
            env.setdefault("OPENAI_API_KEY", api_key)
        if base_url:
            normalized = base_url.rstrip("/")
            if not normalized.endswith("/v1"):
                normalized += "/v1"
            env.setdefault("OPENAI_BASE_URL", normalized)
        if model:
            env.setdefault("OPENAI_MODEL", model)
            env.setdefault("LLM_MODEL", model)
        return env

    def _resolve_pi_command(self, env: dict[str, str]) -> str:
        configured = self.config.pi_command
        if configured.lower() != "pi":
            return configured

        npm_dir = Path(env.get("APPDATA", "")) / "npm"
        path_parts = [str(npm_dir), r"C:\Program Files\nodejs"]
        existing_path = env.get("PATH") or env.get("Path") or ""
        env["PATH"] = os.pathsep.join([*path_parts, existing_path])

        for candidate in (npm_dir / "pi.cmd", npm_dir / "pi.ps1", npm_dir / "pi"):
            if candidate.exists():
                return str(candidate)
        return configured


def retry_command(config: AgentConfig, from_step: str) -> list[str]:
    return [
        sys.executable,
        "-m",
        "ingest.pipeline",
        "--env-file",
        str(config.env_file),
        "--client-dir",
        str(config.client_dir),
        "--from-step",
        from_step,
        "--force",
        *_retry_safe_pipeline_args(config.pipeline_args),
    ]


def _retry_safe_pipeline_args(args: list[str]) -> list[str]:
    """Keep non-conflicting pipeline args when retrying from the failed step."""
    cleaned: list[str] = []
    skip_next = False
    options_with_values = {"--from-step", "--only", "--env-file", "--client-dir"}
    flags_to_drop = {"--force"}

    for arg in args:
        if skip_next:
            skip_next = False
            continue
        if arg in options_with_values:
            skip_next = True
            continue
        if any(arg.startswith(f"{option}=") for option in options_with_values):
            continue
        if arg in flags_to_drop:
            continue
        cleaned.append(arg)
    return cleaned
