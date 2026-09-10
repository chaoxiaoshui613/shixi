#!/usr/bin/env python
"""Combined MCP Server — Neo4j Cypher + doc2geo KG + Crawl data

将三个独立 MCP 服务合并为一个进程，共享 Neo4j / Milvus / BGE 连接。
单端口暴露所有工具，客户端一次连接即可访问全部能力。

工具列表 (13 个):
  Neo4j Cypher:
    get_schema()                        — 获取数据库 schema (标签/关系类型/属性)
    read_cypher(query, params)          — 执行只读 Cypher 查询
    write_cypher(query, params)         — 执行写入 Cypher 查询

  doc2geo 知识图谱:
    list_clients()                     — 列出所有客户知识图谱
    get_client_summary(client_id)      — 客户知识图谱统计概览
    query_kg(client_id, keywords, ...) — 按关键词查询知识图谱
    search_rag(client_id, query, ...)  — RAG 向量检索 (返回 chunk id)
    insert_rag(client_id, chunks)      — 批量插入 RAG chunk (自动建库+去重)
    delete_rag(client_id, ...)         — 删除 RAG 数据 (按 id/来源/关键词/表达式)
    export_rag(client_id, ...)         — 导出 RAG 全部 chunk 数据
    count_rag(client_id)               — RAG 条数统计 + source_file 分布

  爬取数据:
    search_crawl(company, query, ...)  — 混合检索爬取数据
    list_crawl(company)                — 爬取数据概览

用法:
  python server.py --transport sse --port 8210
  python server.py --transport http --port 8210
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from typing import Any


# --------------------------------------------------------------------------- #
# Config
# --------------------------------------------------------------------------- #

NEO4J_URI = os.environ.get("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
NEO4J_USER = os.environ.get("DOC2GEO_NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.environ.get("DOC2GEO_NEO4J_PASSWORD", "zhangxun123")
NEO4J_DATABASE = os.environ.get("NEO4J_DATABASE", "neo4j")
NEO4J_READ_ONLY = os.environ.get("NEO4J_READ_ONLY", "false").lower() == "true"

MILVUS_HOST = os.environ.get("DOC2GEO_MILVUS_HOST", "192.168.77.187")
MILVUS_PORT = os.environ.get("DOC2GEO_MILVUS_PORT", "19530")

_WIN_EMBEDDING_MODEL = r"C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"
_LINUX_EMBEDDING_MODEL = r"/home/wuchao/models--BAAI--bge-base-zh/snapshots/0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"
EMBEDDING_MODEL = os.environ.get(
    "DOC2GEO_EMBEDDING_MODEL",
    _WIN_EMBEDDING_MODEL if sys.platform == "win32" else _LINUX_EMBEDDING_MODEL,
)

BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："


# --------------------------------------------------------------------------- #
# Connection managers (lazy init, shared across all tools)
# --------------------------------------------------------------------------- #

_neo4j_driver = None
_embedding_model = None
_milvus_connected = False
_milvus_collection_cache: dict[str, Any] = {}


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
    print(f"加载 Embedding 模型: {EMBEDDING_MODEL}", flush=True)
    _embedding_model = SentenceTransformer(EMBEDDING_MODEL)
    print(f"模型加载完成，维度: {_embedding_model.get_sentence_embedding_dimension()}", flush=True)
    return _embedding_model


def _ensure_milvus():
    global _milvus_connected
    if _milvus_connected:
        return
    from pymilvus import connections
    connections.connect(host=MILVUS_HOST, port=MILVUS_PORT)
    _milvus_connected = True


def _get_milvus_collection(collection_name: str):
    if collection_name in _milvus_collection_cache:
        return _milvus_collection_cache[collection_name]
    from pymilvus import Collection, utility
    _ensure_milvus()
    if not utility.has_collection(collection_name):
        raise ValueError(f"Milvus collection '{collection_name}' does not exist")
    collection = Collection(collection_name)
    collection.load()
    _milvus_collection_cache[collection_name] = collection
    return collection


def _get_pk_field(collection) -> tuple[str, str]:
    """Return (pk_field_name, pk_dtype_str) for a Milvus collection."""
    pk = collection.schema.primary_field
    return pk.name, str(pk.dtype)


def _get_collection_fields(collection) -> list[str]:
    """Return list of field names in the collection schema."""
    return [f.name for f in collection.schema.fields]


def _get_or_create_rag_collection(client_id: str, dim: int = 768):
    """Get existing RAG collection, or create one with full schema if missing.

    New collection schema:
        id          VARCHAR(200)  primary key (natural key: {source_file}_{page}_{seq})
        embedding   FLOAT_VECTOR(dim)
        source_file VARCHAR(500)
        heading     VARCHAR(500)
        page_number INT64
        text        VARCHAR(65535)
        entities    ARRAY<VARCHAR>(100)  entity names mentioned in the chunk
        chunk_seq   INT64               sequence within source file
    """
    from pymilvus import Collection, utility, FieldSchema, CollectionSchema, DataType

    collection_name = f"{client_id}_rag"
    if collection_name in _milvus_collection_cache:
        return _milvus_collection_cache[collection_name]

    _ensure_milvus()

    if not utility.has_collection(collection_name):
        fields = [
            FieldSchema(name="id", dtype=DataType.VARCHAR, max_length=200,
                        is_primary=True, auto_id=False),
            FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=dim),
            FieldSchema(name="source_file", dtype=DataType.VARCHAR, max_length=500),
            FieldSchema(name="heading", dtype=DataType.VARCHAR, max_length=500),
            FieldSchema(name="page_number", dtype=DataType.INT64),
            FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=65535),
            FieldSchema(name="entities", dtype=DataType.ARRAY,
                        element_type=DataType.VARCHAR, max_capacity=100, max_length=200),
            FieldSchema(name="chunk_seq", dtype=DataType.INT64),
        ]
        schema = CollectionSchema(fields, description=f"RAG collection for {client_id}")
        collection = Collection(collection_name, schema)
        collection.create_index("embedding", {
            "index_type": "IVF_FLAT",
            "metric_type": "COSINE",
            "params": {"nlist": 128},
        })
        print(f"Created new RAG collection: {collection_name}", flush=True)
    else:
        collection = Collection(collection_name)

    collection.load()
    _milvus_collection_cache[collection_name] = collection
    return collection


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #

def _parse_observations(raw: str) -> list[str]:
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


def _tokenize(text: str) -> list[str]:
    import jieba
    tokens = list(jieba.cut(text))
    return [t.strip().lower() for t in tokens if t.strip() and len(t.strip()) > 1]


def _neo4j_to_serializable(value):
    from neo4j.graph import Node, Relationship, Path
    if isinstance(value, (Node, Relationship)):
        return dict(value)
    elif isinstance(value, Path):
        return {
            "nodes": [dict(n) for n in value.nodes],
            "relationships": [dict(r) for r in value.relationships],
        }
    elif isinstance(value, list):
        return [_neo4j_to_serializable(v) for v in value]
    elif isinstance(value, dict):
        return {k: _neo4j_to_serializable(v) for k, v in value.items()}
    return value


def _records_to_json(records) -> str:
    output = []
    for record in records:
        row = {}
        for key in record.keys():
            row[key] = _neo4j_to_serializable(record[key])
        output.append(row)
    return json.dumps(output, ensure_ascii=False, indent=2)


# --------------------------------------------------------------------------- #
# Crawl-specific helpers
# --------------------------------------------------------------------------- #

def _load_all_docs(collection_name: str, model_filter: str | None = None,
                   date_filter: str | None = None) -> list[dict]:
    from pymilvus import Collection
    _ensure_milvus()
    collection = Collection(collection_name)
    collection.load()
    conditions = []
    if model_filter:
        conditions.append(f'model == "{model_filter}"')
    if date_filter:
        conditions.append(f'date == "{date_filter}"')
    expr = " and ".join(conditions) if conditions else 'id != ""'
    all_docs = []
    offset = 0
    while True:
        rows = collection.query(
            expr=expr,
            output_fields=[
                "id", "company", "date", "model", "query_id", "slice_text",
                "fact_owner", "fact_type", "fact_sub_type", "sentiment",
                "evidence_level", "business_topics", "tags", "source_file",
            ],
            limit=16384,
            offset=offset,
        )
        if not rows:
            break
        all_docs.extend(rows)
        offset += len(rows)
        if len(rows) < 16384:
            break
    return all_docs


def _build_bm25_index(docs: list[dict]):
    from rank_bm25 import BM25Okapi
    tokenized = []
    for doc in docs:
        combined = " ".join([
            doc.get("slice_text", ""),
            doc.get("tags", ""),
            doc.get("business_topics", ""),
        ])
        tokenized.append(_tokenize(combined))
    return BM25Okapi(tokenized)


def _rrf_fuse(vec_hits: list[dict], bm25_scores: list[float],
              docs: list[dict], top_k: int, k: int = 60) -> list[dict]:
    vec_rank = {}
    for rank, hit in enumerate(vec_hits):
        vec_rank[hit["id"]] = rank
    bm25_ranked = sorted(enumerate(bm25_scores), key=lambda x: x[1], reverse=True)
    bm25_rank = {}
    for rank, (idx, score) in enumerate(bm25_ranked):
        if score <= 0:
            continue
        bm25_rank[docs[idx].get("id", "")] = rank
    all_ids = set(vec_rank.keys()) | set(bm25_rank.keys())
    rrf_scores = {}
    for doc_id in all_ids:
        score = 0.0
        if doc_id in vec_rank:
            score += 1.0 / (k + vec_rank[doc_id] + 1)
        if doc_id in bm25_rank:
            score += 1.0 / (k + bm25_rank[doc_id] + 1)
        rrf_scores[doc_id] = score
    sorted_ids = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    doc_map = {d.get("id", ""): d for d in docs}
    vec_score_map = {h["id"]: h["score"] for h in vec_hits}
    bm25_score_map = {docs[idx].get("id", ""): score for idx, score in bm25_ranked if score > 0}
    results = []
    for doc_id, score in sorted_ids:
        doc = doc_map.get(doc_id, {})
        results.append({
            "doc": doc,
            "rrf_score": round(score, 5),
            "vec_rank": vec_rank.get(doc_id, -1),
            "bm25_rank": bm25_rank.get(doc_id, -1),
            "vec_score": round(vec_score_map.get(doc_id, 0.0), 4),
            "bm25_score": round(bm25_score_map.get(doc_id, 0.0), 4),
        })
    return results


# --------------------------------------------------------------------------- #
# MCP Server
# --------------------------------------------------------------------------- #

def create_server():
    from fastmcp import FastMCP

    mcp = FastMCP("doc2geo-combined")

    # ==================== Neo4j Cypher Tools ==================== #

    @mcp.tool()
    def get_schema() -> str:
        """Get Neo4j database schema: node labels with counts, relationship types, and property keys.

        Returns:
            JSON object with node_labels (label -> count), relationship_types (list), and property_keys (list).
        """
        driver = _get_neo4j_driver()
        with driver.session(database=NEO4J_DATABASE) as session:
            labels = [r["label"] for r in session.run("CALL db.labels() YIELD label RETURN label")]
            label_counts = {}
            for label in labels:
                count = session.run(f"MATCH (n:`{label}`) RETURN count(n) AS c").single()["c"]
                label_counts[label] = count

            rel_types = [r["relationshipType"] for r in
                         session.run("CALL db.relationshipTypes() YIELD relationshipType RETURN relationshipType")]
            prop_keys = [r["propertyKey"] for r in
                         session.run("CALL db.propertyKeys() YIELD propertyKey RETURN propertyKey")]

        return json.dumps({
            "node_labels": label_counts,
            "relationship_types": rel_types,
            "property_keys": prop_keys,
        }, ensure_ascii=False, indent=2)

    @mcp.tool()
    def read_cypher(query: str, params: str = "{}") -> str:
        """Execute a read-only Cypher query against the Neo4j database.

        Use this for MATCH, OPTIONAL MATCH, WITH, RETURN, UNWIND queries.
        For write operations (CREATE, MERGE, DELETE, SET, REMOVE), use write_cypher instead.

        Args:
            query: Cypher query string. Must be read-only.
            params: JSON string of query parameters, e.g. '{"limit": 10}'. Defaults to '{}'.

        Returns:
            JSON array of result records.
        """
        driver = _get_neo4j_driver()
        query_params = json.loads(params) if params else {}
        with driver.session(database=NEO4J_DATABASE) as session:
            result = session.run(query, **query_params)
            records = list(result)
        return _records_to_json(records)

    @mcp.tool()
    def write_cypher(query: str, params: str = "{}") -> str:
        """Execute a write Cypher query (CREATE, MERGE, DELETE, SET, REMOVE) against Neo4j.

        Args:
            query: Cypher write query string.
            params: JSON string of query parameters, e.g. '{"name": "test"}'. Defaults to '{}'.

        Returns:
            JSON array of result records (may be empty for some write operations).
        """
        if NEO4J_READ_ONLY:
            return json.dumps({"error": "Server is in read-only mode. Write operations are disabled."},
                              ensure_ascii=False)
        driver = _get_neo4j_driver()
        query_params = json.loads(params) if params else {}
        with driver.session(database=NEO4J_DATABASE) as session:
            result = session.run(query, **query_params)
            records = list(result)
        return _records_to_json(records)

    # ==================== doc2geo KG Tools ==================== #

    @mcp.tool()
    def list_clients() -> str:
        """List all available client knowledge graphs in Neo4j.

        Queries the Neo4j database for distinct client_id values.
        Each client_id represents one company/project with its own
        knowledge graph (entities + edges) and vector database collection.

        Returns:
            JSON array of client objects with client_id, entity_count, and edge_count.
        """
        driver = _get_neo4j_driver()
        with driver.session(database=NEO4J_DATABASE) as session:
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
        with driver.session(database=NEO4J_DATABASE) as session:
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
                e.g., 'CPaaS 短信 语音' matches entities containing any of these terms.
            limit: Maximum number of entities to return (default 10).
            include_relations: Whether to include relationship details (default true).

        Returns:
            JSON object with matched entities, their observations, and relationships.
        """
        driver = _get_neo4j_driver()
        terms = [t.strip() for t in re.split(r"[\s,，、;；]+", keywords) if t.strip()]
        if not terms:
            return json.dumps({"error": "No valid keywords provided."}, ensure_ascii=False)

        with driver.session(database=NEO4J_DATABASE) as session:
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

    @mcp.tool()
    def search_rag(
        client_id: str,
        query: str,
        top_k: int = 10,
    ) -> str:
        """Search the Milvus vector database for relevant text passages.

        Uses semantic similarity (BGE embedding + cosine search + keyword rerank)
        to find the most relevant document sections from the client's RAG collection.

        Args:
            client_id: The client identifier. The Milvus collection is named '{client_id}_rag'.
            query: Natural language query describing what you want to find.
            top_k: Number of top results to return (default 10).

        Returns:
            JSON object with result_count and a results array. Each result has
            id, score, vector_score, source_file, heading, page_number, text.
        """
        model = _get_embedding_model()
        collection_name = f"{client_id}_rag"
        collection = _get_milvus_collection(collection_name)

        pk_name, _ = _get_pk_field(collection)
        avail_fields = _get_collection_fields(collection)
        out_fields = [f for f in [pk_name, "source_file", "heading", "page_number", "text", "entities"]
                      if f in avail_fields]

        q_vec = model.encode(BGE_QUERY_PREFIX + query, normalize_embeddings=True)

        candidate_k = max(top_k * 3, 30)
        results = collection.search(
            data=[q_vec.tolist()],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 64}},
            limit=candidate_k,
            output_fields=out_fields,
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
            entry = {
                "id": hit.entity.get(pk_name, ""),
                "score": round(score, 4),
                "vector_score": round(float(hit.score), 4),
                "source_file": hit.entity.get("source_file", ""),
                "heading": hit.entity.get("heading", ""),
                "page_number": hit.entity.get("page_number", 0),
                "text": hit.entity.get("text", ""),
            }
            if "entities" in avail_fields:
                entry["entities"] = hit.entity.get("entities", [])
            output.append(entry)

        return json.dumps({
            "client_id": client_id,
            "query": query,
            "result_count": len(output),
            "results": output,
        }, ensure_ascii=False, indent=2)

    @mcp.tool()
    def insert_rag(
        client_id: str,
        chunks: str,
    ) -> str:
        """Batch insert text chunks into the client's RAG vector collection.

        Auto-creates the collection if it doesn't exist (with entities field
        for ARRAY_CONTAINS filtering). Uses upsert for idempotent inserts:
        chunks with the same natural key ({source_file}_{page_number}_{chunk_seq})
        are replaced, not duplicated.

        Args:
            client_id: The client identifier. Collection named '{client_id}_rag'.
            chunks: JSON array of chunk objects. Each chunk:
                {
                    "text": "chunk text to embed",
                    "source_file": "report.pdf",
                    "heading": "Section Title",       // optional, default ""
                    "page_number": 3,                  // optional, default 0
                    "chunk_seq": 0,                   // optional, default 0
                    "entities": ["产品X", "公司Y"]      // optional, entity names
                }

        Returns:
            JSON with inserted count, primary keys, and warnings (if any).
        """
        chunks_list = json.loads(chunks)
        if not isinstance(chunks_list, list) or not chunks_list:
            return json.dumps({
                "error": "chunks must be a non-empty JSON array",
            }, ensure_ascii=False)

        model = _get_embedding_model()
        collection = _get_or_create_rag_collection(client_id)
        collection_name = f"{client_id}_rag"

        pk_name, _ = _get_pk_field(collection)
        avail_fields = _get_collection_fields(collection)
        has_entities = "entities" in avail_fields
        has_chunk_seq = "chunk_seq" in avail_fields
        pk_is_varchar = "VARCHAR" in str(collection.schema.primary_field.dtype).upper()

        warnings = []
        texts = [c.get("text", "") for c in chunks_list]
        embeddings = model.encode(texts, normalize_embeddings=True, batch_size=64)

        data = []
        for i, chunk in enumerate(chunks_list):
            sf = chunk.get("source_file", "")
            page = chunk.get("page_number", 0)
            seq = chunk.get("chunk_seq", i)
            if not has_chunk_seq:
                seq = i

            entry = {}
            if pk_is_varchar:
                entry[pk_name] = f"{sf}_{page}_{seq}"
            entry["embedding"] = embeddings[i].tolist()
            entry["source_file"] = sf
            entry["heading"] = chunk.get("heading", "")
            entry["page_number"] = page
            entry["text"] = chunk.get("text", "")
            if has_chunk_seq:
                entry["chunk_seq"] = seq
            if has_entities:
                entry["entities"] = chunk.get("entities", [])
            elif chunk.get("entities"):
                warnings.append(f"chunk {i}: entities field not in collection schema, entities ignored")

            data.append(entry)

        if pk_is_varchar:
            result = collection.upsert(data)
            pk_values = [d[pk_name] for d in data]
        else:
            result = collection.insert(data)
            pk_values = result.primary_keys
            warnings.append("Collection uses auto-id (INT64 PK), dedup not available — inserts are append-only")
        collection.flush()

        return json.dumps({
            "client_id": client_id,
            "collection": collection_name,
            "inserted_count": len(data),
            "primary_keys": pk_values,
            "warnings": warnings,
        }, ensure_ascii=False, indent=2)

    @mcp.tool()
    def delete_rag(
        client_id: str,
        ids: str = "",
        source_file: str = "",
        keyword: str = "",
        expression: str = "",
        dry_run: bool = False,
    ) -> str:
        """Delete vectors from the client's RAG collection.

        Supports four deletion modes (first non-empty one is used):
        1. By ids: delete specific chunks by primary key.
           ids is a JSON array of PK values, e.g. '["report.pdf_3_0", "report.pdf_5_1"]'.
           For INT64 auto-id collections, use integers: '[1, 2, 3]'.
        2. By source_file: deletes all entries matching the given source file.
        3. By keyword: deletes all entries whose text contains the keyword
           (uses Milvus `like` operator, e.g. text like "%关键词%").
        4. By expression: deletes all entries matching a custom Milvus expression
           (e.g. 'page_number == 5').

        Rejects bare delete-all: at least one of ids/source_file/keyword/expression
        must be provided.

        Set dry_run=True to preview what would be deleted without actually
        deleting.

        Args:
            client_id: The client identifier. Collection named '{client_id}_rag'.
            ids: JSON array of primary key values to delete.
            source_file: Delete all entries from this source file.
            keyword: Delete all entries whose text contains this keyword.
            expression: Custom Milvus filter expression.
            dry_run: If True, only return matching records without deleting.

        Returns:
            JSON with the expression used, matched/deleted count, and
            (in dry_run mode) a preview of matching records.
        """
        if not ids and not source_file and not keyword and not expression:
            return json.dumps({
                "error": "Must provide ids, source_file, keyword, or expression. Bare delete-all is not allowed.",
            }, ensure_ascii=False)

        collection_name = f"{client_id}_rag"
        collection = _get_milvus_collection(collection_name)
        pk_name, _ = _get_pk_field(collection)
        avail_fields = _get_collection_fields(collection)

        if ids:
            id_list = json.loads(ids)
            if not id_list:
                return json.dumps({"error": "ids list is empty"}, ensure_ascii=False)
            if isinstance(id_list[0], str):
                quoted = ", ".join(f'"{v}"' for v in id_list)
                expr = f'{pk_name} in [{quoted}]'
            else:
                joined = ", ".join(str(v) for v in id_list)
                expr = f'{pk_name} in [{joined}]'
        elif source_file:
            expr = f'source_file == "{source_file}"'
        elif keyword:
            expr = f'text like "%{keyword}%"'
        else:
            expr = expression

        out_fields = [f for f in [pk_name, "source_file", "heading", "page_number", "text", "entities"]
                      if f in avail_fields]

        if dry_run:
            matches = collection.query(
                expr=expr,
                output_fields=out_fields,
                limit=50,
            )
            return json.dumps({
                "client_id": client_id,
                "collection": collection_name,
                "expression": expr,
                "dry_run": True,
                "matched_count": len(matches),
                "matches": matches,
            }, ensure_ascii=False, indent=2)

        result = collection.delete(expr)

        return json.dumps({
            "client_id": client_id,
            "collection": collection_name,
            "expression": expr,
            "deleted_count": result.delete_count,
        }, ensure_ascii=False, indent=2)

    @mcp.tool()
    def export_rag(
        client_id: str,
        source_file: str = "",
        limit: int = 5000,
    ) -> str:
        """Export all chunks from the client's RAG collection.

        Returns chunk data including primary key id, text, and all metadata
        fields. Supports filtering by source_file. Useful for copying RAG
        data to a new client_id or backing up.

        Args:
            client_id: The client identifier. Collection named '{client_id}_rag'.
            source_file: If provided, only export chunks from this source file.
            limit: Maximum number of chunks to return (default 5000).

        Returns:
            JSON with total_count and a chunks array. Each chunk has id,
            source_file, heading, page_number, text, entities, chunk_seq.
        """
        collection_name = f"{client_id}_rag"
        collection = _get_milvus_collection(collection_name)
        pk_name, pk_dtype = _get_pk_field(collection)
        avail_fields = _get_collection_fields(collection)
        out_fields = [f for f in [pk_name, "source_file", "heading", "page_number",
                                   "text", "entities", "chunk_seq"]
                      if f in avail_fields]

        if source_file:
            expr = f'source_file == "{source_file}"'
        elif "INT64" in pk_dtype.upper():
            expr = f'{pk_name} >= 0'
        else:
            expr = f'{pk_name} != ""'

        all_chunks = []
        offset = 0
        page_size = min(limit, 16384)
        while len(all_chunks) < limit:
            rows = collection.query(
                expr=expr,
                output_fields=out_fields,
                limit=page_size,
                offset=offset,
            )
            if not rows:
                break
            all_chunks.extend(rows)
            offset += len(rows)
            if len(rows) < page_size:
                break

        return json.dumps({
            "client_id": client_id,
            "collection": collection_name,
            "source_file_filter": source_file or "none",
            "total_count": len(all_chunks),
            "chunks": all_chunks,
        }, ensure_ascii=False, indent=2)

    @mcp.tool()
    def count_rag(
        client_id: str,
    ) -> str:
        """Get row count and source_file distribution for the RAG collection.

        Useful for verifying data integrity after copy/import operations.

        Args:
            client_id: The client identifier. Collection named '{client_id}_rag'.

        Returns:
            JSON with total_count and a source_files breakdown
            (count per source_file).
        """
        from pymilvus import utility

        collection_name = f"{client_id}_rag"
        _ensure_milvus()

        if not utility.has_collection(collection_name):
            return json.dumps({
                "client_id": client_id,
                "collection": collection_name,
                "exists": False,
                "total_count": 0,
            }, ensure_ascii=False)

        collection = _get_milvus_collection(collection_name)
        pk_name, pk_dtype = _get_pk_field(collection)
        avail_fields = _get_collection_fields(collection)

        collection.flush()
        total = collection.num_entities

        if "INT64" in pk_dtype.upper():
            all_expr = f'{pk_name} >= 0'
        else:
            all_expr = f'{pk_name} != ""'

        source_dist = {}
        if "source_file" in avail_fields:
            all_rows = []
            offset = 0
            while True:
                rows = collection.query(
                    expr=all_expr,
                    output_fields=["source_file"],
                    limit=16384,
                    offset=offset,
                )
                if not rows:
                    break
                all_rows.extend(rows)
                offset += len(rows)
                if len(rows) < 16384:
                    break
            for row in all_rows:
                sf = row.get("source_file", "unknown")
                source_dist[sf] = source_dist.get(sf, 0) + 1

        return json.dumps({
            "client_id": client_id,
            "collection": collection_name,
            "exists": True,
            "total_count": total,
            "source_files": source_dist,
            "source_file_count": len(source_dist),
        }, ensure_ascii=False, indent=2)

    # ==================== Crawl Data Tools ==================== #

    # @mcp.tool()  # 爬取数据工具，暂未就绪，取消注释以启用
    def search_crawl(
        company: str,
        query: str,
        model: str = "",
        date: str = "",
        top_k: int = 10,
        hybrid: bool = True,
    ) -> str:
        """Search crawl data (AI model search results) with hybrid retrieval.

        Supports two modes:
        - Hybrid (default): vector semantic search + BM25 keyword search, RRF fusion
        - Vector only: semantic similarity only

        Args:
            company: Company name, maps to Milvus collection '{company}_crawl'.
                e.g. 'songliang' -> collection 'songliang_crawl'
            query: Natural language query.
            model: Filter by source AI model. Options: baidu, doubao, ds. Empty = all.
            date: Filter by crawl date (YYYY-MM-DD). Empty = all dates.
            top_k: Number of results (default 10).
            hybrid: True = vector+BM25 (default), False = vector only.

        Returns:
            JSON with result_count and results array. Each result includes
            slice_text, model, date, fact_type, sentiment, evidence_level, tags.
        """
        from pymilvus import Collection, utility

        collection_name = f"{company}_crawl"
        _ensure_milvus()

        if not utility.has_collection(collection_name):
            return json.dumps({
                "error": f"Collection '{collection_name}' does not exist",
                "hint": f"Import data first: python import_crawl.py import --company {company}",
            }, ensure_ascii=False)

        st_model = _get_embedding_model()
        q_vec = st_model.encode(BGE_QUERY_PREFIX + query, normalize_embeddings=True)

        collection = Collection(collection_name)
        collection.load()

        conditions = []
        if model:
            conditions.append(f'model == "{model}"')
        if date:
            conditions.append(f'date == "{date}"')
        expr = " and ".join(conditions) if conditions else None

        output_fields = [
            "id", "company", "date", "model", "query_id", "slice_text",
            "fact_owner", "fact_type", "fact_sub_type", "sentiment",
            "evidence_level", "business_topics", "tags", "source_file",
        ]

        # Pure vector search
        if not hybrid:
            results = collection.search(
                data=[q_vec.tolist()],
                anns_field="embedding",
                param={"metric_type": "COSINE", "params": {"nprobe": 64}},
                limit=top_k,
                expr=expr,
                output_fields=output_fields,
            )
            hits = results[0]
            output = []
            for hit in hits:
                e = hit.entity
                output.append({
                    "vec_score": round(hit.score, 4),
                    "slice_text": e.get("slice_text", ""),
                    "model": e.get("model", ""),
                    "date": e.get("date", ""),
                    "fact_type": e.get("fact_type", ""),
                    "fact_sub_type": e.get("fact_sub_type", ""),
                    "sentiment": e.get("sentiment", ""),
                    "evidence_level": e.get("evidence_level", ""),
                    "tags": e.get("tags", ""),
                    "business_topics": e.get("business_topics", ""),
                    "source_file": e.get("source_file", ""),
                })
            return json.dumps({
                "company": company,
                "query": query,
                "model_filter": model or "all",
                "date_filter": date or "all",
                "mode": "vector",
                "result_count": len(output),
                "results": output,
            }, ensure_ascii=False, indent=2)

        # Hybrid: vector + BM25
        candidate_k = max(top_k * 5, 50)
        vec_results = collection.search(
            data=[q_vec.tolist()],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 64}},
            limit=candidate_k,
            expr=expr,
            output_fields=output_fields,
        )
        vec_hit_dicts = []
        for hit in vec_results[0]:
            e = hit.entity
            vec_hit_dicts.append({
                "id": e.get("id", ""),
                "score": hit.score,
            })

        docs = _load_all_docs(collection_name, model or None, date or None)
        if not docs:
            return json.dumps({
                "company": company,
                "query": query,
                "error": "No documents match the filter criteria",
                "model_filter": model or "all",
                "date_filter": date or "all",
            }, ensure_ascii=False)

        bm25 = _build_bm25_index(docs)
        query_tokens = _tokenize(query)
        bm25_scores = bm25.get_scores(query_tokens)

        fused = _rrf_fuse(vec_hit_dicts, bm25_scores, docs, top_k)

        output = []
        for item in fused:
            doc = item["doc"]
            output.append({
                "rrf_score": item["rrf_score"],
                "vec_rank": item["vec_rank"],
                "bm25_rank": item["bm25_rank"],
                "vec_score": item["vec_score"],
                "bm25_score": item["bm25_score"],
                "slice_text": doc.get("slice_text", ""),
                "model": doc.get("model", ""),
                "date": doc.get("date", ""),
                "fact_type": doc.get("fact_type", ""),
                "fact_sub_type": doc.get("fact_sub_type", ""),
                "sentiment": doc.get("sentiment", ""),
                "evidence_level": doc.get("evidence_level", ""),
                "tags": doc.get("tags", ""),
                "business_topics": doc.get("business_topics", ""),
                "source_file": doc.get("source_file", ""),
            })

        return json.dumps({
            "company": company,
            "query": query,
            "model_filter": model or "all",
            "date_filter": date or "all",
            "mode": "hybrid",
            "result_count": len(output),
            "results": output,
        }, ensure_ascii=False, indent=2)

    # @mcp.tool()  # 爬取数据工具，暂未就绪，取消注释以启用
    def list_crawl(company: str) -> str:
        """List crawl data overview: date distribution, model distribution, data volume.

        Args:
            company: Company name, maps to collection '{company}_crawl'.

        Returns:
            JSON with total_count, dates, models, fact_types statistics.
        """
        from pymilvus import utility

        collection_name = f"{company}_crawl"
        _ensure_milvus()

        if not utility.has_collection(collection_name):
            return json.dumps({
                "error": f"Collection '{collection_name}' does not exist",
            }, ensure_ascii=False)

        docs = _load_all_docs(collection_name)

        dates = {}
        models = {}
        fact_types = {}

        for doc in docs:
            d = doc.get("date", "unknown")
            dates[d] = dates.get(d, 0) + 1
            m = doc.get("model", "unknown")
            models[m] = models.get(m, 0) + 1
            ft = doc.get("fact_type", "unknown")
            fact_types[ft] = fact_types.get(ft, 0) + 1

        return json.dumps({
            "company": company,
            "collection": collection_name,
            "total_count": len(docs),
            "dates": dates,
            "models": models,
            "fact_types": fact_types,
        }, ensure_ascii=False, indent=2)

    return mcp


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #

