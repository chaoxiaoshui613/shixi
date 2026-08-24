"""
Knowledge Graph Visualization Server — FastAPI backend for Neo4j-powered graph UI.

Pipeline:
---------
startup: connect to Neo4j via Bolt
    ↓
GET /               → serve kg_viewer.html (D3.js frontend)
GET /api/stats      → graph statistics (entity/relation counts, type distribution)
GET /api/entities   → paginated entity search with name/type filter
GET /api/graph      → subgraph extraction (full sampled or centered neighborhood)
GET /api/entity/{id}→ entity detail with incoming/outgoing relationships
GET /api/neighbors  → direct neighbors for graph expansion

Key design decisions:
---------------------
- **Thin backend**: all AI logic lives in Python pipelines; this server is pure I/O.
- **Neo4j as source of truth**: reads directly from Neo4j, not from JSON files.
- **Two graph modes**:
    - Centered: neighborhood of a selected entity (depth 1 or 2 hops)
    - Full sampled: top-N most connected nodes when no center is given
- **Depth semantics**:
    - depth=1: center node + its direct neighbors (1-2 hop Cypher)
    - depth=2: paths up to 3 hops from center
- **Fallback query**: if complex neighborhood query returns empty, falls back to
  a simpler OPTIONAL MATCH pattern to ensure the center node is always visible.
- **__text__ filtering**: edges targeting __text__ (virtual definition placeholder)
  are excluded from graph output.
"""
from __future__ import annotations

import argparse
import json
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse, JSONResponse
from neo4j import GraphDatabase

from ingest.pipeline import load_dotenv

# Global Neo4j driver, initialized on startup via lifespan event
_driver = None


def get_driver():
    """Return the global Neo4j driver instance."""
    return _driver


def neo4j_session():
    """Get a new session from the global driver."""
    return get_driver().session()


@asynccontextmanager
async def lifespan(app):
    """Initialize Neo4j driver on startup, close on shutdown."""
    global _driver
    _driver = GraphDatabase.driver(app.state.neo4j_uri, auth=(app.state.neo4j_user, app.state.neo4j_password))
    yield
    if _driver:
        _driver.close()


app = FastAPI(title="Knowledge Graph Viewer", lifespan=lifespan)


def _client_id(client_id: str | None = None) -> str:
    return client_id or getattr(app.state, "client_id", "")


def _matching_observation(raw_observations: str | None, query: str) -> str:
    """Return the first observation containing the query for search-result context."""
    if not query or not raw_observations:
        return ""

    try:
        observations = json.loads(raw_observations)
    except (TypeError, json.JSONDecodeError):
        observations = [raw_observations]

    if not isinstance(observations, list):
        observations = [observations]

    needle = query.casefold()
    for observation in observations:
        text = str(observation).strip()
        if needle in text.casefold():
            return text
    return ""


@app.get("/", response_class=HTMLResponse)
async def index():
    """Serve the D3.js frontend (kg_viewer.html)."""
    html_path = Path(__file__).resolve().parent / "kg_viewer.html"
    return HTMLResponse(html_path.read_text(encoding="utf-8"))


@app.get("/api/clients")
async def get_clients():
    """List client IDs currently available in Neo4j."""
    default_client_id = _client_id("")
    with neo4j_session() as session:
        rows = session.run(
            "MATCH (n:Entity) "
            "WHERE n.client_id IS NOT NULL AND n.client_id <> '' "
            "RETURN n.client_id AS client_id, count(n) AS entity_count "
            "ORDER BY client_id"
        )
        clients = [{"clientId": r["client_id"], "entityCount": r["entity_count"]} for r in rows]
    return {"defaultClientId": default_client_id, "clients": clients}


