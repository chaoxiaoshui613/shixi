#!/usr/bin/env python
"""解决增量更新中新旧材料之间的实体和属性冲突。

当 manual_updates/ 中的新文件被添加后，它们可能包含旧实体的更新版本
（如产品名称变更、属性值更新、产品下线）。此模块：
1. 读取 .incremental_manifest.json 获取新文件列表
2. 确定性边冲突检测：同源同关系但不同目标的新旧边，移除旧边
3. LLM 语义冲突检测：对每个实体，将所有新旧边和观察值交给 LLM，
   检测语义否定/矛盾（如"有A产品"被"没有A产品"否定），移除被否定的旧事实

用法：
  python -m ingest.conflict_resolution --client-dir clients/baishan
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

from ingest.fact_extraction.service import load_graph, save_graph
from ingest.fact_extraction.models import KnowledgeGraph
from ingest.llm import LLMClient
from ingest.llm.client import get_reasoning_effort


_BASE_SOURCE_RE = re.compile(r"\s+\[(?:part|subpart)\s+\d+\]$")

_OBS_RELATION_RE = re.compile(r"事实证据\((\w+)\):\s*(.+?)(?:；证据:|；来源:|$)")
_OBS_SOURCE_RE = re.compile(r"；来源:\s*(.+)$")


def _normalize_source_file(source_file: str) -> str:
    return _BASE_SOURCE_RE.sub("", str(source_file or "")).strip()


def _load_manifest(knowledge_dir: Path) -> set[str] | None:
    manifest_path = knowledge_dir / ".incremental_manifest.json"
    if not manifest_path.exists():
        return None
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        return {f for f in manifest.get("new_files", []) if f}
    except Exception:
        return None


def _parse_observation(obs: str) -> tuple[str | None, str | None]:
    rel_match = _OBS_RELATION_RE.search(obs)
    relation = rel_match.group(1) if rel_match else None
    src_match = _OBS_SOURCE_RE.search(obs)
    source_file = _normalize_source_file(src_match.group(1)) if src_match else None
    return relation, source_file


def _resolve_edge_conflicts(
    graph: KnowledgeGraph, new_files: set[str], detail_lines: list[str],
) -> int:
    """Deterministic: remove old edges that are exact duplicates of new edges
    (same source, relation, target). Different targets for the same relation
    are NOT conflicts — they are multi-valued and left to LLM semantic check."""
    entity_by_id = {e.id: e for e in graph.entities}
    groups: dict[tuple[str, str, str], list[tuple]] = defaultdict(list)
    for edge in graph.edges:
        sf = _normalize_source_file(edge.source_file)
        groups[(edge.source, edge.relation, edge.target)].append((edge, sf))

    to_remove: set[str] = set()
    for (source, relation, target), items in groups.items():
        if len(items) <= 1:
            continue
        new_items = [(e, sf) for e, sf in items if sf in new_files]
        old_items = [(e, sf) for e, sf in items if sf and sf not in new_files]
        if not new_items or not old_items:
            continue
        src_name = entity_by_id.get(source, source).name if source in entity_by_id else source
        tgt_name = entity_by_id.get(target, target).name if target in entity_by_id else target
        for e, sf in old_items:
            to_remove.add(e.id)
            detail_lines.append(
                f"  [DET] 去重: {src_name} --{relation}--> {tgt_name}"
                f"  (旧来源: {sf}, 新文件已提供相同事实)"
            )

    if to_remove:
        graph.edges = [e for e in graph.edges if e.id not in to_remove]
    return len(to_remove)


_SEMANTIC_CONFLICT_SYSTEM_PROMPT = (
    "你是知识图谱冲突检测专家。对于同一实体，判断新事实是否在语义上否定或矛盾旧事实。\n"
    "只有语义上直接矛盾的事实才算冲突：\n"
    "- '有A产品'被'没有A产品'否定 → 冲突\n"
    "- '并发5000'被'并发10000'更新 → 冲突\n"
    "- '提供A产品'被'A产品已下线'否定 → 冲突\n"
    "不冲突的情况：\n"
    "- 不同维度的事实（如'有A产品'和'支持B功能'）\n"
    "- 新事实未涉及的旧事实\n"
    "返回纯JSON，不包含markdown或解释。"
)


def _resolve_semantic_conflicts_llm(
    graph: KnowledgeGraph,
    new_files: set[str],
    llm: LLMClient,
    detail_lines: list[str],
) -> tuple[int, int]:
    """LLM-assisted: for each entity with both new and old data, detect
    semantic contradictions (negation, value updates) and remove old facts."""
    outgoing: dict[str, list] = defaultdict(list)
    incoming: dict[str, list] = defaultdict(list)
    for edge in graph.edges:
        outgoing[edge.source].append(edge)
        incoming[edge.target].append(edge)

    entity_by_id = {e.id: e for e in graph.entities}

    edges_to_remove: set[str] = set()
    obs_to_remove: dict[str, list[str]] = defaultdict(list)

    for entity in graph.entities:
        all_edges = outgoing.get(entity.id, []) + incoming.get(entity.id, [])
        old_edges: list = []
        new_edges: list = []
        for e in all_edges:
            sf = _normalize_source_file(e.source_file)
            if sf in new_files:
                new_edges.append(e)
            elif sf:
                old_edges.append(e)

        old_obs: list[str] = []
        new_obs: list[str] = []
        for obs in entity.observations:
            _, sf = _parse_observation(obs)
            if sf and sf in new_files:
                new_obs.append(obs)
            elif sf:
                old_obs.append(obs)

        if not new_edges and not new_obs:
            continue
        if not old_edges and not old_obs:
            continue

        detail_lines.append(f"  [LLM] 分析实体: {entity.name} (旧边:{len(old_edges)} 新边:{len(new_edges)} 旧观察:{len(old_obs)} 新观察:{len(new_obs)})")

        lines: list[str] = []
        edge_id_map: dict[str, str] = {}
        obs_text_map: dict[str, str] = {}

        for idx, e in enumerate(old_edges):
            src_name = entity_by_id.get(e.source, e.source).name if e.source in entity_by_id else e.source
            tgt_name = entity_by_id.get(e.target, e.target).name if e.target in entity_by_id else e.target
            role = "出" if e.source == entity.id else "入"
            lines.append(f"[E{idx}] (旧,{role}) {src_name} --{e.relation}--> {tgt_name}")
            edge_id_map[f"E{idx}"] = e.id

        for idx, e in enumerate(new_edges):
            src_name = entity_by_id.get(e.source, e.source).name if e.source in entity_by_id else e.source
            tgt_name = entity_by_id.get(e.target, e.target).name if e.target in entity_by_id else e.target
            role = "出" if e.source == entity.id else "入"
            lines.append(f"[N{idx}] (新,{role}) {src_name} --{e.relation}--> {tgt_name}")

        for idx, obs in enumerate(old_obs):
            lines.append(f"[O{idx}] (旧观察) {obs}")
            obs_text_map[f"O{idx}"] = obs

        for idx, obs in enumerate(new_obs):
            lines.append(f"[P{idx}] (新观察) {obs}")

        user_prompt = (
            f"实体: {entity.name}\n\n"
            f"事实列表:\n" + "\n".join(lines) + "\n\n"
            f"哪些旧事实被新事实语义上否定或矛盾？\n"
            f"1. 语义直接矛盾才算冲突（如'有A产品'被'没有A产品'否定）\n"
            f"2. 同一属性不同值算冲突（如'并发5000'被'并发10000'取代）\n"
            f"3. 不同维度不冲突（如'有A产品'和'支持B功能'不冲突）\n"
            f"4. 新事实未涉及的旧事实不算冲突\n"
            f'返回JSON: {{"remove_edges": ["E0"], "remove_observations": ["O0"]}}'
        )

        try:
            response = llm.chat(
                system=_SEMANTIC_CONFLICT_SYSTEM_PROMPT,
                user=user_prompt,
                max_tokens=4096,
                reasoning_effort=get_reasoning_effort("CONFLICT", "none"),
            )
            content = response.content.strip()
            start = content.find("{")
            end = content.rfind("}")
            if start >= 0 and end > start:
                parsed = json.loads(content[start:end + 1])
                for key in parsed.get("remove_edges", []):
                    if key in edge_id_map:
                        edges_to_remove.add(edge_id_map[key])
                        detail_lines.append(f"    [LLM] 移除边 {key}: {entity.name} 的旧边 {edge_id_map[key]}")
                for key in parsed.get("remove_observations", []):
                    if key in obs_text_map:
                        obs_to_remove[entity.id].append(obs_text_map[key])
                        detail_lines.append(f"    [LLM] 移除观察 {key}: {obs_text_map[key][:80]}...")
        except Exception as e:
            print(f"  [WARN] LLM semantic conflict detection failed for {entity.name}: {e}")

    if edges_to_remove:
        graph.edges = [e for e in graph.edges if e.id not in edges_to_remove]

    removed_obs = 0
    for entity in graph.entities:
        if entity.id in obs_to_remove:
            remove_set = set(obs_to_remove[entity.id])
            before = len(entity.observations)
            entity.observations = [o for o in entity.observations if o not in remove_set]
            removed_obs += before - len(entity.observations)

    return len(edges_to_remove), removed_obs


def resolve_conflicts(client_dir: str, model: str | None = None) -> dict:
    """Resolve entity and attribute conflicts after incremental update."""
    client_path = Path(client_dir)
    knowledge_dir = client_path / "knowledge"
    graph_path = knowledge_dir / "knowledge_graph.json"

    print("=" * 60)
    print(f"Conflict Resolution — {client_path.name}")
    print("=" * 60)

    new_files = _load_manifest(knowledge_dir)
    if new_files is None:
        print("  No incremental manifest found. Skipping.")
        return {"skipped": True, "reason": "no_manifest"}

    if not new_files:
        print("  Manifest is empty. Skipping.")
        return {"skipped": True, "reason": "empty_manifest"}

    print(f"  New files: {len(new_files)}")
    for f in sorted(new_files):
        print(f"    - {f}")

    if not graph_path.exists():
        print("  knowledge_graph.json not found. Skipping.")
        return {"skipped": True, "reason": "no_graph"}

    detail_lines: list[str] = []
    graph = load_graph(client_dir)
    print(f"  Graph: {len(graph.entities)} entities, {len(graph.edges)} edges")

    print(f"\n[1/2] Deterministic edge conflict resolution...")
    removed_edges_det = _resolve_edge_conflicts(graph, new_files, detail_lines)
    print(f"  Removed {removed_edges_det} conflicting old edge(s)")

    print(f"\n[2/2] LLM semantic conflict resolution...")
    api_key = (
        os.environ.get("LLM_API_KEY")
        or os.environ.get("DEEPSEEK_API_KEY")
        or ""
    ).strip()

    removed_edges_llm = 0
    removed_observations = 0
    if api_key:
        llm = LLMClient(model=model, api_key=api_key)
        removed_edges_llm, removed_observations = _resolve_semantic_conflicts_llm(
            graph, new_files, llm, detail_lines,
        )
        print(f"  Removed {removed_edges_llm} semantically contradicted edge(s)")
        print(f"  Removed {removed_observations} superseded observation(s)")
    else:
        print("  [WARN] No LLM API key configured. Semantic conflict detection skipped.")

    total_removed_edges = removed_edges_det + removed_edges_llm

    save_graph(graph, client_dir)
    print(f"\n  Graph after: {len(graph.entities)} entities, {len(graph.edges)} edges")

    # Manifest is kept for merge_export to read new_files for entity resolution
    detail_log = knowledge_dir / ".pipeline_logs" / "resolve_conflicts_detail.log"
    detail_log.parent.mkdir(parents=True, exist_ok=True)
    detail_log.write_text(
        f"Conflict Resolution Detail — {client_path.name}\n"
        f"{'=' * 60}\n"
        f"New files: {sorted(new_files)}\n"
        f"Graph before: {len(graph.entities)} entities, {len(graph.edges) + total_removed_edges} edges\n"
        f"Removed edges (deterministic): {removed_edges_det}\n"
        f"Removed edges (LLM semantic): {removed_edges_llm}\n"
        f"Removed observations (LLM semantic): {removed_observations}\n"
        f"{'=' * 60}\n\n"
        + "\n".join(detail_lines),
        encoding="utf-8",
    )
    print(f"  Detail log: {detail_log.name}")

    return {
        "removed_edges": total_removed_edges,
        "removed_observations": removed_observations,
        "total_entities": len(graph.entities),
        "total_edges": len(graph.edges),
    }


def main():
    parser = argparse.ArgumentParser(description="解决增量更新中的实体和属性冲突")
    parser.add_argument("--client-dir", required=True, help="Client directory path")
    parser.add_argument("--model", default=None, help="LLM model name")
    args = parser.parse_args()

    result = resolve_conflicts(args.client_dir, model=args.model)
    if isinstance(result, dict) and not result.get("skipped"):
        print(f"\nDone. Removed {result['removed_edges']} edge(s) and "
              f"{result['removed_observations']} observation(s).")


if __name__ == "__main__":
    main()
