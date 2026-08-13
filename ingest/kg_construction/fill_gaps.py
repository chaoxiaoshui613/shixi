"""
Fill knowledge gaps using Alibaba Cloud Bailian (DashScope) API.

Pipeline:
---------
read knowledge_graph.json + knowledge_gaps.json
    ↓
sort gaps into two phases (definitions first, then relations)
    ↓
for each gap:
    build context → call LLM → extract JSON → apply to KG
    ↓
save checkpoint every 10 gaps
    ↓
write knowledge_graph_enhanced.json (original is read-only)

Key design decisions:
---------------------
- **Two-phase processing**: definitions/variants (Phase 1) before relations (Phase 2).
  Processing relations before definitions leads to poor inference quality because
  the LLM lacks entity context.
- **Checkpoint resume**: saves partial state every 10 gaps → `knowledge_graph_enhanced_partial.json`.
  On restart, auto-detects checkpoint or previous enhanced file to resume.
- **Original read-only**: `knowledge_graph.json` is never modified. All changes go to
  `knowledge_graph_enhanced.json` (final) or `_partial.json` (checkpoint).
- **Model fallback**: comma-separated model list (e.g. qwen-plus,deepseek-v4-flash).
  Primary model fails → auto-switch to next in list.
- **Variant as observation only**: aliases go into `observations` ("变体(补齐): ..."),
  NOT as `has_variant` edges, to avoid creating edges to non-existent entities.
- **--limit respects phase order**: limit applied AFTER sorting, so `--limit 50`
  always takes from Phase 1 first.
"""
from __future__ import annotations

import argparse
import json
import hashlib
import time
from copy import deepcopy
from pathlib import Path
from typing import Any
import traceback
from ingest.llm.client import get_reasoning_effort, reasoning_request_options

# 项目根目录（ingest/kg_construction/ 的上一级的上一级的上一级），确保从任意位置运行都能找到文件
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

try:
    from openai import OpenAI
except ImportError:
    print("请先安装 openai: pip install openai")
    raise


# ============ CONFIG ============
# Default OpenAI-compatible endpoint. The pipeline passes --base-url explicitly,
# so this remains only for standalone backward-compatible use.
DEFAULT_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
# Default model; can be overridden via --model (supports comma-separated list)
DEFAULT_MODEL = "qwen-plus"
# Process gaps one-by-one; small models (3B/7B local) have limited context windows
BATCH_SIZE = 1
MAX_RETRIES = 3
RETRY_DELAY = 2

# Valid relation types — used in prompts to constrain LLM output
VALID_RELATIONS = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "certifies", "requires", "synonym_of",
    "deployed_in", "competes_with", "has_variant", "has_definition",
]

MAX_RELATIONS_PER_GAP = 5

PRIORITY_ORDER = {
    "missing_definition": 0,
    "orphan_entity": 1,
    "no_semantic_relations": 2,
    "low_connectivity": 3,
    "missing_variant": 4,
}

GAP_SCOPE_TYPES = {
    "core": {"missing_definition", "orphan_entity", "no_semantic_relations"},
    "all": set(PRIORITY_ORDER),
}


