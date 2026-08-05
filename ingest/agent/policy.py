from __future__ import annotations

from .models import AgentConfig, Diagnosis, PolicyDecision


class PolicyGuard:
    def __init__(self, config: AgentConfig):
        self.config = config

    def decide(self, diagnosis: Diagnosis, attempt: int) -> PolicyDecision:
        if self.config.mode == "observe":
            return PolicyDecision(False, diagnosis.recommended_action, "observe mode never mutates or retries", True)
        if attempt >= self.config.max_rounds:
            return PolicyDecision(False, diagnosis.recommended_action, "max agent rounds reached", True)

        action = diagnosis.recommended_action
        if action in {"retry_step", "cleanup_temp_sources"}:
            return PolicyDecision(True, action, "safe retry/action allowed")
        if action == "reset_repair_status":
            allowed = self.config.mode == "auto" or self.config.allow_reset_repairs
            return PolicyDecision(
                allowed,
                action,
                "repair reset requires auto mode or --allow-reset-repairs",
                not allowed,
            )
        if action == "invoke_claude":
            allowed = self.config.allow_claude
            return PolicyDecision(
                allowed,
                action,
                "Claude CLI code repair requires --allow-claude",
                not allowed,
            )
        if action == "invoke_pi":
            allowed = self.config.allow_pi
            return PolicyDecision(
                allowed,
                action,
                "Pi Agent code repair requires --allow-pi",
                not allowed,
            )
        return PolicyDecision(False, action, "action requires human handling", True)