@app.delete("/api/clients/{client_id}")
async def delete_client(client_id: str):
    """Delete all entities and relations for a given client_id."""
    if not client_id:
        return JSONResponse(status_code=400, content={"error": "client_id is required"})

    with neo4j_session() as session:
        ent_count = session.run(
            "MATCH (n:Entity {client_id: $cid}) RETURN count(n) AS c",
            {"cid": client_id},
        ).single()["c"]
        rel_count = session.run(
            "MATCH ()-[r]->() WHERE r.client_id = $cid RETURN count(r) AS c",
            {"cid": client_id},
        ).single()["c"]

        session.run(
            "MATCH ()-[r]->() WHERE r.client_id = $cid DELETE r",
            {"cid": client_id},
        )
        session.run(
            "MATCH (n:Entity {client_id: $cid}) DELETE n",
            {"cid": client_id},
        )

    return {
        "deleted": True,
        "client_id": client_id,
        "entities_removed": ent_count,
        "relations_removed": rel_count,
    }


@app.get("/api/stats")
async def get_stats(client_id: str = Query("", description="Client ID override")):
    """Get basic graph statistics."""
    cid = _client_id(client_id)
    with neo4j_session() as session:
        entity_count = session.run(
            "MATCH (n:Entity {client_id: $client_id}) RETURN count(n) AS c",
            client_id=cid,
        ).single()["c"]
        relation_count = session.run(
            "MATCH (:Entity {client_id: $client_id})-[r {client_id: $client_id}]->"
            "(:Entity {client_id: $client_id}) RETURN count(r) AS c",
            client_id=cid,
        ).single()["c"]
        type_counts = session.run(
            "MATCH (n:Entity {client_id: $client_id}) "
            "RETURN n.type AS type, count(n) AS cnt ORDER BY cnt DESC",
            client_id=cid,
        )
        types = [{"type": r["type"], "count": r["cnt"]} for r in type_counts]
    return {"clientId": cid, "entityCount": entity_count, "relationCount": relation_count, "types": types}


@app.get("/api/entities")
async def search_entities(
    q: str = Query("", description="Search entity name, ID, type, or observations"),
    type_filter: str = Query("", description="Filter by entity type"),
    limit: int = Query(50, description="Max results"),
    offset: int = Query(0, description="Offset for pagination"),
    client_id: str = Query("", description="Client ID override"),
):
    """Search entities and their stored observations with an optional type filter."""
    cid = _client_id(client_id)
    with neo4j_session() as session:
        if q:
            query = (
                "MATCH (n:Entity {client_id: $client_id}) "
                "WHERE (toLower(coalesce(n.name, '')) CONTAINS toLower($q) "
                "OR toLower(coalesce(n.id, '')) CONTAINS toLower($q) "
                "OR toLower(coalesce(n.type, '')) CONTAINS toLower($q) "
                "OR toLower(coalesce(n.observations, '')) CONTAINS toLower($q)) "
            )
            params = {"q": q, "client_id": cid}
            if type_filter:
                query += "AND n.type = $type "
                params["type"] = type_filter
            query += "RETURN n.id AS id, n.name AS name, n.type AS type, n.observations AS observations "
            query += "ORDER BY n.name SKIP $offset LIMIT $limit"
            params["offset"] = offset
            params["limit"] = limit
        else:
            query = "MATCH (n:Entity {client_id: $client_id}) "
            params = {"client_id": cid}
            if type_filter:
                query += "WHERE n.type = $type "
                params["type"] = type_filter
            query += "RETURN n.id AS id, n.name AS name, n.type AS type, n.observations AS observations "
            query += "ORDER BY n.name SKIP $offset LIMIT $limit"
            params["offset"] = offset
            params["limit"] = limit

        results = session.run(query, params)
        entities = []
        for r in results:
            obs = r["observations"] or "[]"
            matched_fields = []
            needle = q.casefold()
            if needle:
                if needle in str(r["name"] or "").casefold():
                    matched_fields.append("name")
                if needle in str(r["id"] or "").casefold():
                    matched_fields.append("id")
                if needle in str(r["type"] or "").casefold():
                    matched_fields.append("type")
            matched_observation = _matching_observation(obs, q)
            if matched_observation:
                matched_fields.append("observation")
            entities.append({
                "id": r["id"],
                "name": r["name"],
                "type": r["type"],
                "observations": obs,
                "matchedFields": matched_fields,
                "matchedObservation": matched_observation,
            })
    return {"entities": entities, "total": len(entities)}


