from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class AgentConfig:
    env_file: Path
    client_dir: Path
    mode: str = "safe"
    max_rounds: int = 3
    retry_delay_s: int = 30
    repair_backend: str = "pi"
    allow_claude: bool = False
    allow_auto_patch: bool = False
    allow_pi: bool = False
    pi_command: str = "pi"
    pi_args: list[str] = field(default_factory=lambda: ["-p"])
    allow_reset_repairs: bool = False
    use_llm_diagnosis: bool = False
    llm_diagnosis_always: bool = False
    pipeline_args: list[str] = field(default_factory=list)


@dataclass
class PipelineResult:
    returncode: int
    output_tail: str
    command: list[str]


@dataclass
class Diagnosis:
    failed_step: str
    error_class: str
    confidence: float
    evidence: list[str]
    recommended_action: str
    requires_human: bool = False
    details: dict[str, Any] = field(default_factory=dict)


@dataclass
class PolicyDecision:
    allowed: bool
    action: str
    reason: str
    requires_human: bool = False


@dataclass
class ActionResult:
    action: str
    status: str
    message: str
    files_changed: list[str] = field(default_factory=list)
    commands_run: list[list[str]] = field(default_factory=list)


@dataclass
class ValidationResult:
    passed: bool
    checks: list[str]
    message: str = ""
