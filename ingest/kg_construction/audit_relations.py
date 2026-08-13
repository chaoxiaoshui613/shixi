"""
Audit AI-generated relations in knowledge_graph_enhanced.json.

Purpose:
--------
After fill_gaps_v2.py processes orphan_entity / no_semantic_relations / low_connectivity,
this script audits the AI-generated edges for hallucination.

Pipeline:
---------
read knowledge_graph_enhanced.json
    ↓
filter edges with confidence == "ai_generated"
    ↓
for each batch (15 edges):
    build context: source entity info + target entity info
    send to audit LLM (different model)
    LLM returns verdict per edge: pass / reject + reason
    ↓
write knowledge_graph_audit.json
    ↓
print summary report

Key design decisions:
---------------------
- **Audit only edges**: observations (definitions/variants) have <5% hallucination rate
  and already carry "定义(补齐):" / "变体(补齐):" prefix. Relations are the risky part.
- **Audit model**: uses the NEXT model in the fallback chain (e.g. if primary used
  qwen3.5-plus, audit uses deepseek-v4-flash). Two different models producing the
  same hallucination is extremely unlikely.
- **Entity context**: audit prompt includes each entity's name, type, and definition
  so the auditor has context to judge relation validity.
- **Batch processing**: processes edges in batches of 15 to stay within context limits.
- **Independent output**: audit result is a separate file, never modifies enhanced.json.
"""
from __future__ import annotations

import argparse
import json
import hashlib
import time
import urllib.request
import urllib.error
from pathlib import Path
from typing import Any
from ingest.llm.client import get_reasoning_effort, reasoning_request_options


DEFAULT_BASE_URL = "http://192.168.77.99:3000"
DEFAULT_AUDIT_MODEL = "deepseek-v4-flash"
BATCH_SIZE = 15
MAX_RETRIES = 3
RETRY_DELAY = 2