@app.get("/api/graph")
async def get_graph(
    center: str = Query(None, description="Center entity id (optional)"),
    depth: int = Query(1, ge=1, le=2, description="Neighborhood depth (1 or 2)"),
    limit: int = Query(300, ge=10, le=1000, description="Max nodes to return"),
    client_id: str = Query("", description="Client ID override"),
):
    """Get graph data (full sampled or centered neighborhood).

    Two modes:
    ----------
    - Centered (center provided): extract neighborhood of a specific entity.
      depth=1 → center + direct neighbors (via (n)-[r]-(m) pattern)
      depth=2 → paths up to 3 hops from center
    - Full sampled (no center): return top-N most connected nodes as a representative sample.
    """
    cid = _client_id(client_id)
    with neo4j_session() as session:
        if center:
            # --- Centered neighborhood query ---
            # depth=1: center node + neighbors within 2 hops, with edges connecting them
            # depth=2: variable-length path up to 3 hops, unwind nodes/relationships
            if depth == 1:
                query = (
                    "MATCH path = (c:Entity {client_id: $client_id, id: $center})-[*1..2]-(n:Entity {client_id: $client_id}) "
                    "UNWIND relationships(path) AS r "
                    "WITH DISTINCT c, n, r "
                    "RETURN n, r, c LIMIT $limit"
                )
            else:
                query = (
                    "MATCH path = (c:Entity {client_id: $client_id, id: $center})-[*1..3]-(n:Entity {client_id: $client_id}) "
                    "WITH DISTINCT nodes(path) AS ns, relationships(path) AS rs "
                    "UNWIND ns AS n UNWIND rs AS r "
                    "WITH DISTINCT n, r LIMIT $limit "
                    "RETURN n, r"
                )
            results = session.run(query, {"center": center, "limit": limit, "client_id": cid})
        else:
            # --- Full sampled query ---
            # Select top-N most connected nodes, collect them, then
            # get their outgoing edges (only among the top-N set).
            query = (
                "MATCH (n:Entity {client_id: $client_id})-[r]-(m:Entity {client_id: $client_id}) "
                "WITH n, count(r) AS degree "
                "ORDER BY degree DESC LIMIT $limit "
                "WITH collect(n) AS top_nodes "
                "UNWIND top_nodes AS n "
                "OPTIONAL MATCH (n)-[r]->(m:Entity {client_id: $client_id}) "
                "WHERE m IN top_nodes "
                "RETURN n, r, m"
            )
            results = session.run(query, {"limit": limit, "client_id": cid})

        # --- Collect unique nodes and edges ---
        # Deduplicate nodes by id, edges by (source, target, type)
        nodes_map = {}
        edges_list = []
        seen_edges = set()

        for record in results:
            # Process nodes (n=neighbor, m=edge target, c=center)
            for key in ["n", "m", "c"]:
                node = record.get(key)
                if node is not None:
                    nid = node.get("id") or node.get("name")
                    if nid and nid not in nodes_map:
                        nodes_map[nid] = {
                            "id": nid,
                            "name": node.get("name", nid),
                            "type": node.get("type", "unknown"),
                            "observations": node.get("observations", "[]"),
                        }

            # Process edges
            rel = record.get("r")
            if rel is not None:
                start_node = rel.start_node
                end_node = rel.end_node
                sid = start_node.get("id") if hasattr(start_node, 'get') else None
                eid_attr = end_node.get("id") if hasattr(end_node, 'get') else None

                # Try getting properties
                props_ok = False
                try:
                    props = dict(rel)
                    sid_val = props.get("source") or sid
                    tid_val = props.get("target") or eid_attr
                    rel_type = props.get("relation_type", str(type(rel).__name__))
                    props_ok = True
                except Exception:
                    rel_type = rel.type
                    sid_val = sid
                    tid_val = eid_attr

                if sid_val and tid_val and sid_val != "__text__" and tid_val != "__text__":
                    edge_key = (sid_val, tid_val, rel_type)
                    if edge_key not in seen_edges:
                        seen_edges.add(edge_key)
                        edges_list.append({
                            "source": sid_val,
                            "target": tid_val,
                            "type": rel_type,
                            "confidence": props.get("confidence", "medium") if props_ok else "medium",
                        })

        # --- Fallback query ---
        # If the complex graph query returned empty (e.g. isolated center node),
        # fall back to a simpler OPTIONAL MATCH to ensure the center is visible
        # and at least its direct edges are shown.
        if not nodes_map and center:
            simple_query = (
                "MATCH (n:Entity {client_id: $client_id, id: $center}) "
                "OPTIONAL MATCH (n)-[r]->(m:Entity {client_id: $client_id}) "
                "OPTIONAL MATCH (k:Entity {client_id: $client_id})-[r2]->(n) "
                "RETURN n, r, m, k, r2 LIMIT 100"
            )
            simple_results = session.run(simple_query, {"center": center, "client_id": cid})
            for record in simple_results:
                for key in ["n", "m", "k"]:
                    node = record.get(key)
                    if node is not None:
                        try:
                            nid = node["id"]
                            if nid not in nodes_map:
                                nodes_map[nid] = {
                                    "id": nid,
                                    "name": node.get("name", nid),
                                    "type": node.get("type", "unknown"),
                                    "observations": node.get("observations", "[]"),
                                }
                        except (TypeError, KeyError):
                            pass
                for key in ["r", "r2"]:
                    rel = record.get(key)
                    if rel is not None:
                        try:
                            props = dict(rel)
                            sid_val = props.get("source") or rel.start_node.get("id")
                            tid_val = props.get("target") or rel.end_node.get("id")
                            rel_type = props.get("relation_type", str(rel.type))
                            if sid_val and tid_val and sid_val != "__text__" and tid_val != "__text__":
                                edge_key = (sid_val, tid_val, rel_type)
                                if edge_key not in seen_edges:
                                    seen_edges.add(edge_key)
                                    edges_list.append({
                                        "source": sid_val,
                                        "target": tid_val,
                                        "type": rel_type,
                                        "confidence": props.get("confidence", "medium"),
                                    })
                        except Exception:
                            pass

        # Build edges using node IDs from nodes_map
        valid_edges = [e for e in edges_list if e["source"] in nodes_map and e["target"] in nodes_map]

    return {"nodes": list(nodes_map.values()), "edges": valid_edges}


