"""Knowledge Graph data models — designed for portability.

Output format maps directly to:
  - MCP Knowledge Graph: entity.name/entityType/observations → create_entities
  - Neo4j: entity.id/type/labels → node, edge.source/relation/target → relationship
  - RDF: edge.source --[relation]--> edge.target → triple

Format versioning enables future migrations.
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import date
from typing import Optional


@dataclass
class GraphEntity:
    """A node in the knowledge graph.

    Maps to MCP: name=id, entityType=type, observations=observations.
    Maps to Neo4j: CREATE (n:Entity {id, name, type, labels}).
    """
    id: str
    name: str
    type: str  # term | product | concept | organization | ...
    labels: list[str] = field(default_factory=list)
    observations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {k: v for k, v in asdict(self).items() if v}


@dataclass
class GraphEdge:
    """A directed, typed connection between two entities.

    Maps to MCP: from=source, to=target, relationType=relation.
    Maps to Neo4j: (source)-[r:RELATION {properties}]->(target).
    Maps to RDF: <source> <relation> <target> .
    """
    id: str
    source: str       # source entity ID
    relation: str     # edge type (provides, depends_on, part_of, ...)
    target: str       # target entity ID
    confidence: str = "medium"
    source_file: str = ""
    context: str = ""  #原文证据片段
    category: str = ""  # capability | requirement | architecture | ...
    raw_target: str = ""  # Fact-stage literal object before ID normalization

    def to_dict(self) -> dict:
        d = asdict(self)
        return {k: v for k, v in d.items() if v}


@dataclass
class KnowledgeGraph:
    """Canonical knowledge graph — the single source of truth.

    All extracted knowledge lives here after the terms stage. term_glossary.json
    remains the frozen entity pool produced by that stage; facts and relations
    add evidence and edges to this graph without rewriting the term pool.
    """
    format_version: str = "1.0"
    generated_at: str = ""
    source_docs: list[str] = field(default_factory=list)
    entities: list[GraphEntity] = field(default_factory=list)
    edges: list[GraphEdge] = field(default_factory=list)

    def add_entity(self, entity: GraphEntity) -> None:
        existing = {e.id for e in self.entities}
        if entity.id not in existing:
            self.entities.append(entity)

    def add_edge(self, edge: GraphEdge) -> None:
        existing = {e.id for e in self.edges}
        if edge.id not in existing:
            self.edges.append(edge)

    def to_dict(self) -> dict:
        return {
            "meta": {
                "format_version": self.format_version,
                "generated_at": self.generated_at,
                "source_docs": sorted(set(
                    part.strip() for s in self.source_docs
                    for part in s.split(",") if part.strip()
                )),
                "entity_count": len(self.entities),
                "edge_count": len(self.edges),
            },
            "entities": [e.to_dict() for e in self.entities],
            "edges": [e.to_dict() for e in self.edges],
        }

    @classmethod
    def from_dict(cls, data: dict) -> KnowledgeGraph:
        meta = data.get("meta", {})
        kg = cls(
            format_version=meta.get("format_version", "1.0"),
            generated_at=meta.get("generated_at", ""),
            source_docs=meta.get("source_docs", []),
        )
        for e in data.get("entities", []):
            kg.entities.append(GraphEntity(**e))
        for e in data.get("edges", []):
            kg.edges.append(GraphEdge(**e))
        return kg


# ——— Edge relation constants (controlled vocabulary) ———

# Phase 2a: Term definition edges
HAS_DEFINITION = "has_definition"   # term → its plain-language explanation
HAS_VARIANT = "has_variant"         # term → alternative name/alias

# Phase 2b: Fact card predicates
FACT_PREDICATES = {
    "has_attribute":  "具有静态属性、指标或描述",
    "has_event":      "发生带时间锚点的事件或状态变化",
    "provides":       "提供某项能力或功能",
    "requires":       "需要前置条件或依赖",
    "prevents":       "防御某种攻击或威胁",
    "used_in":        "应用于某个场景",
    "complies_with":  "符合某个标准或认证",
    "supports":       "支持某项技术、协议或格式",
    "has_capability": "具备某项能力",
    "certifies":      "获得某种资质或认证",
    "part_of":        "是某系统的组成部分",
    "deployed_in":    "部署在某个环境中",
    "uses":           "使用某种技术、工具或引擎",
    "has_contact":    "公开联系方式或联络入口",
}

# Phase 2c: Concept relation types
CONCEPT_RELATIONS = {
    "is_a":           "子类/特化关系",
    "part_of":        "组成部分关系",
    "depends_on":     "依赖关系",
    "enhances":       "增强/提升关系",
    "competes_with":  "竞品关系",
    "synonym_of":     "同义关系",
}
