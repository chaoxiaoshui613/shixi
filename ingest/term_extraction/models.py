from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class Term:
    """A single term entry in the glossary."""
    term: str
    plain: str
    category: str  # acronym | jargon | concept | product | contact
    source: str = ""
    variants: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {k: v for k, v in asdict(self).items() if v}


@dataclass
class Glossary:
    """Full glossary extracted from one or more documents."""
    generated_at: str = ""
    source_docs: list[str] = field(default_factory=list)
    terms: list[Term] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "meta": {
                "generated_at": self.generated_at,
                "source_docs": sorted(set(self.source_docs)),
                "term_count": len(self.terms),
            },
            "terms": [t.to_dict() for t in self.terms],
        }

    def merge(self, other: Glossary) -> None:
        seen = {t.term for t in self.terms}
        for t in other.terms:
            if t.term not in seen:
                self.terms.append(t)
                seen.add(t.term)
        self.source_docs.extend(other.source_docs)