@app.get("/api/entity/{entity_id}")
async def get_entity_detail(entity_id: str, client_id: str = Query("", description="Client ID override")):
    """Get full detail of an entity and its direct relationships."""
    cid = _client_id(client_id)
    with neo4j_session() as session:
        result = session.run(
            "MATCH (n:Entity {client_id: $client_id, id: $id}) "
            "OPTIONAL MATCH (n)-[r]->(m:Entity {client_id: $client_id}) "
            "OPTIONAL MATCH (k:Entity {client_id: $client_id})-[r2]->(n) "
            "RETURN n, collect(DISTINCT {rel: r, target: m}) AS outgoing, "
            "collect(DISTINCT {rel: r2, source: k}) AS incoming",
            {"id": entity_id, "client_id": cid}
        )
        record = result.single()
        if not record:
            return {"error": "Entity not found"}

        node = record["n"]
        outgoing = []
        for item in (record["outgoing"] or []):
            rel = item.get("rel")
            target = item.get("target")
            if rel and target:
                try:
                    props = dict(rel)
                    outgoing.append({
                        "relation": props.get("relation_type", str(rel.type)),
                        "confidence": props.get("confidence", ""),
                        "context": props.get("context", ""),
                        "source_file": props.get("source_file", ""),
                        "target_id": target.get("id"),
                        "target_name": target.get("name"),
                        "target_type": target.get("type"),
                    })
                except Exception:
                    pass

        incoming = []
        for item in (record["incoming"] or []):
            rel = item.get("rel")
            source = item.get("source")
            if rel and source:
                try:
                    props = dict(rel)
                    incoming.append({
                        "relation": props.get("relation_type", str(rel.type)),
                        "confidence": props.get("confidence", ""),
                        "context": props.get("context", ""),
                        "source_file": props.get("source_file", ""),
                        "source_id": source.get("id"),
                        "source_name": source.get("name"),
                        "source_type": source.get("type"),
                    })
                except Exception:
                    pass

        return {
            "id": node["id"],
            "name": node["name"],
            "type": node["type"],
            "observations": node.get("observations", "[]"),
            "outgoing": outgoing,
            "incoming": incoming,
        }


