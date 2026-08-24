"""Fact extraction service layer — parse, dedup, persist, migrate.

No LLM calls here. Pure data processing:
  1. Parse LLM JSON output → GraphEdge list
  2. Dedup edges by (source, relation, target) triples
  3. Load/save KnowledgeGraph
  4. Import existing term_glossary.json → graph entities + edges
  5. Derive term_glossary.json from graph
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import date
from pathlib import Path

from ingest.entity_resolution import normalize_entity_id
from ingest.fact_extraction.models import (
    GraphEdge,
    GraphEntity,
    KnowledgeGraph,
    FACT_PREDICATES,
    HAS_DEFINITION,
    HAS_VARIANT,
)

_EVENT_TIME_KEY_RE = re.compile(
    r"(?<!\d)(?:19|20)\d{2}"
    r"(?:\s*(?:年|[./-])\s*\d{1,2}"
    r"(?:\s*(?:月|[./-])\s*\d{1,2}(?:日)?)?)?"
    r"(?!\d)|\bQ[1-4]\b",
    re.IGNORECASE,
)


def _edge_id(source: str, relation: str, target: str) -> str:
    """Deterministic edge ID from (source, relation, target) triple."""
    raw = f"{source}|{relation}|{target}"
    h = hashlib.md5(raw.encode()).hexdigest()[:8]
    safe_source = re.sub(r"[^a-zA-Z0-9_-]", "_", source)[:20]
    # If most chars were stripped (e.g. Chinese entity names), use hash-only id
    if safe_source.count("_") > len(safe_source) * 0.5:
        return h
    return f"{safe_source}--{h}"


def _try_recover_json(text: str) -> dict | list | None:
    """Attempt partial recovery of truncated JSON.

    Handles truncated responses where the LLM ran out of token budget mid-array.
    Works with any top-level key (e.g. "facts", "questions", "gaps").
    """
    # Truncated trailing string: "abc → "abc\" (close the quote)
    fixed = re.sub(r'(?<=:")([^"]*)$', r'\1"', text)
    # Truncated trailing number: ,  → remove trailing comma before end
    fixed = re.sub(r',\s*$', '', fixed.rstrip())
    try:
        return json.loads(fixed)
    except json.JSONDecodeError:
        pass

    # Try to salvage partial array: find last complete {...} in "key": [...]
    # Generic: matches any top-level key, not just "facts"
    m = re.search(r'^\s*\{\s*"(\w+)"\s*:\s*\[', fixed)
    if not m:
        return None
    key_name = m.group(1)
    rest = fixed[m.end():]
    objects = []
    depth = 0
    current = []
    for i, ch in enumerate(rest):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        current.append(ch)
        if depth == 0 and current:
            try:
                obj = json.loads("".join(current))
                if isinstance(obj, dict):
                    objects.append(obj)
            except json.JSONDecodeError:
                pass
            current = []
    if objects:
        return {key_name: objects}
    return None


def parse_llm_facts(raw_json: str, source_file: str = "") -> list[GraphEdge]:
    """Parse LLM fact extraction output into GraphEdge list.

    Accepts:
      {"facts": [...]}          — wrapped format
      [...]                     — bare array format
      ```json ... ```          — markdown code fences
    """
    cleaned = raw_json.strip()
    # Strip markdown fences
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    # Find the first JSON object or array in the response
    brace_start = cleaned.find("{")
    bracket_start = cleaned.find("[")
    start = -1
    if brace_start >= 0 and bracket_start >= 0:
        start = min(brace_start, bracket_start)
    elif brace_start >= 0:
        start = brace_start
    elif bracket_start >= 0:
        start = bracket_start

    if start > 0:
        cleaned = cleaned[start:]
    cleaned = cleaned.strip()

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        # Attempt partial recovery for truncated JSON
        # Find last complete fact object
        recovered = _try_recover_json(cleaned)
        if recovered is not None:
            data = recovered
        else:
            raise

    if isinstance(data, dict) and "facts" in data:
        entries = data["facts"]
    elif isinstance(data, list):
        entries = data
    else:
        raise ValueError(f"Unexpected JSON structure: {type(data)}")

    edges = []
    for item in entries:
        source = item.get("subject", "").strip()
        relation = item.get("predicate", "").strip()
        target = item.get("object", "").strip()
        if not source or not relation or not target or relation not in FACT_PREDICATES:
            continue

        edges.append(GraphEdge(
            id=_edge_id(source, relation, target),
            source=_normalize_entity_id(source),
            relation=relation,
            target=_normalize_entity_id(target),
            confidence=item.get("confidence", "medium"),
            source_file=source_file,
            context=item.get("context", ""),
            category=item.get("category", ""),
            raw_target=target,
        ))

    return edges


def _normalize_entity_id(raw: str) -> str:
    """Normalize a name into a consistent entity ID for dedup."""
    return normalize_entity_id(raw)


def dedup_edges(edges: list[GraphEdge]) -> list[GraphEdge]:
    """Deduplicate by (source, relation, target) triple.

    Merge strategy: keep the edge with longer context + merged source_file.
    """
    best: dict[str, GraphEdge] = {}
    for e in edges:
        key = f"{e.source}|{e.relation}|{e.target}"
        if e.relation == "has_event":
            time_match = _EVENT_TIME_KEY_RE.search(str(e.context or ""))
            if time_match:
                key = f"{key}|{time_match.group(0)}"
        if key not in best:
            best[key] = e
        else:
            existing = best[key]
            if len(e.context) > len(existing.context):
                existing.context = e.context
            if len(e.raw_target) > len(existing.raw_target):
                existing.raw_target = e.raw_target
            if e.source_file and e.source_file not in existing.source_file:
                existing.source_file = (existing.source_file + ", " + e.source_file) if existing.source_file else e.source_file
            if _confidence_rank(e.confidence) > _confidence_rank(existing.confidence):
                existing.confidence = e.confidence
    return list(best.values())


def _confidence_rank(c: str) -> int:
    return {"low": 0, "medium": 1, "high": 2}.get(c, 1)


# ——— Persistence ———

def save_graph(graph: KnowledgeGraph, client_dir: str) -> str:
    """Save canonical graph to knowledge_graph.json."""
    path = Path(client_dir) / "knowledge" / "knowledge_graph.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    graph.generated_at = str(date.today())
    path.write_text(
        json.dumps(graph.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return str(path)


def load_graph(client_dir: str) -> KnowledgeGraph | None:
    """Load existing knowledge_graph.json. Returns None if absent/corrupt."""
    path = Path(client_dir) / "knowledge" / "knowledge_graph.json"
    if not path.exists():
        return None
    try:
        return KnowledgeGraph.from_dict(json.loads(path.read_text(encoding="utf-8")))
    except Exception:
        return None


# ——— Migration from term_glossary.json ———

def import_from_glossary(client_dir: str) -> KnowledgeGraph | None:
    """Convert existing term_glossary.json into KnowledgeGraph.

    Each term → GraphEntity + has_definition edge + has_variant edges.
    """
    path = Path(client_dir) / "knowledge" / "term_glossary.json"
    if not path.exists():
        return None

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        print(f"[WARN] Corrupt term_glossary.json at {path}, skipping import")
        return None
    meta = data.get("meta", {})
    terms = data.get("terms", [])
    if not terms:
        return None

    graph = KnowledgeGraph(source_docs=meta.get("source_docs", []))

    for t in terms:
        term_name = t.get("term", "")
        eid = _normalize_entity_id(term_name)
        if not eid:
            continue

        observations = []
        plain = t.get("plain", "")
        if plain:
            observations.append(plain)
        variants = t.get("variants", [])
        if variants:
            observations.append(f"变体: {', '.join(variants)}")

        graph.add_entity(GraphEntity(
            id=eid,
            name=term_name,
            type=t.get("category", "term"),
            observations=observations,
        ))

        if plain:
            graph.add_edge(GraphEdge(
                id=_edge_id(eid, HAS_DEFINITION, "__text__"),
                source=eid,
                relation=HAS_DEFINITION,
                target="__text__",
                context=plain[:300],
                source_file=t.get("source", ""),
            ))

    return graph


# ——— Derived views ———

def derive_term_glossary(graph: KnowledgeGraph, client_dir: str) -> str:
    """Generate term_glossary.json from knowledge graph entities + edges."""
    terms = []

    for entity in graph.entities:
        if entity.type not in ("term", "concept", "product", "jargon", "acronym", "contact"):
            continue

        definition = ""
        variants = []
        source_files = set()

        for edge in graph.edges:
            if edge.source != entity.id:
                continue
            if edge.relation == HAS_DEFINITION and len(edge.context) > len(definition):
                definition = edge.context
            if edge.relation == HAS_VARIANT:
                for e2 in graph.entities:
                    if e2.id == edge.target:
                        variants.append(e2.name)
                        break
                else:
                    variants.append(edge.target)
            if edge.source_file:
                source_files.add(edge.source_file)

        variants.extend(
            alias
            for observation in entity.observations
            if observation.startswith("变体:")
            for alias in re.split(r"[,，;；/|]\s*", observation.removeprefix("变体:").strip())
            if alias.strip()
        )

        terms.append({
            "term": entity.name,
            "plain": definition or (entity.observations[0] if entity.observations else ""),
            "category": entity.type,
            "source": ", ".join(sorted(source_files)),
            "variants": list(dict.fromkeys(variants)),
        })

    out = {
        "meta": {
            "generated_at": str(date.today()),
            "source_docs": graph.source_docs,
            "term_count": len(terms),
        },
        "terms": terms,
    }

    path = Path(client_dir) / "knowledge" / "term_glossary.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(path)
