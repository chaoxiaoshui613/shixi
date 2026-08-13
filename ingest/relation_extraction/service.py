"""Relation extraction service — parse LLM output, resolve entities.

Phase 2c specific logic lives here. Heavier lifting (dedup, save, load)
is imported from fact_extraction.service.
"""

from __future__ import annotations

import json
import re

from ingest.fact_extraction.models import GraphEdge, GraphEntity
from ingest.entity_resolution import resolve_entity_reference
from ingest.fact_extraction.service import (
    dedup_edges,
    derive_term_glossary,
    load_graph,
    save_graph,
    _try_recover_json,
)


def resolve_entity(
    name: str,
    entities: list[GraphEntity],
) -> str | None:
    """4-level entity name resolution.

    1. exact match (name or id)
    2. normalized (lowercase + strip + collapse whitespace)
    3. substring (match both name and id; pick longest = most specific)
    4. character-set Jaccard similarity > 0.8

    Returns matched entity.id or None.
    """
    if not entities:
        return None

    target = name.strip()
    if not target:
        return None

    resolved = resolve_entity_reference(target, entities)
    if resolved:
        return resolved

    # Level 1: exact match on name or id
    for e in entities:
        if e.name == target or e.id == target:
            return e.id

    # Level 2: normalized
    def norm(s: str) -> str:
        return re.sub(r"\s+", "", s.lower())

    n_target = norm(target)

    for e in entities:
        if norm(e.name) == n_target:
            return e.id

    # Level 3: substring — check both name AND id, pick longest match
    best_len = 0
    best_id: str | None = None
    for e in entities:
        for candidate in (norm(e.name), norm(e.id)):
            if not candidate:
                continue
            if n_target in candidate:
                # target is narrower than candidate — only valid if
                # the candidate IS the actual name (exact match already
                # caught above) or the target is clearly a variant.  In
                # practice this direction adds noise, so we only score
                # the other direction.
                continue
            if candidate in n_target:
                # candidate is a substring of target: prefer longer = more specific
                if len(candidate) > best_len:
                    best_len = len(candidate)
                    best_id = e.id
    if best_id:
        return best_id

    # Level 4: character-set Jaccard
    def char_set(s: str) -> set[str]:
        return set(s.lower().replace(" ", ""))

    t_chars = char_set(target)
    best_score = 0.0
    best_id = None
    for e in entities:
        c_chars = char_set(e.name)
        if not t_chars or not c_chars:
            continue
        inter = len(t_chars & c_chars)
        union = len(t_chars | c_chars)
        score = inter / union if union else 0
        if score > best_score:
            best_score = score
            best_id = e.id

    return best_id if best_score > 0.8 else None


def parse_concept_relations(
    content: str,
    source_file: str = "",
    entities: list[GraphEntity] | None = None,
) -> list[GraphEdge]:
    """Parse LLM JSON response into GraphEdge list with entity resolution.

    Accepts both {"relations": [...]} and bare [...] formats.
    """
    raw = content.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        recovered = _try_recover_json(raw)
        if recovered is not None:
            data = recovered
        else:
            raise json.JSONDecodeError(
                f"Failed to parse relation JSON (first 200 chars: {raw[:200]})",
                raw, 0,
            )

    if isinstance(data, dict):
        items = data.get("relations", data.get("facts", []))
    elif isinstance(data, list):
        items = data
    else:
        return []

    edges: list[GraphEdge] = []
    skipped = 0
    for item in items:
        if not isinstance(item, dict):
            skipped += 1
            continue
        sub = (item.get("subject") or "").strip()
        rel = (item.get("relation") or item.get("predicate") or "").strip()
        obj = (item.get("object") or "").strip()
        if not sub or not rel or not obj:
            skipped += 1
            continue

        sub_id = resolve_entity(sub, entities or [])
        obj_id = resolve_entity(obj, entities or [])

        if not sub_id or not obj_id:
            skipped += 1
            continue
        if sub_id == obj_id:
            skipped += 1
            continue

        edge_id = f"{sub_id}:{rel}:{obj_id}"
        edges.append(GraphEdge(
            id=edge_id,
            source=sub_id,
            relation=rel,
            target=obj_id,
            confidence=item.get("confidence", "medium"),
            source_file=source_file,
            context=item.get("context", ""),
            category=item.get("category", "relation"),
        ))

    if skipped:
        print(f"  [WARN] {skipped} relation item(s) skipped (missing fields, unresolved entity, or self-loop)")

    return edges