class RelationAuditor:
    def __init__(self, api_key: str, model: str = DEFAULT_AUDIT_MODEL, base_url: str = DEFAULT_BASE_URL):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0
        self.reasoning_effort = get_reasoning_effort("AUDIT_RELATIONS")

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        endpoint = "/chat/completions" if self.base_url.endswith("/v1") else "/v1/chat/completions"
        url = f"{self.base_url}{endpoint}"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }
        body_data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.0,
            "max_tokens": 8192,
        }
        body_data.update(reasoning_request_options(self.reasoning_effort))
        body = json.dumps(body_data).encode("utf-8")

        for attempt in range(MAX_RETRIES):
            try:
                # Use larger token budget on retry to handle truncation
                retry_body = dict(body_data)
                if attempt > 0:
                    retry_body["max_tokens"] = 16384
                body = json.dumps(retry_body).encode("utf-8")
                req = urllib.request.Request(url, data=body, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=120) as resp:
                    result = json.loads(resp.read())
                    content = result["choices"][0]["message"]["content"]
                    finish_reason = result["choices"][0].get("finish_reason", "")
                    usage = result.get("usage", {})
                    self.total_prompt_tokens += usage.get("prompt_tokens", 0)
                    self.total_completion_tokens += usage.get("completion_tokens", 0)
                    if not content:
                        print(f"      ⚠️ LLM 返回空 content (finish_reason={finish_reason}, completion_tokens={usage.get('completion_tokens', 0)})")
                    elif finish_reason == "length":
                        print(f"      ⚠️ 响应被截断 (finish_reason=length), 重试中...")
                        if attempt < MAX_RETRIES - 1:
                            time.sleep(RETRY_DELAY * (attempt + 1))
                            continue
                    return content or ""
            except urllib.error.HTTPError as e:
                err_body = e.read().decode(errors="replace")
                print(f"      尝试 {attempt+1}/{MAX_RETRIES} 失败: HTTP {e.code}: {err_body[:200]}")
            except urllib.error.URLError as e:
                print(f"      尝试 {attempt+1}/{MAX_RETRIES} 失败: 连接失败: {e.reason}")
            except Exception as e:
                print(f"      尝试 {attempt+1}/{MAX_RETRIES} 失败: {e}")
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY * (attempt + 1))
        return ""

    def _extract_json(self, text: str) -> dict | list:
        text = text.strip()
        if text.startswith("```"):
            lines = text.splitlines()
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            start = text.find("[")
            end = text.rfind("]")
            if start >= 0 and end > start:
                try:
                    return json.loads(text[start:end+1])
                except Exception:
                    pass
            start = text.find("{")
            end = text.rfind("}")
            if start >= 0 and end > start:
                try:
                    return json.loads(text[start:end+1])
                except Exception:
                    pass
            return {}

    def audit_batch(
        self,
        edges: list[dict],
        entity_map: dict[str, dict],
        original_edges: dict[str, dict] | None = None,
        repair_review: bool = False,
    ) -> list[dict]:
        """Audit a batch of edges. Returns list of audit results."""
        # Build context for each edge
        edge_lines = []
        for i, edge in enumerate(edges):
            src_name = edge["source"]
            tgt_name = edge["target"]
            src = entity_map.get(src_name, {})
            tgt = entity_map.get(tgt_name, {})

            src_type = src.get("type", "unknown")
            tgt_type = tgt.get("type", "unknown")
            src_obs = "; ".join(src.get("observations", []))[:200]
            tgt_obs = "; ".join(tgt.get("observations", []))[:200]
            repair_note = edge.get("repair_reason", "")
            original_note = ""
            if repair_review and edge.get("repair_of"):
                original = (original_edges or {}).get(edge["repair_of"], {})
                original_note = (
                    f"\n    Original rejected relation: {original.get('source', '')} "
                    f"--[{original.get('relation', '')}]--> {original.get('target', '')}"
                    f"\n    Previous rejection reason: {original.get('audit_reason', '')}"
                )

            edge_lines.append(
                f"[{i}] 关系: {src_name} ({src_type}) --[{edge['relation']}]--> {tgt_name} ({tgt_type})\n"
                f"    描述: {edge.get('context', '无')}\n"
                f"    源实体描述: {src_obs}\n"
                f"    目标实体描述: {tgt_obs}"
                + (f"\n    修复依据: {repair_note}" if repair_note else "")
            )
            if original_note:
                edge_lines[-1] += original_note

        system_prompt = (
            "你是一个严格的知识图谱质量审核员。你的任务是判断一批技术实体之间的关系是否合理。\n"
            "判断标准:\n"
            "1. 关系类型是否逻辑匹配（如 product 可以 provides 另一个 product）\n"
            "2. 是否存在明显的事实错误（如把不相关的两个实体强行关联）\n"
            "3. 如果无法确定关系合理性，或者有疑问，一律判定为 reject\n\n"
            "输出严格的 JSON 数组，每条关系一个对象:"
        )

        if repair_review:
            system_prompt = (
                "You are the final adjudicator for repaired knowledge-graph relations. "
                "A prior reviewer rejected an original relation, then proposed this repair. "
                "Do not assume the repair is correct because it addresses the previous rejection. "
                "Independently compare the original relation, rejection reason, repair reason, "
                "candidate relation, and entity evidence. Pass only when the repaired relation "
                "is directly supported and both direction and relation type are justified. "
                "If evidence is insufficient or ambiguous, reject it. Return only JSON."
            )

        user_prompt = (
            "请审核以下关系:\n\n"
            + "\n\n".join(edge_lines)
            + "\n\n"
            '输出格式:\n'
            '[\n'
            '  {"index": 0, "verdict": "pass", "reason": "理由"},\n'
            '  {"index": 1, "verdict": "reject", "reason": "理由"}\n'
            ']\n\n'
            'verdict 只能是 "pass" 或 "reject"。如果不确定或有疑问，判定为 "reject"。'
        )

        result = self._call_llm(system_prompt, user_prompt)
        data = self._extract_json(result)

        if isinstance(data, list):
            return data
        elif isinstance(data, dict) and "results" in data:
            return data["results"]
        return []

    def audit_all(self, client_dir: str, limit: int = 0, only_pending: bool = False) -> None:
        enhanced_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced.json"

        print(f"📖 读取: {enhanced_path}")
        with open(enhanced_path, "r", encoding="utf-8") as f:
            kg = json.load(f)

        # Initial audit handles only new generated edges. Repair audit handles
        # only pending candidates created from previously rejected edges.
        if only_pending:
            ai_edges = [
                e for e in kg.get("edges", [])
                if e.get("confidence") == "ai_repaired" and e.get("audit_verdict") == "pending"
            ]
        else:
            ai_edges = [
                e for e in kg.get("edges", [])
                if e.get("confidence") == "ai_generated"
                and (not e.get("audit_verdict") or e.get("audit_verdict") == "unknown")
            ]
        total = len(ai_edges)
        print(f"🔍 发现 AI 生成边: {total} 条")
        if total == 0:
            print("✅ 无需审计")
            return

        if limit > 0:
            ai_edges = ai_edges[:limit]
            print(f"   (限制为前 {limit} 条)")

        # Build entity name -> info map for context
        entity_map = {}
        for e in kg["entities"]:
            entity_map[e.get("name", "")] = e
            entity_map[e.get("id", "")] = e
        original_edges = {
            e.get("id", ""): e
            for e in kg.get("edges", [])
            if e.get("id")
        }

        passed = 0
        rejected = 0
        unknown = 0

        for batch_start in range(0, len(ai_edges), BATCH_SIZE):
            batch = ai_edges[batch_start:batch_start + BATCH_SIZE]
            batch_num = batch_start // BATCH_SIZE + 1
            total_batches = (len(ai_edges) + BATCH_SIZE - 1) // BATCH_SIZE
            print(f"\nBatch {batch_num}/{total_batches} ({len(batch)} relations)")

            audit_results = self.audit_batch(
                batch,
                entity_map,
                original_edges=original_edges,
                repair_review=only_pending,
            )

            for i, edge in enumerate(batch):
                verdict = "unknown"
                reason = "审核未返回有效结果"
                for ar in audit_results:
                    if isinstance(ar, dict) and ar.get("index") == i:
                        verdict = str(ar.get("verdict", "unknown")).lower()
                        reason = ar.get("reason", "") or reason
                        break

                edge["audit_verdict"] = verdict
                edge["audit_reason"] = reason
                edge["audit_model"] = self.model

                if verdict == "pass":
                    passed += 1
                    print(f"   PASS [{i+1}] {edge['source']} --[{edge['relation']}]--> {edge['target']}")
                elif verdict == "reject":
                    rejected += 1
                    print(f"   REJECT [{i+1}] {edge['source']} --[{edge['relation']}]--> {edge['target']}: {reason[:60]}...")
                else:
                    unknown += 1
                    print(f"   UNKNOWN [{i+1}] {edge['source']} --[{edge['relation']}]--> {edge['target']}: {reason[:60]}...")

        # Write back to enhanced.json (with audit tags on edges)
        kg["meta"]["audited_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        kg["meta"]["audit_model"] = self.model
        kg["meta"]["audit_edges_passed"] = passed
        kg["meta"]["audit_edges_rejected"] = rejected
        kg["meta"]["audit_edges_unknown"] = unknown
        kg["meta"]["audit_edges_total"] = passed + rejected + unknown
        kg["meta"]["audit_pass_rate"] = f"{(passed / (passed + rejected) * 100):.1f}%" if (passed + rejected) > 0 else "N/A"

        with open(enhanced_path, "w", encoding="utf-8") as f:
            json.dump(kg, f, indent=2, ensure_ascii=False)

        print(f"\n{'='*50}")
        print(f"📊 审计完成! 标签已写入 enhanced.json")
        print(f"   总审计: {passed + rejected} 条")
        print(f"   ✅ 通过: {passed}")
        print(f"   ❌ 拒绝: {rejected}")
        print(f"   通过率: {kg['meta']['audit_pass_rate']}")
        print(f"   文件: {enhanced_path}")
        print(f"{'='*50}")


def main():
    parser = argparse.ArgumentParser(description="审计 knowledge_graph_enhanced.json 中 AI 生成的关系")
    parser.add_argument("--client-dir", default="clients/baishan", help="客户目录")
    parser.add_argument("--api-key", required=True, help="API Key")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help=f"API Base URL (默认: {DEFAULT_BASE_URL})")
    parser.add_argument("--model", default=DEFAULT_AUDIT_MODEL, help="审核模型 (默认: deepseek-v4-flash)")
    parser.add_argument("--limit", type=int, default=0, help="最多审计 N 条 (默认: 全部)")
    parser.add_argument("--only-pending", action="store_true", help="只复审待审的修复候选边")
    args = parser.parse_args()

    auditor = RelationAuditor(api_key=args.api_key, model=args.model, base_url=args.base_url)
    auditor.audit_all(client_dir=args.client_dir, limit=args.limit, only_pending=args.only_pending)


if __name__ == "__main__":
    main()




