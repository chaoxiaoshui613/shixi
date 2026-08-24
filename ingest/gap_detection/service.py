"""Gap detection service — structural analysis, LLM prompt building, question generation.

No LLM calls. Pure data processing:
  1. detect_structural_gaps() — 5 programmatic rules
  2. cluster_entities() — group by type for LLM analysis
  3. build_semantic_prompts() — generate prompts per cluster
  4. generate_questions() — convert gaps to client-facing questions
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from ingest.fact_extraction.models import KnowledgeGraph, GraphEntity, GraphEdge
from ingest.fact_extraction.service import _try_recover_json
from ingest.gap_detection.models import (
    KnowledgeGap,
    ClientQuestion,
    GapReport,
    GAP_TYPES,
    SEVERITY,
    QUESTION_CATEGORIES,
)


# ——— Structural gap detection ———

def _edge_count_for(
    entity_id: str,
    edges: list[GraphEdge],
) -> int:
    """Count total edges incident to an entity (incoming + outgoing, excluding __text__)."""
    count = 0
    for e in edges:
        target_is_text = e.target == "__text__"
        if e.source == entity_id and not target_is_text:
            count += 1
        elif e.target == entity_id:
            count += 1
    return count


def _semantic_edge_count_for(
    entity_id: str,
    edges: list[GraphEdge],
) -> int:
    """Count edges excluding has_definition and has_variant."""
    count = 0
    for e in edges:
        if e.relation in ("has_definition", "has_variant"):
            continue
        target_is_text = e.target == "__text__"
        if e.source == entity_id and not target_is_text:
            count += 1
        elif e.target == entity_id:
            count += 1
    return count


def _has_variant(entity: GraphEntity, edges: list[GraphEdge]) -> bool:
    """Accept both legacy alias edges and current alias observations."""
    if any(e.source == entity.id and e.relation == "has_variant" for e in edges):
        return True
    return any(
        re.match(r"^(?:变体|别名)(?:\([^)]*\))?\s*[:：]\s*\S+", observation)
        for observation in entity.observations
    )


def _has_definition_observation(entity: GraphEntity) -> bool:
    return bool(entity.observations)


def detect_structural_gaps(graph: KnowledgeGraph) -> list[KnowledgeGap]:
    """Apply 5 programmatic rules to detect structural knowledge gaps.

    Rules:
      1. orphan_entity — entity with 0 incident edges
      2. missing_definition — entity with empty observations
      3. low_connectivity — entity with < 3 incident edges (non-text)
      4. no_semantic_relations — entity only connected via definition/variant edges
      5. missing_variant — entity with no variant/alias recorded
    """
    gaps: list[KnowledgeGap] = []
    edge_count_cache: dict[str, int] = {}
    semantic_count_cache: dict[str, int] = {}

    for entity in graph.entities:
        # Events are closed evidence records. Their intentionally small local
        # neighborhoods are not missing-knowledge signals.
        if entity.type == "event":
            continue
        eid = entity.id
        if eid not in edge_count_cache:
            edge_count_cache[eid] = _edge_count_for(eid, graph.edges)
        if eid not in semantic_count_cache:
            semantic_count_cache[eid] = _semantic_edge_count_for(eid, graph.edges)

        total_edges = edge_count_cache[eid]
        semantic_edges = semantic_count_cache[eid]
        has_obs = _has_definition_observation(entity)
        has_var = _has_variant(entity, graph.edges)

        # Rule 1: Orphan — entity with no edges AND no definition
        if total_edges == 0 and not has_obs:
            gaps.append(KnowledgeGap(
                id=f"orphan_{eid}",
                type="orphan_entity",
                severity="high",
                entity_id=eid,
                entity_name=entity.name,
                entity_type=entity.type,
                description=f"'{entity.name}' has no connections to any other entity. "
                            f"It exists as a term but lacks definition and relationships.",
                evidence="0 incident edges (excluding __text__)",
            ))
            continue

        # Rule 2: Missing definition
        if not has_obs:
            gaps.append(KnowledgeGap(
                id=f"nodef_{eid}",
                type="missing_definition",
                severity="high",
                entity_id=eid,
                entity_name=entity.name,
                entity_type=entity.type,
                description=f"'{entity.name}' has no plain-language definition.",
                evidence="Empty observations / no has_definition edge",
            ))

        # Rule 3: Low connectivity (only if not already flagged as orphan)
        if total_edges < 3:
            gaps.append(KnowledgeGap(
                id=f"lowconn_{eid}",
                type="low_connectivity",
                severity="medium",
                entity_id=eid,
                entity_name=entity.name,
                entity_type=entity.type,
                description=f"'{entity.name}' has only {total_edges} edge(s). "
                            f"Low connectivity suggests incomplete knowledge.",
                evidence=f"{total_edges} incident edges",
            ))

        # Rule 4: No semantic relations (orphans already skipped by continue)
        if semantic_edges == 0:
            gaps.append(KnowledgeGap(
                id=f"nosem_{eid}",
                type="no_semantic_relations",
                severity="medium",
                entity_id=eid,
                entity_name=entity.name,
                entity_type=entity.type,
                description=f"'{entity.name}' has {total_edges} edge(s) but only "
                            f"definition/variant — no semantic relations (e.g., provides, depends_on).",
                evidence=f"{total_edges} edges, all definition/variant type",
            ))

        # Rule 5: Missing variant
        if not has_var:
            gaps.append(KnowledgeGap(
                id=f"novar_{eid}",
                type="missing_variant",
                severity="low",
                entity_id=eid,
                entity_name=entity.name,
                entity_type=entity.type,
                description=f"'{entity.name}' has no variant or alias recorded.",
                evidence="No has_variant edge",
            ))

    return gaps


# ——— Entity clustering for LLM analysis ———

def cluster_entities(
    entities: list[GraphEntity],
    max_per_batch: int = 25,
) -> list[list[GraphEntity]]:
    """Group entities into batch clusters for LLM analysis.

    Strategy: group by type first, then batch within each type.
    This keeps related concepts together.
    """
    type_order = ["product", "concept", "acronym", "jargon", "term"]
    by_type: dict[str, list[GraphEntity]] = {}
    for e in entities:
        if e.type == "event":
            continue
        by_type.setdefault(e.type, []).append(e)

    clusters: list[list[GraphEntity]] = []
    for t in type_order:
        batch: list[GraphEntity] = []
        for e in by_type.get(t, []):
            batch.append(e)
            if len(batch) >= max_per_batch:
                clusters.append(batch)
                batch = []
        if batch:
            clusters.append(batch)

    # Remaining types not in order
    for t, ents in by_type.items():
        if t in type_order:
            continue
        batch = []
        for e in ents:
            batch.append(e)
            if len(batch) >= max_per_batch:
                clusters.append(batch)
                batch = []
        if batch:
            clusters.append(batch)

    return clusters


def build_semantic_system_prompt() -> str:
    return (
        "You are a domain knowledge gap analyst. Given a set of known entities "
        "and their extracted information, identify what important knowledge is "
        "likely missing.\n\n"
        "For each identified gap:\n"
        "1. Identify what specific information is missing\n"
        "2. Generate a specific, actionable question the subject matter expert "
        "could answer to fill this gap\n\n"
        "Focus on:\n"
        "- Technical specifications, parameters, or capabilities not captured\n"
        "- Use cases or deployment scenarios\n"
        "- Relationships to other concepts (even if the related concept isn't in the list)\n"
        "- Implementation details or architecture\n"
        "- Important attributes (pricing, versions, dependencies, etc.)\n"
        "- Industry context or standards not referenced\n\n"
        "Return ONLY valid JSON — no explanations, no markdown fences, no preamble:\n"
        '{"questions": [\n'
        '  {\n'
        '    "entity": "entity_name",\n'
        '    "category": "definition|relation|capability|use_case|architecture",\n'
        '    "question": "What specific client-facing question can fill this gap?"\n'
        '  }\n'
        "]}\n\n"
        "Be specific. Instead of 'Tell me more about X', ask 'What are the "
        "key performance metrics for X?' or 'Which products integrate with X?'"
    )


def build_cluster_prompt(
    cluster: list[GraphEntity],
    edges: list[GraphEdge],
) -> str:
    """Build a user prompt for a single entity cluster."""
    entity_ids = {e.id for e in cluster}
    lines: list[str] = []
    for e in cluster:
        obs = (e.observations[0][:200] if e.observations else "NO DEFINITION")
        lines.append(f"## {e.name} (type={e.type}, id={e.id})")
        lines.append(f"Definition: {obs}")

        rels = []
        for edge in edges:
            if edge.source == e.id and edge.target in entity_ids:
                rels.append(f"  -> {edge.relation} -> [{edge.target}]")
            elif edge.target == e.id and edge.source in entity_ids:
                rels.append(f"  <- {edge.relation} <- [{edge.source}]")
        if rels:
            lines.append("Relations to cluster entities:")
            lines.extend(rels)
        lines.append("")

    return "\n".join(lines)


# ——— Question generation ———

def generate_questions_from_gaps(gaps: list[KnowledgeGap]) -> list[ClientQuestion]:
    """Convert structural gaps into client-facing questions using templates."""
    questions: list[ClientQuestion] = []

    for gap in gaps:
        name = gap.entity_name
        qid_base = f"q_{gap.id}"

        if gap.type == "orphan_entity":
            questions.append(ClientQuestion(
                id=f"{qid_base}_def",
                gap_id=gap.id,
                question=f"请解释'{name}'的定义和基本概念。这是什么？在什么场景下使用？",
                category="definition",
                priority="high",
                context=f"Entity '{name}' has no definition or relations in the knowledge graph.",
            ))
            questions.append(ClientQuestion(
                id=f"{qid_base}_rel",
                gap_id=gap.id,
                question=f"'{name}'与系统中其他概念/产品有什么关系？它依赖于什么？什么场景会用到它？",
                category="relation",
                priority="high",
            ))

        elif gap.type == "missing_definition":
            questions.append(ClientQuestion(
                id=qid_base,
                gap_id=gap.id,
                question=f"请用简单的语言解释'{name}'是什么？（目前缺少定义）",
                category="definition",
                priority="high",
                context=f"Entity '{name}' exists but has no plain-language definition.",
            ))

        elif gap.type == "no_semantic_relations":
            questions.append(ClientQuestion(
                id=qid_base,
                gap_id=gap.id,
                question=f"'{name}'与哪些其他概念或产品有关联？它提供什么能力？依赖什么？",
                category="relation",
                priority="medium",
                context=f"Entity '{name}' only has definition/variant edges, no semantic relations.",
            ))

        elif gap.type == "low_connectivity":
            questions.append(ClientQuestion(
                id=qid_base,
                gap_id=gap.id,
                question=f"关于'{name}'还有哪些重要信息没有覆盖？它的功能、用途或相关概念是什么？",
                category="general",
                priority="medium",
                context=f"Entity '{name}' has low connectivity ({gap.evidence}).",
            ))

        elif gap.type == "missing_variant":
            questions.append(ClientQuestion(
                id=qid_base,
                gap_id=gap.id,
                question=f"'{name}'是否有其他名称、简称或别名？",
                category="definition",
                priority="low",
            ))

    return questions


def parse_semantic_questions(
    content: str,
    gap_prefix: str = "semantic",
    source_cluster: str = "",
) -> list[ClientQuestion]:
    """Parse LLM JSON response into ClientQuestion list."""
    cleaned = content.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        recovered = _try_recover_json(cleaned)
        if recovered is not None:
            data = recovered
        else:
            print(f"[WARN] parse_semantic_questions: failed to parse JSON "
                  f"(first 200 chars: {cleaned[:200]})")
            return []

    items = []
    if isinstance(data, dict):
        items = data.get("questions", data.get("gaps", []))
    elif isinstance(data, list):
        items = data
    if not items:
        return []

    questions = []
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        entity = item.get("entity", "")
        q_text = item.get("question", "")
        category = item.get("category", "general")
        if not q_text or not entity:
            continue

        questions.append(ClientQuestion(
            id=f"{gap_prefix}_{_safe_name(entity)}_{i}",
            gap_id=f"{gap_prefix}_{_safe_name(source_cluster)}",
            question=q_text,
            category=category,
            priority="medium",
            context=f"LLM-identified gap for entity '{entity}' in cluster '{source_cluster}'",
        ))

    return questions


def _safe_name(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", s)[:30].lower()


# ——— Persistence ———

def save_gap_report(report: GapReport, client_dir: str) -> str:
    """Save gap report to knowledge_gaps.json."""
    path = Path(client_dir) / "knowledge" / "knowledge_gaps.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(report.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return str(path)
