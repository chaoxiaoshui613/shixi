from __future__ import annotations

import subprocess
import sys
import time
import os
from collections import deque
from pathlib import Path

from .diagnostics import DiagnosticAgent
from .llm_diagnoser import LLMDiagnoser
from .models import AgentConfig, PipelineResult
from .policy import PolicyGuard
from .repair import RepairAgent, retry_command
from .report import AgentReporter
from .validation import ValidationAgent


class PipelineSupervisor:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.diagnostics = DiagnosticAgent(config.client_dir)
        self.llm_diagnoser = LLMDiagnoser(config.client_dir) if config.use_llm_diagnosis else None
        self.policy = PolicyGuard(config)
        self.repair = RepairAgent(config)
        self.validation = ValidationAgent(config.client_dir)
        self.reporter = AgentReporter(config.client_dir)

    def run(self) -> int:
        command = self._initial_command()
        self.reporter.add("agent_started", command=command, mode=self.config.mode)

        for attempt in range(self.config.max_rounds + 1):
            result = self._run_command(command)
            self.reporter.add("pipeline_run", attempt=attempt, result=result)
            if result.returncode == 0:
                self.reporter.add("agent_completed", status="succeeded")
                return 0

            diagnosis = self.diagnostics.diagnose()
            self.reporter.add("diagnosis", diagnosis=diagnosis)
            if self.llm_diagnoser and (self.config.llm_diagnosis_always or diagnosis.confidence < 0.85 or diagnosis.requires_human):
                llm_diagnosis = self.llm_diagnoser.diagnose(diagnosis)
                self.reporter.add("llm_diagnosis", diagnosis=llm_diagnosis)
                diagnosis = llm_diagnosis
            if not diagnosis.failed_step:
                self.reporter.add("agent_stopped", reason="could not identify failed step")
                return result.returncode or 1

            decision = self.policy.decide(diagnosis, attempt)
            self.reporter.add("policy_decision", decision=decision)
            if not decision.allowed:
                print(f"[agent] stopped: {decision.reason}")
                return result.returncode or 1

            action_result = self.repair.execute(diagnosis)
            self.reporter.add("repair_action", action_result=action_result)
            if action_result.status == "failed":
                print(f"[agent] repair failed: {action_result.message}")
                return result.returncode or 1

            if self.config.retry_delay_s and diagnosis.error_class in {"llm_transient_failure", "connection_failure"}:
                print(f"[agent] waiting {self.config.retry_delay_s}s before retry...")
                time.sleep(self.config.retry_delay_s)

            command = retry_command(self.config, diagnosis.failed_step)
            retry_result = self._run_command(command)
            self.reporter.add("retry_run", attempt=attempt, command=command, result=retry_result)
            validation = self.validation.validate_step(diagnosis.failed_step)
            self.reporter.add("validation", validation=validation)
            if retry_result.returncode == 0:
                self.reporter.add("agent_completed", status="succeeded_after_repair")
                return 0
            if not validation.passed:
                command = retry_command(self.config, diagnosis.failed_step)

        self.reporter.add("agent_stopped", reason="max rounds exhausted")
        return 1

    def _initial_command(self) -> list[str]:
        return [
            sys.executable,
            "-m",
            "ingest.pipeline",
            "--env-file",
            str(self.config.env_file),
            "--client-dir",
            str(self.config.client_dir),
            *self.config.pipeline_args,
        ]

    def _run_command(self, command: list[str]) -> PipelineResult:
        print(f"[agent] running: {' '.join(command)}")
        tail: deque[str] = deque(maxlen=300)
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"
        env["PYTHONUNBUFFERED"] = "1"
        proc = subprocess.Popen(
            command,
            cwd=Path.cwd(),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
        assert proc.stdout is not None
        for line in proc.stdout:
            print(line, end="")
            tail.append(line)
        return PipelineResult(proc.wait(), "".join(tail), command)
