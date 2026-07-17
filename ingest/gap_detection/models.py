"""Knowledge Gap Detection data models."""

from __future__ import annotations

from dataclasses import dataclass, field, asdict


# ——— Controlled vocabularies ———

GAP_TYPES = {
    "orphan_entity": "Entity has no edges at all",
    "missing_definition": "Entity has empty observations / no definition",
    "low_connectivity": "Entity has fewer than 3 edges",
    "no_semantic_relations": "Entity has only definition/variant edges, no semantic relations",
    "missing_variant": "Entity has no variant/alias recorded",
    "semantic_gap": "LLM-identified domain-level knowledge gap",
}

SEVERITY = {
    "high": "Must address — entity effectively has no useful knowledge",
    "medium": "Should address — knowledge is incomplete",
    "low": "Nice to have — minor enrichment",
}

QUESTION_CATEGORIES = {
    "definition": "What does this term/concept mean?",
    "relation": "How does this relate to other concepts?",
    "capability": "What capabilities/features does this provide?",
    "use_case": "What scenarios is this used in?",
    "architecture": "How is this structured or deployed?",
    "general": "General missing domain knowledge",
}


@dataclass
class KnowledgeGap:
    """A single identified knowledge gap."""
    id: str
    type: str
    severity: str
    entity_id: str
    entity_name: str
    entity_type: str
    description: str
    evidence: str
    source_file: str = ""

    def to_dict(self) -> dict:
        return {k: v for k, v in asdict(self).items() if v}


@dataclass
class ClientQuestion:
    """An actionable question for the client to fill a knowledge gap."""
    id: str
    gap_id: str
    question: str
    category: str
    priority: str
    context: str = ""

    def to_dict(self) -> dict:
        return {k: v for k, v in asdict(self).items() if v}


@dataclass
class GapReport:
    """Complete gap analysis report."""
    generated_at: str = ""
    client: str = ""
    structural_gaps: list[KnowledgeGap] = field(default_factory=list)
    questions: list[ClientQuestion] = field(default_factory=list)

    @property
    def summary(self) -> dict:
        by_type: dict[str, int] = {}
        by_severity: dict[str, int] = {}
        for g in self.structural_gaps:
            by_type[g.type] = by_type.get(g.type, 0) + 1
            by_severity[g.severity] = by_severity.get(g.severity, 0) + 1
        return {
            "total_structural_gaps": len(self.structural_gaps),
            "total_questions": len(self.questions),
            "by_type": dict(sorted(by_type.items())),
            "by_severity": dict(sorted(by_severity.items())),
            "high_priority": by_severity.get("high", 0),
        }

    def to_dict(self) -> dict:
        return {
            "meta": {
                "generated_at": self.generated_at,
                "client": self.client,
                **self.summary,
            },
            "structural_gaps": [g.to_dict() for g in self.structural_gaps],
            "questions": [q.to_dict() for q in self.questions],
        }