def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Combined MCP Server (Neo4j + doc2geo + Crawl)")
    parser.add_argument("--transport", choices=["stdio", "sse", "http"], default="sse",
                        help="Transport protocol (default: sse)")
    parser.add_argument("--port", type=int, default=8210, help="Port (default: 8210)")
    parser.add_argument("--host", default="0.0.0.0", help="Bind address (default: 0.0.0.0)")
    args = parser.parse_args()

    os.environ["FASTMCP_HOST"] = args.host
    os.environ["FASTMCP_PORT"] = str(args.port)

    print("Combined MCP Server 启动中...", flush=True)
    print(f"  Neo4j: {NEO4J_URI} (db={NEO4J_DATABASE}, readonly={NEO4J_READ_ONLY})", flush=True)
    print(f"  Milvus: {MILVUS_HOST}:{MILVUS_PORT}", flush=True)
    print(f"  Transport: {args.transport}", flush=True)
    print(f"  Port: {args.port}", flush=True)
    print(f"  Tools: get_schema, read_cypher, write_cypher, list_clients, "
          f"get_client_summary, query_kg, search_rag, insert_rag, delete_rag, "
          f"export_rag, count_rag, search_crawl, list_crawl", flush=True)

    mcp = create_server()

    # 预加载 BGE 模型和 Milvus 连接，避免首次 search_rag 调用耗时超时
    print("预加载 BGE Embedding 模型...", flush=True)
    _get_embedding_model()
    print("预加载 Milvus 连接...", flush=True)
    _ensure_milvus()
    print("预加载完成，开始接收 MCP 请求", flush=True)

    mcp.run(transport=args.transport)


if __name__ == "__main__":
    main()
