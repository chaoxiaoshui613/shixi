#!/usr/bin/env python
"""爬取数据 MCP Server — 独立的向量检索服务。

提供混合检索（向量 + BM25）和纯向量检索，支持按模型、日期过滤。

工具:
  search_crawl  — 搜索爬取数据（向量 / 混合检索，可按模型/日期过滤）
  list_crawl    — 列出可用的公司、日期、模型

用法:
  python crawl_mcp_server.py --transport sse --port 8245

环境变量:
  DOC2GEO_EMBEDDING_MODEL  — 嵌入模型路径或名称
  DOC2GEO_MILVUS_HOST      — Milvus 地址 (默认 192.168.77.187)
  DOC2GEO_MILVUS_PORT      — Milvus 端口 (默认 19530)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from pymilvus import connections, Collection, utility
from sentence_transformers import SentenceTransformer


# --------------------------------------------------------------------------- #
#  Config                                                                      #
# --------------------------------------------------------------------------- #

_WIN_EMBEDDING_MODEL = r"C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"
_LINUX_EMBEDDING_MODEL = r"/home/wuchao/models--BAAI--bge-base-zh/snapshots/0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"

DEFAULT_EMBEDDING_MODEL = os.environ.get(
    "DOC2GEO_EMBEDDING_MODEL",
    _WIN_EMBEDDING_MODEL if sys.platform == "win32" else _LINUX_EMBEDDING_MODEL,
)
MILVUS_HOST = os.environ.get("DOC2GEO_MILVUS_HOST", "192.168.77.187")
MILVUS_PORT = os.environ.get("DOC2GEO_MILVUS_PORT", "19530")

BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："

_embedding_model = None
_milvus_connected = False


def _get_embedding_model():
    global _embedding_model
    if _embedding_model is not None:
        return _embedding_model
    model_name = os.environ.get("DOC2GEO_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
    print(f"加载 Embedding 模型: {model_name}", flush=True)
    _embedding_model = SentenceTransformer(model_name)
    print(f"模型加载完成，维度: {_embedding_model.get_sentence_embedding_dimension()}", flush=True)
    return _embedding_model


def _ensure_milvus():
    global _milvus_connected
    if _milvus_connected:
        return
    connections.connect(host=MILVUS_HOST, port=MILVUS_PORT)
    _milvus_connected = True


# --------------------------------------------------------------------------- #
#  Search helpers                                                              #
# --------------------------------------------------------------------------- #


def _tokenize(text: str) -> list[str]:
    import jieba
    tokens = list(jieba.cut(text))
    return [t.strip().lower() for t in tokens if t.strip() and len(t.strip()) > 1]


def _load_all_docs(collection_name: str, model_filter: str | None = None,
                   date_filter: str | None = None) -> list[dict]:
    """从 Milvus 加载文档，可选按模型/日期过滤。"""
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
    """RRF 分数融合：向量搜索 + BM25。

    RRF(d) = 1/(k + rank_vec + 1) + 1/(k + rank_bm25 + 1)
    """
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
#  MCP Server                                                                  #
# --------------------------------------------------------------------------- #

def create_server():
    from fastmcp import FastMCP

    mcp = FastMCP("crawl-search")

    @mcp.tool()
    def search_crawl(
        company: str,
        query: str,
        model: str | None = None,
        date: str | None = None,
        top_k: int = 10,
        hybrid: bool = True,
    ) -> str:
        """搜索爬取数据（各 AI 模型的搜索结果）。

        支持两种检索模式：
          - 混合检索（默认）：向量语义搜索 + BM25 关键词搜索，RRF 分数融合
          - 纯向量检索：仅语义相似度匹配

        支持按来源模型和日期过滤，也可组合使用。

        Args:
            company: 公司名称，对应 Milvus collection '{company}_crawl'。
                     例如 'songliang' → collection 'songliang_crawl'
            query: 自然语言查询，如 '短信验证码成本' 或 '国际短信资费'
            model: 按来源 AI 模型过滤。可选值：baidu（百度）、doubao（豆包）、ds（DeepSeek）。
                   不传则搜索全部模型的数据
            date: 按爬取日期过滤，格式 'YYYY-MM-DD'，如 '2026-08-07'。
                  不传则搜索全部日期
            top_k: 返回结果数量，默认 10
            hybrid: 是否启用混合检索。True=向量+BM25（默认），False=纯向量

        Returns:
            JSON 字符串，包含 result_count 和 results 数组。
            混合检索时每条结果包含 rrf_score、vec_rank、bm25_rank 三路排名信息；
            纯向量检索时包含 vec_score。

            每条结果字段：
              - slice_text: 切片原文
              - model: 来源模型 (baidu/doubao/ds)
              - date: 爬取日期
              - fact_type: 事实类型 (如 industry_info, product_spec)
              - fact_sub_type: 事实子类型 (如 pain_demand, cost_price_info)
              - sentiment: 情感 (positive/neutral/negative)
              - evidence_level: 证据等级 (high/medium/low)
              - tags: 标签列表
              - business_topics: 业务主题列表
        """
        collection_name = f"{company}_crawl"
        _ensure_milvus()

        if not utility.has_collection(collection_name):
            return json.dumps({
                "error": f"Collection '{collection_name}' 不存在",
                "hint": f"请先导入数据: python import_crawl.py import --company {company}",
            }, ensure_ascii=False)

        st_model = _get_embedding_model()
        q_vec = st_model.encode(
            BGE_QUERY_PREFIX + query,
            normalize_embeddings=True,
        )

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

        # ── 纯向量检索 ──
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

        # ── 混合检索：向量 + BM25 ──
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

        docs = _load_all_docs(collection_name, model, date)
        if not docs:
            return json.dumps({
                "company": company,
                "query": query,
                "error": "没有符合条件的文档",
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

    @mcp.tool()
    def list_crawl(company: str) -> str:
        """列出某公司爬取数据的概览：日期分布、模型分布、数据量。

        Args:
            company: 公司名称，对应 collection '{company}_crawl'

        Returns:
            JSON 字符串，包含 total_count、dates、models、fact_types 统计。
        """
        collection_name = f"{company}_crawl"
        _ensure_milvus()

        if not utility.has_collection(collection_name):
            return json.dumps({
                "error": f"Collection '{collection_name}' 不存在",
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
#  Entry point                                                                 #
# --------------------------------------------------------------------------- #

def main():
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="爬取数据 MCP Server")
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse", "http"],
        default="sse",
        help="传输协议 (默认 sse)",
    )
    parser.add_argument("--port", type=int, default=8245, help="端口 (默认 8245)")
    parser.add_argument("--host", default="0.0.0.0", help="绑定地址 (默认 0.0.0.0)")
    args = parser.parse_args()

    os.environ["FASTMCP_HOST"] = args.host
    os.environ["FASTMCP_PORT"] = str(args.port)

    print(f"爬取数据 MCP Server 启动中...", flush=True)
    print(f"  Milvus: {MILVUS_HOST}:{MILVUS_PORT}", flush=True)
    print(f"  Transport: {args.transport}", flush=True)
    print(f"  Port: {args.port}", flush=True)
    print(f"  工具: search_crawl, list_crawl", flush=True)

    mcp = create_server()
    mcp.run(transport=args.transport)


if __name__ == "__main__":
    main()