@app.get("/api/neighbors")
async def get_neighbors(
    entity_id: str,
    client_id: str = Query("", description="Client ID override"),
):
    """Get direct neighbors of an entity for graph expansion."""
    cid = _client_id(client_id)
    with neo4j_session() as session:
        results = session.run(
            "MATCH (n:Entity {client_id: $client_id, id: $id})-[r]-(m:Entity {client_id: $client_id}) "
            "RETURN n.id AS source_id, m.id AS target_id, m.name AS target_name, "
            "m.type AS target_type, properties(r) AS rel_props "
            "LIMIT 50",
            {"id": entity_id, "client_id": cid}
        )
        nodes = set()
        edges = []
        for r in results:
            nodes.add(r["source_id"])
            nodes.add(r["target_id"])
            rel_props = r["rel_props"] or {}
            edges.append({
                "source": r["source_id"],
                "target": r["target_id"],
                "type": rel_props.get("relation_type", "related"),
            })

        node_details = session.run(
            "MATCH (n:Entity {client_id: $client_id}) WHERE n.id IN $ids "
            "RETURN n.id AS id, n.name AS name, n.type AS type",
            {"ids": list(nodes), "client_id": cid}
        )
        node_list = [{"id": r["id"], "name": r["name"], "type": r["type"]} for r in node_details]

    return {"nodes": node_list, "edges": edges}


def main():
    parser = argparse.ArgumentParser(description="Knowledge Graph Visualization Server")
    parser.add_argument("--env-file", default=".env", help="Pipeline .env path")
    parser.add_argument("--uri", default=None, help="Neo4j Bolt URI")
    parser.add_argument("--user", default=None, help="Neo4j username")
    parser.add_argument("--password", default=None, help="Neo4j password")
    parser.add_argument("--client-dir", default=None, help="Client directory; last path segment is used as client_id")
    parser.add_argument("--client-id", default="", help="Client ID for logical isolation")
    parser.add_argument("--host", default="0.0.0.0", help="Server host")
    parser.add_argument("--port", type=int, default=8222, help="Server port")
    args = parser.parse_args()

    load_dotenv(Path(args.env_file).resolve())
    app.state.neo4j_uri = args.uri or os.environ.get("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
    app.state.neo4j_user = args.user or os.environ.get("DOC2GEO_NEO4J_USER", "neo4j")
    app.state.neo4j_password = args.password or os.environ.get("DOC2GEO_NEO4J_PASSWORD")
    client_dir = args.client_dir or os.environ.get("DOC2GEO_CLIENT_DIR")
    app.state.client_id = args.client_id or (Path(client_dir).name if client_dir else "")
    if not app.state.neo4j_password:
        raise ValueError("set DOC2GEO_NEO4J_PASSWORD in .env or pass --password")
    if not app.state.client_id:
        raise ValueError("set DOC2GEO_CLIENT_DIR in .env or pass --client-dir/--client-id")

    import uvicorn
    print(f"🚀 Knowledge Graph Viewer starting at http://localhost:{args.port}")
    print(f"   Neo4j: {app.state.neo4j_uri}")
    print(f"   Client ID: {app.state.client_id}")
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
