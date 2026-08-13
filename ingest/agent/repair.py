from __future__ import annotations

import json
import os
import shlex
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from .models import ActionResult, AgentConfig, Diagnosis
from .diagnostics import _tail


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

    def _build_repair_prompt(self, diagnosis: Diagnosis) -> str:
        """Shared prompt builder for both Claude and Pi."""
        log_path = self.knowledge / ".pipeline_logs" / f"{diagnosis.failed_step}.log"
        workflow_path = Path.cwd() / "AGENTS.md"

        # Embed the last part of the failed step's log directly in the prompt
        # so the agent doesn't need to waste time finding and reading it.
        log_tail = ""
        if log_path.exists():
            log_tail = _tail(log_path, 4000)

        prompt = (
            "Fix the failing doc2geo pipeline step with the smallest safe change.\n\n"
            f"Client dir: {self.client_dir}\n"
            f"Failed step: {diagnosis.failed_step}\n"
            f"Failure class: {diagnosis.error_class}\n"
            f"Evidence: {diagnosis.evidence}\n"
            f"Pipeline log file: {log_path}\n"
            f"Workflow file: {workflow_path}\n\n"
            "Pipeline summary: ingest -> validate -> terms -> facts -> relations -> gaps -> "
            "fill_gaps -> audit_relations -> repair_relations -> audit_repairs -> merge_export -> "
            "neo4j_import -> rag. Preserve downstream schemas.\n\n"
        )
        if log_tail:
            prompt += (
                f"--- FAILED STEP LOG (tail) ---\n{log_tail}\n--- END LOG ---\n\n"
            )
        prompt += (
            "Read the log above FIRST. The error is in the traceback. "
            "Do NOT look at other clients or other steps — focus on THIS step and THIS client.\n"
            "Do not over-explain. Inspect the relevant code/config, apply the smallest fix, "
            "run py_compile on modified Python files, and retry only from the failed step.\n"
            "If it is clearly a transient external service issue (network, timeout, 429, 5xx), "
            "recommend retry instead of changing code.\n"
            "Never edit secrets, delete raw_docs except ~$ temp files, clear Neo4j, or drop Milvus collections.\n"
        )
        return prompt

    def invoke_claude(self, diagnosis: Diagnosis) -> ActionResult:
        run_log = self._tool_run_log_path("claude", diagnosis.failed_step)
        before_files = self._git_status_snapshot()
        prompt = self._build_repair_prompt(diagnosis)
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"
        command = self._resolve_claude_command(env)
        claude_args = shlex.split(env.get("DOC2GEO_AGENT_CLAUDE_ARGS", "-p"))
        cmd = [command, *claude_args, prompt]
        print(f"[agent] invoking Claude: {' '.join(cmd[:-1])} <prompt>")
        print(f"[agent] Claude log: {run_log}")
        try:
            timeout_s = int(env.get("DOC2GEO_AGENT_CLAUDE_TIMEOUT_S", "1800"))
            result = subprocess.run(
                cmd,
                cwd=Path.cwd(),
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout_s,
                env=env,
                capture_output=True,
            )
        except FileNotFoundError:
            return ActionResult("invoke_claude", "failed", "claude CLI not found")
        except subprocess.TimeoutExpired:
            return ActionResult("invoke_claude", "failed", "claude timed out while repairing")
        after_files = self._git_status_snapshot()
        changed_files = self._diff_git_status(before_files, after_files)
        self._write_tool_run_log(run_log, cmd, result.returncode, result.stdout, result.stderr, changed_files)
        if result.stdout:
            print("[agent] Claude stdout:")
            print(result.stdout)
        if result.stderr:
            print("[agent] Claude stderr:")
            print(result.stderr)
        if changed_files:
            print(f"[agent] Claude changed files: {', '.join(changed_files)}")
        print(f"[agent] Claude output saved to: {run_log}")
        if result.returncode == 0 and not changed_files and not (result.stdout or "").strip() and not (result.stderr or "").strip():
            return ActionResult(
                "invoke_claude",
                "failed",
                "claude exited 0 but produced no output and changed no files",
                commands_run=[cmd],
            )
        message = f"claude exited {result.returncode}"
        if changed_files:
            message += f"; changed {len(changed_files)} file(s)"
        return ActionResult("invoke_claude", "completed" if result.returncode == 0 else "failed", message, files_changed=changed_files, commands_run=[cmd])

    def invoke_pi(self, diagnosis: Diagnosis) -> ActionResult:
        run_log = self._tool_run_log_path("pi", diagnosis.failed_step)
        before_files = self._git_status_snapshot()
        prompt = self._build_repair_prompt(diagnosis)
        env = self._pi_env()
        command = self._resolve_pi_command(env)

        # Inject --thinking off if not already specified by the user.
        # Thinking models (qwen3.7-max, deepseek-v4-flash) waste time and
        # tokens on reasoning_content, causing pi's internal HTTP timeout.
        pi_args = list(self.config.pi_args)
        if "--thinking" not in pi_args:
            # Insert before "-p" so the prompt stays as the last argument.
            if "-p" in pi_args:
                idx = pi_args.index("-p")
                pi_args[idx:idx] = ["--thinking", "off"]
            else:
                pi_args.extend(["--thinking", "off"])

        cmd = [command, *pi_args, prompt]
        print(f"[agent] invoking Pi: {' '.join(cmd[:-1])} <prompt>")
        print(f"[agent] Pi log: {run_log}")
        timeout_s = int(env.get("DOC2GEO_AGENT_PI_TIMEOUT_S", "1800"))
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"
        env["PYTHONUNBUFFERED"] = "1"
        try:
            proc = subprocess.Popen(
                cmd,
                cwd=Path.cwd(),
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                bufsize=1,
            )
        except FileNotFoundError:
            return ActionResult("invoke_pi", "failed", f"Pi Agent command not found: {self.config.pi_command}")

        stdout_lines: list[str] = []
        stderr_lines: list[str] = []
        import threading
        import time as _time

        def _read_stderr():
            assert proc.stderr is not None
            for line in proc.stderr:
                stderr_lines.append(line)
                print(line, end="", flush=True)

        stderr_thread = threading.Thread(target=_read_stderr, daemon=True)
        stderr_thread.start()

        start_time = _time.monotonic()
        assert proc.stdout is not None
        for line in proc.stdout:
            stdout_lines.append(line)
            print(line, end="", flush=True)
            elapsed = _time.monotonic() - start_time
            if elapsed > timeout_s:
                proc.kill()
                return ActionResult("invoke_pi", "failed", "pi timed out while repairing")

        proc.wait()
        stderr_thread.join(timeout=5)
        returncode = proc.returncode
        stdout_text = "".join(stdout_lines)
        stderr_text = "".join(stderr_lines)

        after_files = self._git_status_snapshot()
        changed_files = self._diff_git_status(before_files, after_files)
        self._write_tool_run_log(run_log, cmd, returncode, stdout_text, stderr_text, changed_files)
        if changed_files:
            print(f"[agent] Pi changed files: {', '.join(changed_files)}")
        print(f"[agent] Pi output saved to: {run_log}")
        if returncode == 0 and not changed_files and not stdout_text.strip() and not stderr_text.strip():
            return ActionResult(
                "invoke_pi",
                "failed",
                "pi exited 0 but produced no output and changed no files",
                commands_run=[cmd],
            )
        return ActionResult(
            "invoke_pi",
            "completed" if returncode == 0 else "failed",
            f"pi exited {returncode}",
            files_changed=changed_files,
            commands_run=[cmd],
        )

    def _pi_env(self) -> dict[str, str]:
        """Build environment for pi-coding-agent.

        Pi has its own provider config in ~/.pi/agent/models.json.
        When pi_args already specifies a --provider (e.g. --provider doc2geo),
        we must NOT inject OPENAI_* env vars — they override pi's own config
        and cause HTTP timeout with incompatible endpoints (e.g. dashscope).

        Only inject when pi is using the generic "openai" provider AND
        no pi-specific config exists.
        """
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"

        # Check if pi has its own provider config (models.json)
        pi_models_path = Path(env.get("USERPROFILE", "")) / ".pi" / "agent" / "models.json"
        pi_has_own_config = pi_models_path.exists()

        # Check if pi_args already specifies a provider
        pi_args_str = " ".join(self.config.pi_args)
        uses_custom_provider = "--provider" in pi_args_str and "--provider openai" not in pi_args_str

        if pi_has_own_config or uses_custom_provider:
            # Pi will use its own provider config; don't override with env vars.
            return env

        # Fall back to injecting OPENAI_* env vars for the generic openai provider.
        api_key = (
            env.get("DOC2GEO_AGENT_PI_API_KEY")
            or env.get("DOC2GEO_API_KEY")
            or env.get("LLM_API_KEY")
        )
        base_url = (
            env.get("DOC2GEO_AGENT_PI_API_URL")
            or env.get("DOC2GEO_API_URL")
            or env.get("LLM_BASE_URL")
        )
        model = (
            env.get("DOC2GEO_AGENT_PI_MODEL")
            or env.get("DOC2GEO_MODEL")
            or env.get("DOC2GEO_LLM_MODEL")
            or env.get("LLM_MODEL")
        )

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

        # Collect all possible Node/npm installation directories so that
        # "pi", "npx", and "node" can be found by subprocess.run.
        npm_dir = Path(env.get("APPDATA", "")) / "npm"
        traeforge_node_dir = Path(env.get("LOCALAPPDATA", "")) / "TRAE SOLO CN" / "ModularData" / "ai-agent" / "vm" / "tools" / "node"
        node_dirs = [
            str(npm_dir),
            r"C:\Program Files\nodejs",
            str(traeforge_node_dir),
        ]
        existing_path = env.get("PATH") or env.get("Path") or ""
        env["PATH"] = os.pathsep.join([*node_dirs, existing_path])

        def _find_in_dirs(name: str, dirs: list[str]) -> str | None:
            for d in dirs:
                for ext in (".cmd", ".ps1", ""):
                    candidate = Path(d) / f"{name}{ext}"
                    if candidate.exists():
                        return str(candidate)
            return None

        if configured.lower() == "pi":
            found = _find_in_dirs("pi", node_dirs)
            if found:
                return found
            return configured

        # For "npx", "node", or other commands, try to resolve via known
        # Node directories; fall back to the name as-is.
        found = _find_in_dirs(configured, node_dirs)
        if found:
            return found

        return configured

    def _resolve_claude_command(self, env: dict[str, str]) -> str:
        configured = env.get("DOC2GEO_AGENT_CLAUDE_COMMAND", "claude")
        if configured.lower() != "claude":
            return configured

        npm_dir = Path(env.get("APPDATA", "")) / "npm"
        path_parts = [str(npm_dir), r"C:\Program Files\nodejs"]
        existing_path = env.get("PATH") or env.get("Path") or ""
        env["PATH"] = os.pathsep.join([*path_parts, existing_path])

        for candidate in (npm_dir / "claude.cmd", npm_dir / "claude.ps1", npm_dir / "claude"):
            if candidate.exists():
                return str(candidate)
        return configured

    def _tool_run_log_path(self, tool: str, step: str) -> Path:
        log_dir = self.knowledge / ".pipeline_logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return log_dir / f"{step}.{tool}.{stamp}.log"

    def _write_tool_run_log(
        self,
        path: Path,
        cmd: list[str],
        returncode: int,
        stdout: str | None,
        stderr: str | None,
        changed_files: list[str] | None = None,
    ) -> None:
        lines = [
            f"command: {' '.join(cmd)}",
            f"returncode: {returncode}",
            f"changed_files: {', '.join(changed_files or []) or '(none)'}",
            "",
            "[stdout]",
            stdout or "",
            "",
            "[stderr]",
            stderr or "",
        ]
        path.write_text("\n".join(lines), encoding="utf-8")

    def _git_status_snapshot(self) -> list[str]:
        try:
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=Path.cwd(),
                text=True,
                capture_output=True,
                check=False,
            )
        except FileNotFoundError:
            return []
        if result.returncode != 0 or not result.stdout:
            return []
        items: list[str] = []
        for line in result.stdout.splitlines():
            if len(line) >= 4:
                items.append(line[3:].strip())
        return items

    @staticmethod
    def _diff_git_status(before: list[str], after: list[str]) -> list[str]:
        return sorted(set(after) - set(before))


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