class KnowledgeGapFiller:
    """Orchestrator for filling structural gaps in a knowledge graph via LLM.

    Handles 5 gap types across 2 processing phases:
        Phase 1: missing_definition, missing_variant  (entity-level enrichment)
        Phase 2: no_semantic_relations, low_connectivity, orphan_entity  (graph-level enrichment)

    Core flow per gap:
        build_context_entities() → _call_llm() → _extract_json() → apply_result()
    """

    def __init__(
        self,
        api_key: str,
        model: str = DEFAULT_MODEL,
        base_url: str = DEFAULT_BASE_URL,
    ):
        normalized_base_url = base_url.rstrip("/")
        if not normalized_base_url.endswith("/v1"):
            normalized_base_url += "/v1"
        self.client = OpenAI(api_key=api_key, base_url=normalized_base_url)
        # Support comma-separated model list for fallback
        self.models = [m.strip() for m in model.split(",") if m.strip()]
        if not self.models:
            self.models = [DEFAULT_MODEL]
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0
        self.last_error = ""
        self.reasoning_effort = get_reasoning_effort("FILL_GAPS")

    def _call_single_model(self, model: str, system_prompt: str, user_prompt: str) -> str:
        """Call a single model with exponential-backoff retry.

        Design: temperature=0.3 keeps output deterministic; max_tokens=2048
        is sufficient for definition/variant/relation JSON responses.
        Token counters are accumulated across the entire run for cost tracking.
        """
        for attempt in range(MAX_RETRIES):
            try:
                request_kwargs = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.0,
                    "max_tokens": 8192,
                }
                reasoning_options = reasoning_request_options(self.reasoning_effort)
                if reasoning_options:
                    request_kwargs["extra_body"] = reasoning_options
                resp = self.client.chat.completions.create(**request_kwargs)
                self.total_prompt_tokens += resp.usage.prompt_tokens if resp.usage else 0
                self.total_completion_tokens += resp.usage.completion_tokens if resp.usage else 0
                content = resp.choices[0].message.content or ""
                if not content.strip():
                    self.last_error = (
                        f"{model} returned empty content; finish_reason="
                        f"{getattr(resp.choices[0], 'finish_reason', '')}"
                    )
                    print(f"      [{model}] 尝试 {attempt+1}/{MAX_RETRIES} 失败: {self.last_error}")
                    if attempt < MAX_RETRIES - 1:
                        time.sleep(RETRY_DELAY * (attempt + 1))
                    continue
                finish_reason = getattr(resp.choices[0], 'finish_reason', '')
                if finish_reason == "length":
                    print(f"      [{model}] ⚠️ 响应被截断 (finish_reason=length), 尝试 {attempt+1}/{MAX_RETRIES}")
                    self.last_error = f"{model} response truncated (finish_reason=length)"
                    if attempt < MAX_RETRIES - 1:
                        time.sleep(RETRY_DELAY * (attempt + 1))
                    continue
                return content
            except Exception as e:
                self.last_error = f"{type(e).__name__}: {repr(e)}"
                print(f"      [{model}] 尝试 {attempt+1}/{MAX_RETRIES} 失败: {self.last_error}")
                detail = traceback.format_exc(limit=1).strip().splitlines()[-1]
                if detail and detail not in self.last_error:
                    print(f"        detail: {detail}")
                if attempt < MAX_RETRIES - 1:
                    time.sleep(RETRY_DELAY * (attempt + 1))
        return ""

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        """Call LLM with model fallback chain.

        Fallback chain (e.g. "qwen3.5-plus,deepseek-v4-flash,qwen3.7-max"):
            primary model → retry 3x → if all fail → switch to next model
        """
        self.last_error = ""
        for idx, model in enumerate(self.models):
            print(f"    🔄 使用模型: {model}")
            result = self._call_single_model(model, system_prompt, user_prompt)
            if result:
                return result
            if idx < len(self.models) - 1:
                print(f"    ⚠️ {model} 失败，切换到备用模型...")
                time.sleep(1)
        print(f"    ❌ 所有模型均失败: {self.last_error or 'no response content'}")
        return ""

    def _extract_json(self, text: str) -> dict:
        """Extract JSON from LLM response."""
        text = text.strip()
        # Try to find JSON block
        if "```json" in text:
            start = text.find("```json") + 7
            end = text.find("```", start)
            text = text[start:end].strip()
        elif "```" in text:
            start = text.find("```") + 3
            end = text.find("```", start)
            text = text[start:end].strip()
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            print(f"      [WARN] _extract_json: JSON 解析失败 (first 200 chars: {text[:200]})")
            return {}

    def _build_context_entities(self, kg: dict, target_entity: dict, max_entities: int = 80) -> str:
        """Build a concise entity list for LLM context.

        Context selection strategy (2-tier):
            1. Same-type entities  → LLM needs peers to infer taxonomy
            2. High-degree nodes   → graph "hub" nodes carry the most relational info
        Deduplication ensures no entity is listed twice.
        Limit to max_entities to stay within model context window.
        """
        target_type = target_entity.get("type", "")
        target_name = target_entity.get("name", "")

        # Priority 1: same type entities (e.g. other products if target is a product)
        same_type = [e for e in kg["entities"] if e.get("type") == target_type and e.get("id") != target_entity.get("id")]

        # Priority 2: high-degree nodes (connected to many edges)
        edge_counts = {}
        for edge in kg.get("edges", []):
            edge_counts[edge.get("source", "")] = edge_counts.get(edge.get("source", ""), 0) + 1
            edge_counts[edge.get("target", "")] = edge_counts.get(edge.get("target", ""), 0) + 1
        high_degree = sorted(edge_counts.items(), key=lambda x: -x[1])[:40]
        high_degree_ids = {k for k, _ in high_degree}
        high_degree_entities = [e for e in kg["entities"] if e.get("id") in high_degree_ids and e.get("id") != target_entity.get("id")]

        # Combine and deduplicate
        seen = set()
        context_entities = []
        for e in same_type + high_degree_entities:
            eid = e.get("id", "")
            if eid not in seen and eid != target_entity.get("id"):
                seen.add(eid)
                context_entities.append(e)

        # Limit to avoid exceeding context window
        context_entities = context_entities[:max_entities]

        lines = []
        for e in context_entities:
            evidence = [str(obs).strip() for obs in (e.get("observations", []) or []) if str(obs).strip()]
            line = f"- {e.get('name', '')} ({e.get('type', '')})"
            if evidence:
                line += f" | evidence: {self._shorten('；'.join(evidence[:2]), 160)}"
            lines.append(line)
        return "\n".join(lines)

    def _get_existing_relations(self, kg: dict, entity_id: str) -> list[dict]:
        """Get existing relations for an entity."""
        relations = []
        for edge in kg.get("edges", []):
            if edge.get("source") == entity_id and edge.get("target") != "__text__":
                relations.append({
                    "direction": "out",
                    "relation": edge.get("relation", ""),
                    "target": edge.get("target", ""),
                    "context": edge.get("context", ""),
                })
            elif edge.get("target") == entity_id and edge.get("source") != "__text__":
                relations.append({
                    "direction": "in",
                    "relation": edge.get("relation", ""),
                    "source": edge.get("source", ""),
                    "context": edge.get("context", ""),
                })
        return relations

    def _get_existing_observations(self, entity: dict) -> list[str]:
        """Get existing observations for an entity."""
        return entity.get("observations", []) or []

    def _shorten(self, text: str, limit: int = 180) -> str:
        value = " ".join(str(text or "").split())
        if len(value) <= limit:
            return value
        return value[: max(0, limit - 1)] + "…"

    def _entity_evidence_block(self, entity: dict | None, obs_limit: int = 3) -> str:
        if not entity:
            return "(entity not found)"
        lines = [f"id={entity.get('id', '')}; name={entity.get('name', '')}; type={entity.get('type', '')}"]
        observations = [str(obs).strip() for obs in (entity.get("observations", []) or []) if str(obs).strip()]
        if observations:
            lines.append("observations:")
            for obs in observations[:obs_limit]:
                lines.append(f"  - {self._shorten(obs)}")
        return "\n".join(lines)

    def _relation_evidence_block(self, kg: dict, entity_id: str, max_relations: int = 6) -> str:
        lines = []
        for edge in kg.get("edges", []):
            if edge.get("source") == entity_id and edge.get("target") != "__text__":
                other = self._find_entity(kg, edge.get("target", "")) or {}
                other_name = other.get("name", "") or other.get("id", "")
                lines.append(
                    f"  - out {edge.get('relation', '')} -> {other_name}; context={self._shorten(edge.get('context', ''), 140)}"
                )
            elif edge.get("target") == entity_id and edge.get("source") != "__text__":
                other = self._find_entity(kg, edge.get("source", "")) or {}
                other_name = other.get("name", "") or other.get("id", "")
                lines.append(
                    f"  - in {edge.get('relation', '')} <- {other_name}; context={self._shorten(edge.get('context', ''), 140)}"
                )
        return "\n".join(lines[:max_relations]) if lines else "(no existing relations)"

    def fill_missing_definition(self, kg: dict, gap: dict) -> dict:
        """Fill missing definition for an entity."""
        entity_name = gap["entity_name"]
        entity_type = gap["entity_type"]
        entity = self._find_entity(kg, gap["entity_id"])
        existing_obs = self._get_existing_observations(entity) if entity else []

        system_prompt = (
            "你是一个知识图谱领域专家。你的任务是为给定的技术实体提供简洁、准确的定义。"
            "只能基于实体名称、类型和已有证据来写定义；如果证据不足，不要靠常识补写，直接返回空字符串。"
            "只输出定义文本，不要有任何解释、前缀或格式化标记。"
        )

        user_prompt = (
            f"实体名称: {entity_name}\n"
            f"实体类型: {entity_type}\n"
        )
        if entity:
            user_prompt += f"已有证据:\n{self._entity_evidence_block(entity)}\n"
        user_prompt += "\n请用1-2句话给出这个实体的精确定义。"

        result_text = self._call_llm(system_prompt, user_prompt)
        result_text = result_text.strip().strip('"').strip("'")
        if not result_text:
            return {}
        return {"definition": result_text}

    def fill_missing_variant(self, kg: dict, gap: dict) -> dict:
        """Fill missing variants/aliases for an entity."""
        entity_name = gap["entity_name"]
        entity_type = gap["entity_type"]

        system_prompt = (
            "你是一个知识图谱领域专家。请只列出在已有证据中明确出现过的别名、缩写或变体写法。"
            "不要根据常识猜测常见别名。只输出 JSON 格式，不要其他内容。"
        )

        user_prompt = (
            f"实体名称: {entity_name}\n"
            f"实体类型: {entity_type}\n\n"
            f"已有证据:\n{self._entity_evidence_block(self._find_entity(kg, gap['entity_id']))}\n\n"
            "请列出这个实体在证据中明确出现过的别名、缩写或变体写法（如有）。"
            "如果证据里没有明确变体，返回空数组。\n\n"
            "输出格式（严格 JSON）:\n"
            '{"variants": ["变体1", "变体2"]}'
        )

        result_text = self._call_llm(system_prompt, user_prompt)
        if not result_text:
            return {}
        data = self._extract_json(result_text)
        return {"variants": data.get("variants", [])}

    def fill_semantic_relations(self, kg: dict, gap: dict) -> dict:
        """Fill semantic relations for entities with low connectivity or no semantic relations."""
        entity_name = gap["entity_name"]
        entity_type = gap["entity_type"]
        entity_id = gap["entity_id"]
        entity = self._find_entity(kg, entity_id)

        context_entities = self._build_context_entities(kg, entity or {"id": entity_id, "name": entity_name, "type": entity_type})
        existing_rels = self._get_existing_relations(kg, entity_id)
        existing_obs = self._get_existing_observations(entity) if entity else []

        rel_summary = ""
        if existing_rels:
            rel_lines = []
            for r in existing_rels[:10]:
                if r.get("direction") == "out":
                    rel_lines.append(
                        f"  - {entity_name} --[{r['relation']}]--> {r['target']}; context={self._shorten(r.get('context', ''), 140)}"
                    )
                else:
                    rel_lines.append(
                        f"  - {r['source']} --[{r['relation']}]--> {entity_name}; context={self._shorten(r.get('context', ''), 140)}"
                    )
            rel_summary = "\n".join(rel_lines)

        system_prompt = (
            "你是一个知识图谱领域专家。请只根据给定证据分析目标实体与现有实体之间是否存在直接支持的技术关系。"
            "不要根据领域常识、行业联想或名字相似度自行扩展关系。"
            "如果证据不直接支持，就返回空关系列表。只输出 JSON 格式，不要其他内容。"
        )

        user_prompt = (
            f"目标实体: {entity_name} (类型: {entity_type})\n\n"
            f"目标实体证据:\n{self._entity_evidence_block(entity)}\n\n"
            f"现有相关实体:\n{context_entities}\n\n"
        )
        if existing_obs:
            user_prompt += f"已有描述: {existing_obs[0][:150]}...\n\n"
        if rel_summary:
            user_prompt += f"已有关系:\n{rel_summary}\n\n"

        user_prompt += (
            "请完成以下任务:\n"
            "1. 如果该实体缺少定义，只在现有观察或上下文能直接支撑时生成1句话定义；否则留空\n"
            "2. 只分析该实体与'现有相关实体'中哪些实体存在直接支持的技术关系\n"
            "3. 只使用以下关系类型之一: depends_on, provides, part_of, is_a, uses, supports, "
            "has_capability, enhances, prevents, requires, certifies, complies_with, synonym_of\n"
            "4. 最多返回5条关系；如果没有直接证据支持，返回空数组\n\n"
            "输出格式（严格 JSON）:\n"
            '{\n'
            '  "definition": "定义文本（如已有定义可留空）",\n'
            '  "relations": [\n'
            '    {"target": "目标实体名称", "relation": "关系类型", "context": "关系描述（1句话）"}\n'
            '  ]\n'
            '}'
        )

        result_text = self._call_llm(system_prompt, user_prompt)
        if not result_text:
            return {}
        data = self._extract_json(result_text)
        if not data:
            return {}
        return {
            "definition": data.get("definition", ""),
            "relations": data.get("relations", []),
        }

    def fill_orphan_entity(self, kg: dict, gap: dict) -> dict:
        """Fill definition and relations for orphan entities."""
        # Same as semantic relations but with stronger emphasis on finding connections
        return self.fill_semantic_relations(kg, gap)

    def _find_entity(self, kg: dict, entity_id: str) -> dict | None:
        """Lookup entity by id. Returns None if not found (orphan entity case)."""
        for e in kg["entities"]:
            if e.get("id") == entity_id:
                return e
        return None

    def _generate_edge_id(self, source: str, relation: str, target: str) -> str:
        """Generate a unique edge id from source-relation-target hash."""
        h = hashlib.md5(f"{source}--{relation}--{target}".encode()).hexdigest()[:8]
        return f"{source}--{h}"

    def apply_result(self, kg: dict, gap: dict, result: dict) -> dict:
        """Apply fill result to knowledge graph. Returns summary of changes."""
        entity_id = gap["entity_id"]
        entity_name = gap["entity_name"]
        gap_type = gap["type"]
        changes = {"gap_type": gap_type, "entity_id": entity_id, "added_observations": 0, "added_edges": 0}

        entity = self._find_entity(kg, entity_id)
        if not entity:
            print(f"    ⚠️ 实体未找到: {entity_id}")
            return changes

        # Apply definition
        definition = result.get("definition", "").strip()
        if definition and len(definition) > 5:
            if "observations" not in entity:
                entity["observations"] = []
            # Avoid duplicate: skip if definition text is already in observations
            existing_text = " ".join(entity.get("observations", []))
            if definition not in existing_text:
                entity["observations"].append(f"定义(补齐): {definition}")
                changes["added_observations"] += 1

        # Apply variants.
        # Design decision: write variants into observations only, NEVER create edges.
        # Reason: variant names (e.g. "云盾") may not exist as entities in the graph.
        # Creating has_variant edges to non-existent targets would break graph integrity.
        variants = result.get("variants", [])
        if variants:
            if "observations" not in entity:
                entity["observations"] = []
            variant_str = ", ".join(variants)
            existing_text = " ".join(entity.get("observations", []))
            if variant_str not in existing_text:
                entity["observations"].append(f"变体(补齐): {variant_str}")
                changes["added_observations"] += 1

        # Apply relations
        relations = result.get("relations", [])[:MAX_RELATIONS_PER_GAP]
        for rel in relations:
            target_name = rel.get("target", "").strip()
            relation_type = rel.get("relation", "").strip()
            context = rel.get("context", "").strip()

            if not target_name or not relation_type:
                continue

            # Find target entity id by name
            target_entity = None
            for e in kg["entities"]:
                if e.get("name") == target_name or e.get("id") == target_name:
                    target_entity = e
                    break

            if not target_entity:
                # Try fuzzy match
                for e in kg["entities"]:
                    if target_name.lower() in e.get("name", "").lower() or e.get("name", "").lower() in target_name.lower():
                        target_entity = e
                        break

            if not target_entity:
                continue

            target_id = target_entity["id"]
            if target_id == entity_id:
                continue

            # Check if edge already exists
            existing_edge = any(
                e.get("source") == entity_id and e.get("relation") == relation_type and e.get("target") == target_id
                for e in kg.get("edges", [])
            )
            if existing_edge:
                continue

            edge_id = self._generate_edge_id(entity_id, relation_type, target_id)
            kg["edges"].append({
                "id": edge_id,
                "source": entity_id,
                "relation": relation_type,
                "target": target_id,
                "confidence": "ai_generated",
                "source_file": "gap_filled",
                "context": context or f"{entity_name} {relation_type} {target_name}",
            })
            changes["added_edges"] += 1

        return changes

    def process_gap(self, kg: dict, gap: dict, index: int, total: int) -> dict:
        """Process a single gap."""
        self.last_error = ""
        gap_type = gap["type"]
        entity_name = gap["entity_name"]
        severity = gap.get("severity", "unknown")

        print(f"\n[{index+1}/{total}] {entity_name} | {gap_type} | severity={severity}")

        if gap_type == "missing_definition":
            result = self.fill_missing_definition(kg, gap)
        elif gap_type == "missing_variant":
            result = self.fill_missing_variant(kg, gap)
        elif gap_type in ("no_semantic_relations", "low_connectivity"):
            result = self.fill_semantic_relations(kg, gap)
        elif gap_type == "orphan_entity":
            result = self.fill_orphan_entity(kg, gap)
        else:
            print(f"    ⏭️ 跳过未知类型: {gap_type}")
            return {}

        if not result:
            print(f"    ❌ LLM 返回空结果")
            self.last_error = self.last_error or "LLM returned empty result"
            return {}

        changes = self.apply_result(kg, gap, result)
        print(f"    ✅ +{changes['added_observations']} observations, +{changes['added_edges']} edges")
        return changes

    def fill_all(
        self,
        client_dir: str,
        api_key: str,
        model: str,
        limit: int = 0,
        offset: int = 0,
        gap_scope: str = "core",
        force: bool = False,
    ) -> None:
        """Main entry: process all gaps and output enhanced knowledge graph.

        Execution flow:
        ---------------
        read knowledge_graph.json + knowledge_gaps.json
            ↓
        sort gaps → Phase 1 (definitions/variants) + Phase 2 (relations)
            ↓
        detect checkpoint → resume from _partial.json or _enhanced.json
            ↓
        apply --limit / --offset (after sorting → limit hits Phase 1 first)
            ↓
        for each gap:
            process_gap() → apply_result() → accumulate changes
            save checkpoint every 10 gaps
            ↓
        write knowledge_graph_enhanced.json
        if complete → clean up checkpoint, remove processed_gap_ids from meta
        if partial  → keep checkpoint for next resume
        """
        kg_path = Path(client_dir) / "knowledge" / "knowledge_graph.json"
        gaps_path = Path(client_dir) / "knowledge" / "knowledge_gaps.json"
        output_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced.json"
        checkpoint_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced_partial.json"

        print(f"📖 读取知识图谱: {kg_path}")
        with open(kg_path, "r", encoding="utf-8") as f:
            kg = json.load(f)

        print(f"📖 读取 gaps: {gaps_path}")
        with open(gaps_path, "r", encoding="utf-8") as f:
            gaps_data = json.load(f)

        gaps = gaps_data["structural_gaps"]
        total_gaps = len(gaps)
        print(f"\n📊 统计:")
        print(f"   实体总数: {len(kg['entities'])}")
        print(f"   关系总数: {len(kg.get('edges', []))}")
        print(f"   Gaps 总数: {total_gaps}")
        print(f"   模型: {model}")

        gap_scope = (gap_scope or "core").strip().lower()
        if gap_scope not in GAP_SCOPE_TYPES:
            raise ValueError(f"unsupported gap scope: {gap_scope}. Use core or all.")

        # --- Priority sorting ---
        # Custom priority: definitions first, then isolated entities, then relations,
        # then low-connectivity, finally variants (aliases only affect search recall).
        #
        # Rationale:
        #   0. missing_definition    — entity has no meaning without a definition
        #   1. orphan_entity         — isolated nodes need to be wired into the graph
        #   2. no_semantic_relations — has definition but no meaningful connections
        #   3. low_connectivity      — already has 1-2 edges, marginal value to add more
        #   4. missing_variant       — aliases only improve search recall, lowest priority
        PRIORITY_ORDER = {
            "missing_definition": 0,
            "orphan_entity": 1,
            "no_semantic_relations": 2,
            "low_connectivity": 3,
            "missing_variant": 4,
        }
        gaps.sort(key=lambda g: PRIORITY_ORDER.get(g["type"], 99))
        for p in range(5):
            count = sum(1 for g in gaps if PRIORITY_ORDER.get(g["type"]) == p)
            names = ["定义缺失", "孤立实体", "缺少语义关系", "连接度过低", "缺少别名"]
            print(f"   优先级 {p} ({names[p]}): {count} 个")

        scope_types = GAP_SCOPE_TYPES[gap_scope]
        gaps_in_scope = [g for g in gaps if g.get("type") in scope_types]
        skipped_by_scope = len(gaps) - len(gaps_in_scope)
        print(f"   Gap fill scope: {gap_scope} ({len(gaps_in_scope)} in scope, {skipped_by_scope} skipped by scope)")

        # --- Checkpoint / Resume ---
        # Resume priority:
        #   1. knowledge_graph_enhanced_partial.json  (explicit checkpoint)
        #   2. knowledge_graph_enhanced.json         (previous partial run)
        #   3. None → start from scratch
        processed_ids = set()
        if force:
            print(f"\n🔄 --force 模式: 忽略检查点和旧结果，从头开始")
        elif checkpoint_path.exists():
            print(f"\n💾 发现检查点: {checkpoint_path}")
            with open(checkpoint_path, "r", encoding="utf-8") as f:
                checkpoint = json.load(f)
            kg = checkpoint
            processed_ids = set(checkpoint.get("meta", {}).get("processed_gap_ids", []))
            print(f"   已处理: {len(processed_ids)} 个 gaps")
        elif output_path.exists():
            print(f"\n💾 发现上次的部分结果: {output_path}")
            with open(output_path, "r", encoding="utf-8") as f:
                prev = json.load(f)
            prev_processed = prev.get("meta", {}).get("processed_gap_ids", [])
            if prev_processed:
                kg = prev
                processed_ids = set(prev_processed)
                print(f"   已处理: {len(processed_ids)} 个 gaps")
            else:
                print(f"   无断点信息，从头开始")

        # --- Apply limit / offset ---
        # 1. First filter out already-processed gaps (from checkpoint resume).
        # 2. Then apply --offset (skip first N *new* gaps).
        # 3. Then apply --limit (take at most N *new* gaps).
        #
        # This way --limit 300 always means "process up to 300 NEW gaps",
        # regardless of how many were already done.
        gaps_to_process = [g for g in gaps_in_scope if g["id"] not in processed_ids]

        if offset > 0:
            gaps_to_process = gaps_to_process[offset:]
        if limit > 0:
            gaps_to_process = gaps_to_process[:limit]

        print(f"\n🚀 待处理 gaps: {len(gaps_to_process)}")

        total_changes = {"observations": 0, "edges": 0}
        processed_gap_ids = list(processed_ids)
        failed_gaps: list[dict[str, Any]] = []

        for i, gap in enumerate(gaps_to_process):
            global_index = offset + i + len(processed_ids)
            changes = self.process_gap(kg, gap, global_index, total_gaps)
            if not changes and self.last_error:
                failed_gaps.append({
                    "gap_id": gap.get("id", ""),
                    "entity_id": gap.get("entity_id", ""),
                    "entity_name": gap.get("entity_name", ""),
                    "type": gap.get("type", ""),
                    "severity": gap.get("severity", ""),
                    "error": self.last_error,
                })
            if changes:
                total_changes["observations"] += changes.get("added_observations", 0)
                total_changes["edges"] += changes.get("added_edges", 0)
            processed_gap_ids.append(gap["id"])

            # Save checkpoint every 10 gaps (enables resuming after crash / interruption)
            if (i + 1) % 10 == 0:
                kg["meta"]["processed_gap_ids"] = processed_gap_ids
                with open(checkpoint_path, "w", encoding="utf-8") as f:
                    json.dump(kg, f, indent=2, ensure_ascii=False)
                print(f"   💾 检查点已保存 ({i+1}/{len(gaps_to_process)})")

        # --- Final save ---
        kg["meta"]["enhanced_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        kg["meta"]["enhanced_by"] = f"fill_gaps_v2 ({model})"
        kg["meta"]["total_gaps_processed"] = len(processed_gap_ids)
        kg["meta"]["gap_fill_scope"] = gap_scope
        kg["meta"]["total_gaps_in_scope"] = len(gaps_in_scope)
        kg["meta"]["added_observations"] = total_changes["observations"]
        kg["meta"]["added_edges"] = total_changes["edges"]
        kg["meta"]["prompt_tokens"] = self.total_prompt_tokens
        kg["meta"]["completion_tokens"] = self.total_completion_tokens
        kg["meta"]["processed_gap_ids"] = processed_gap_ids

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(kg, f, indent=2, ensure_ascii=False)
        failed_path = Path(client_dir) / "knowledge" / "failed_gaps.json"
        with open(failed_path, "w", encoding="utf-8") as f:
            json.dump(failed_gaps, f, indent=2, ensure_ascii=False)

        # --- Completion vs partial cleanup ---
        # Complete run: remove processed_gap_ids from final output (clean meta)
        #               and delete checkpoint file.
        # Partial run:  keep processed_gap_ids in both files for next resume.
        in_scope_ids = {g["id"] for g in gaps_in_scope}
        processed_in_scope = in_scope_ids.intersection(processed_gap_ids)
        is_complete = len(processed_in_scope) >= len(in_scope_ids)
        if is_complete:
            if gap_scope == "all":
                del kg["meta"]["processed_gap_ids"]
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(kg, f, indent=2, ensure_ascii=False)
            if gap_scope == "all" and checkpoint_path.exists():
                checkpoint_path.unlink()
            print(f"\n{'='*50}")
            print(f"🎉 全部补齐完成!")
        else:
            with open(checkpoint_path, "w", encoding="utf-8") as f:
                json.dump(kg, f, indent=2, ensure_ascii=False)
            print(f"\n{'='*50}")
            print(f"✅ 本批次完成 (部分运行)")
            print(f"   已处理: {len(processed_gap_ids)}/{total_gaps}")
            print(f"   检查点已保存，重启后可继续")

        print(f"   输出文件: {output_path}")
        print(f"   新增 observations: {total_changes['observations']}")
        print(f"   新增 edges: {total_changes['edges']}")
        print(f"   Prompt tokens: {self.total_prompt_tokens}")
        print(f"   Completion tokens: {self.total_completion_tokens}")
        print(f"{'='*50}")


def main():
    parser = argparse.ArgumentParser(description="Fill knowledge gaps using Bailian Qwen API")
    parser.add_argument("--client-dir", default="clients/baishan", help="Path to client directory")
    parser.add_argument("--api-key", required=True, help="Bailian (DashScope) API key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Model name (default: qwen-plus)")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help="OpenAI-compatible API URL")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of gaps to process (0 = all)")
    parser.add_argument("--offset", type=int, default=0, help="Offset to start from")
    parser.add_argument(
        "--gap-scope",
        choices=["core", "all"],
        default="core",
        help="core = priorities 0-2 only; all = priorities 0-4",
    )
    parser.add_argument("--force", action="store_true", help="忽略检查点和旧结果，从原始 knowledge_graph.json 重新开始")
    args = parser.parse_args()

    filler = KnowledgeGapFiller(api_key=args.api_key, model=args.model, base_url=args.base_url)
    filler.fill_all(args.client_dir, args.api_key, args.model, args.limit, args.offset, args.gap_scope, force=args.force)


if __name__ == "__main__":
    main()
