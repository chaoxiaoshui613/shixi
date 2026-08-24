"""doc2geo MCP Server — standalone knowledge graph and vector database query layer.

Zero coupling to the doc2geo pipeline. Connects directly to Neo4j and Milvus.

Usage:
  stdio (local):   python server.py
  SSE (remote):    python server.py --transport sse --port 8765
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any


# --------------------------------------------------------------------------- #
#  Connection config (fixed, no .env needed)                                   #
# --------------------------------------------------------------------------- #

NEO4J_URI = os.environ.get("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
NEO4J_USER = os.environ.get("DOC2GEO_NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.environ.get("DOC2GEO_NEO4J_PASSWORD", "zhangxun123")

MILVUS_HOST = os.environ.get("DOC2GEO_MILVUS_HOST", "192.168.77.187")
MILVUS_PORT = os.environ.get("DOC2GEO_MILVUS_PORT", "19530")

# 嵌入模型：可以是 HuggingFace repo 名（如 BAAI/bge-base-zh）
# 也可以是本地路径（如 Windows 缓存路径）
EMBEDDING_MODEL = os.environ.get(
    "DOC2GEO_EMBEDDING_MODEL",
    "BAAI/bge-base-zh",
)


# --------------------------------------------------------------------------- #
#  Connection managers (lazy init)                                             #
# --------------------------------------------------------------------------- #

_neo4j_driver = None
_milvus_collection_cache: dict[str, Any] = {}
_embedding_model = None


def _get_neo4j_driver():
    global _neo4j_driver
    if _neo4j_driver is not None:
        return _neo4j_driver
    from neo4j import GraphDatabase
    _neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    return _neo4j_driver


def _get_embedding_model():
    global _embedding_model
    if _embedding_model is not None:
        return _embedding_model
    from sentence_transformers import SentenceTransformer
    _embedding_model = SentenceTransformer(EMBEDDING_MODEL)
    return _embedding_model


def _get_milvus_collection(collection_name: str):
    if collection_name in _milvus_collection_cache:
        return _milvus_collection_cache[collection_name]
    from pymilvus import connections, Collection, utility
    if not connections.has_connection("default"):
        connections.connect(host=MILVUS_HOST, port=MILVUS_PORT)
    if not utility.has_collection(collection_name):
        raise ValueError(f"Milvus collection '{collection_name}' does not exist")
    collection = Collection(collection_name)
    collection.load()
    _milvus_collection_cache[collection_name] = collection
    return collection


# --------------------------------------------------------------------------- #
#  Helpers                                                                     #
# --------------------------------------------------------------------------- #

_BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："


def _parse_observations(raw: str) -> list[str]:
    """Parse the observations field stored in Neo4j (JSON array or plain text)."""
    if not raw:
        return []
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return [str(item) for item in parsed]
        return [str(parsed)]
    except (json.JSONDecodeError, TypeError):
        return [raw]


def _query_terms(query: str) -> list[str]:
    raw_terms = re.findall(r"[\u4e00-\u9fffA-Za-z0-9]+", query.lower())
    terms = set()
    for term in raw_terms:
        if len(term) >= 2:
            terms.add(term)
        if re.search(r"[\u4e00-\u9fff]", term) and len(term) >= 4:
            for size in (2, 3, 4):
                for i in range(0, len(term) - size + 1):
                    terms.add(term[i:i + size])
    return sorted(terms, key=len, reverse=True)


# --------------------------------------------------------------------------- #
#  MCP server                                                                  #
# --------------------------------------------------------------------------- #

def create_server():
    from fastmcp import FastMCP

    mcp = FastMCP("doc2geo-knowledge")

    # --- Tool 1: list_clients ---------------------------------------------- #

    @mcp.tool()
    def list_clients() -> str:
        """List all available client knowledge graphs in Neo4j.

        Queries the Neo4j database for distinct client_id values.
        Each client_id represents one company/project with its own
        knowledge graph (entities + edges) and vector database collection.

        Returns:
            JSON array of client objects with client_id, entity_count,
            and edge_count fields.
        """
        driver = _get_neo4j_driver()
        with driver.session() as session:
            clients = []
            for record in session.run(
                "MATCH (n:Entity) "
                "WITH n.client_id AS cid, count(n) AS entities "
                "OPTIONAL MATCH (:Entity {client_id: cid})-[r:RELATION {client_id: cid}]->"
                "(:Entity {client_id: cid}) "
                "RETURN cid AS client_id, entities AS entity_count, count(r) AS edge_count "
                "ORDER BY client_id"
            ):
                cid = record["client_id"]
                if not cid:
                    continue
                clients.append({
                    "client_id": cid,
                    "entity_count": record["entity_count"],
                    "edge_count": record["edge_count"],
                })
            return json.dumps(clients, ensure_ascii=False, indent=2)

    # --- Tool 2: get_client_summary ---------------------------------------- #

    @mcp.tool()
    def get_client_summary(client_id: str) -> str:
        """Get a statistical summary of a client's knowledge graph in Neo4j.

        Args:
            client_id: The client identifier (e.g., 'tailntail_8_14_2').

        Returns:
            JSON object with entity_count, edge_count, type distributions,
            top connected entities, and isolated entity count.
        """
        driver = _get_neo4j_driver()
        with driver.session() as session:
            entity_count = session.run(
                "MATCH (n:Entity {client_id: $cid}) RETURN count(n) AS c",
                cid=client_id,
            ).single()["c"]

            if entity_count == 0:
                return json.dumps({
                    "client_id": client_id,
                    "error": f"No entities found for client_id='{client_id}'.",
                }, ensure_ascii=False)

            edge_count = session.run(
                "MATCH (:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                "(:Entity {client_id: $cid}) RETURN count(r) AS c",
                cid=client_id,
            ).single()["c"]

            type_dist = {}
            for record in session.run(
                "MATCH (n:Entity {client_id: $cid}) "
                "RETURN n.type AS t, count(*) AS c ORDER BY c DESC",
                cid=client_id,
            ):
                type_dist[record["t"] or "unknown"] = record["c"]

            rel_dist = {}
            for record in session.run(
                "MATCH (:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                "(:Entity {client_id: $cid}) "
                "RETURN r.relation_type AS t, count(*) AS c ORDER BY c DESC",
                cid=client_id,
            ):
                rel_dist[record["t"] or "unknown"] = record["c"]

            top_entities = []
            for record in session.run(
                "MATCH (n:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]-() "
                "RETURN n.name AS name, n.type AS type, count(r) AS degree "
                "ORDER BY degree DESC LIMIT 15",
                cid=client_id,
            ):
                top_entities.append({
                    "name": record["name"],
                    "type": record["type"],
                    "degree": record["degree"],
                })

            isolated_count = session.run(
                "MATCH (n:Entity {client_id: $cid}) "
                "WHERE NOT (n)-[:RELATION {client_id: $cid}]-() "
                "RETURN count(n) AS c",
                cid=client_id,
            ).single()["c"]

            ai_edges = 0
            ai_verdicts = {}
            ai_result = session.run(
                "MATCH (:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                "(:Entity {client_id: $cid}) "
                "WHERE r.confidence = 'ai_generated' RETURN count(r) AS c",
                cid=client_id,
            ).single()
            if ai_result:
                ai_edges = ai_result["c"]
                if ai_edges > 0:
                    for record in session.run(
                        "MATCH (:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                        "(:Entity {client_id: $cid}) "
                        "WHERE r.confidence = 'ai_generated' "
                        "RETURN r.audit_verdict AS v, count(*) AS c ORDER BY c DESC",
                        cid=client_id,
                    ):
                        verdict = record["v"] or "pending"
                        ai_verdicts[verdict] = record["c"]

            avg_degree = round(edge_count * 2 / max(1, entity_count), 1)

            return json.dumps({
                "client_id": client_id,
                "entity_count": entity_count,
                "edge_count": edge_count,
                "avg_degree": avg_degree,
                "entity_types": type_dist,
                "relation_types": rel_dist,
                "top_entities": top_entities,
                "isolated_entity_count": isolated_count,
                "ai_generated_edges": ai_edges,
                "ai_edge_verdicts": ai_verdicts,
            }, ensure_ascii=False, indent=2)

    # --- Tool 3: query_kg -------------------------------------------------- #

    @mcp.tool()
    def query_kg(
        client_id: str,
        keywords: str,
        limit: int = 10,
        include_relations: bool = True,
    ) -> str:
        """Query the Neo4j knowledge graph by keywords.

        Searches for entities whose name contains any of the keywords
        (case-insensitive). Returns entity details, observations, and
        their relationships in the knowledge graph.

        Args:
            client_id: The client identifier.
            keywords: Space or comma separated keywords to search entity names.
                      e.g., 'CPaaS 短信 语音' matches entities containing
                      any of these terms.
            limit: Maximum number of entities to return (default 10).
            include_relations: Whether to include relationship details
                               for each matched entity (default true).

        Returns:
            JSON object with matched entities, their observations, and
            their relationships (direction, relation type, connected entity,
            confidence, source file, context).
        """
        driver = _get_neo4j_driver()
        terms = [t.strip() for t in re.split(r"[\s,，、;；]+", keywords) if t.strip()]
        if not terms:
            return json.dumps({"error": "No valid keywords provided."}, ensure_ascii=False)

        with driver.session() as session:
            conditions = " OR ".join(
                ["toLower(n.name) CONTAINS toLower($term_" + str(i) + ")"
                 for i in range(len(terms))]
            )
            params = {f"term_{i}": term for i, term in enumerate(terms)}
            params["cid"] = client_id
            params["limit"] = limit

            entities = []
            for record in session.run(
                f"MATCH (n:Entity {{client_id: $cid}}) "
                f"WHERE {conditions} "
                f"RETURN n.id AS id, n.name AS name, n.type AS type, "
                f"n.observations AS observations "
                f"LIMIT $limit",
                **params,
            ):
                entities.append({
                    "id": record["id"],
                    "name": record["name"],
                    "type": record["type"],
                    "observations": _parse_observations(record["observations"]),
                })

            if not include_relations or not entities:
                return json.dumps({
                    "client_id": client_id,
                    "keywords": keywords,
                    "matched_count": len(entities),
                    "entities": entities,
                }, ensure_ascii=False, indent=2)

            entity_ids = [e["id"] for e in entities]
            relations_by_entity: dict[str, list[dict]] = {eid: [] for eid in entity_ids}

            # Outgoing relationships
            for record in session.run(
                "MATCH (s:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                "(t:Entity {client_id: $cid}) "
                "WHERE s.id IN $ids "
                "RETURN s.id AS source_id, "
                "r.relation_type AS relation, r.confidence AS confidence, "
                "r.source_file AS source_file, r.context AS context, "
                "t.name AS target_name, t.type AS target_type "
                "LIMIT 200",
                cid=client_id,
                ids=entity_ids,
            ):
                src = record["source_id"]
                if src in relations_by_entity:
                    relations_by_entity[src].append({
                        "direction": "outgoing",
                        "relation": record["relation"],
                        "confidence": record["confidence"],
                        "source_file": record["source_file"] or "",
                        "context": record["context"] or "",
                        "target_entity": record["target_name"],
                        "target_type": record["target_type"],
                    })

            # Incoming relationships
            for record in session.run(
                "MATCH (s:Entity {client_id: $cid})-[r:RELATION {client_id: $cid}]->"
                "(t:Entity {client_id: $cid}) "
                "WHERE t.id IN $ids "
                "RETURN t.id AS target_id, "
                "r.relation_type AS relation, r.confidence AS confidence, "
                "r.source_file AS source_file, r.context AS context, "
                "s.name AS source_name, s.type AS source_type "
                "LIMIT 200",
                cid=client_id,
                ids=entity_ids,
            ):
                tgt = record["target_id"]
                if tgt in relations_by_entity:
                    relations_by_entity[tgt].append({
                        "direction": "incoming",
                        "relation": record["relation"],
                        "confidence": record["confidence"],
                        "source_file": record["source_file"] or "",
                        "context": record["context"] or "",
                        "source_entity": record["source_name"],
                        "source_type": record["source_type"],
                    })

            for entity in entities:
                entity["relations"] = relations_by_entity.get(entity["id"], [])

            return json.dumps({
                "client_id": client_id,
                "keywords": keywords,
                "matched_count": len(entities),
                "entities": entities,
            }, ensure_ascii=False, indent=2)

    # --- Tool 4: search_rag ------------------------------------------------ #

    @mcp.tool()
    def search_rag(
        client_id: str,
        query: str,
        top_k: int = 10,
    ) -> str:
        """Search the Milvus vector database for relevant text passages.

        Uses semantic similarity (BGE embedding + cosine search + keyword rerank)
        to find the most relevant document sections from the client's RAG
        collection. Results include source file, heading, page number, and
        full text content.

        Args:
            client_id: The client identifier. The Milvus collection is named
                       '{client_id}_rag'.
            query: Natural language query describing what you want to find.
                   e.g., '产品的UVC杀菌技术' or 'company certification list'.
            top_k: Number of top results to return (default 10).

        Returns:
            JSON object with result_count and a results array. Each result
            has score, vector_score, source_file, heading, page_number, text.
        """
        model = _get_embedding_model()
        collection_name = f"{client_id}_rag"
        collection = _get_milvus_collection(collection_name)

        q_vec = model.encode(
            _BGE_QUERY_PREFIX + query,
            normalize_embeddings=True,
        )

        candidate_k = max(top_k * 3, 30)
        results = collection.search(
            data=[q_vec.tolist()],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 64}},
            limit=candidate_k,
            output_fields=["source_file", "heading", "page_number", "text"],
        )

        terms = _query_terms(query)
        reranked = []
        for hit in results[0]:
            heading = (hit.entity.get("heading", "") or "").lower()
            text = (hit.entity.get("text", "") or "").lower()
            source_file = (hit.entity.get("source_file", "") or "").lower()
            base_score = float(hit.score)
            boost = 0.0

            if query.lower() in heading:
                boost += 0.12
            if query.lower() in text:
                boost += 0.08

            for term in terms:
                if term in heading:
                    boost += 0.03
                elif term in text:
                    boost += 0.015
                elif term in source_file:
                    boost += 0.01

            reranked.append((base_score + min(boost, 0.25), hit))

        reranked.sort(key=lambda item: item[0], reverse=True)

        output = []
        for score, hit in reranked[:top_k]:
            output.append({
                "score": round(score, 4),
                "vector_score": round(float(hit.score), 4),
                "source_file": hit.entity.get("source_file", ""),
                "heading": hit.entity.get("heading", ""),
                "page_number": hit.entity.get("page_number", 0),
                "text": hit.entity.get("text", ""),
            })

        return json.dumps({
            "client_id": client_id,
            "query": query,
            "result_count": len(output),
            "results": output,
        }, ensure_ascii=False, indent=2)

    return mcp


# --------------------------------------------------------------------------- #
#  Entry point                                                                 #
# --------------------------------------------------------------------------- #

def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="doc2geo MCP Server (standalone)")
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse", "http"],
        default="stdio",
        help="Transport protocol (stdio for local, sse/http for remote)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Port for SSE/HTTP transport (default: 8765)",
    )
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host for SSE/HTTP transport (default: 0.0.0.0)",
    )
    args = parser.parse_args()

    # FastMCP 3.x reads host/port from environment variables
    os.environ["FASTMCP_HOST"] = args.host
    os.environ["FASTMCP_PORT"] = str(args.port)

    mcp = create_server()

    mcp.run(transport=args.transport)


if __name__ == "__main__":
    main()
