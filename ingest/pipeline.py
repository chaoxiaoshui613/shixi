"""End-to-end pipeline runner for client knowledge ingestion.

The runner intentionally calls the existing phase CLIs instead of duplicating
their logic. Each phase stays independently runnable, while this module adds
state tracking, logs, input syncing, and resume behavior across phases.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import traceback
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


SUPPORTED_DOCS = {".docx", ".pdf", ".pptx", ".xlsx", ".md", ".markdown", ".png", ".jpg", ".jpeg"}


def load_dotenv(path: Path) -> None:
    """Load simple KEY=VALUE pairs from an explicitly passed config file.

    The file is authoritative: existing environment values are overridden so a
    stale inherited value (e.g. from an earlier source of the same .env) cannot
    silently shadow a corrected configuration.
    """
    if not path.exists():
        return

    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            raise ValueError(f"invalid .env line {line_number}: {raw_line}")

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            raise ValueError(f"empty key in .env line {line_number}")
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        os.environ[key] = value


def env_value(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(name, "").strip()
    return value or default


def env_bool(name: str, default: bool = False) -> bool:
    value = env_value(name)
    if value is None:
        return default
    if value.lower() in {"1", "true", "yes", "on"}:
        return True
    if value.lower() in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{name} must be true/false, got: {value}")


@dataclass
class Step:
    name: str
    description: str
    command: list[str]
    outputs: list[Path] = field(default_factory=list)
    optional: bool = False


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def state_path(client_dir: Path) -> Path:
    return client_dir / "knowledge" / ".pipeline_state.json"


def logs_dir(client_dir: Path) -> Path:
    return client_dir / "knowledge" / ".pipeline_logs"


def load_state(client_dir: Path) -> dict:
    path = state_path(client_dir)
    if not path.exists():
        return {"version": 1, "client_dir": str(client_dir), "steps": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(client_dir: Path, state: dict) -> None:
    path = state_path(client_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def mark_step(client_dir: Path, state: dict, step: Step, status: str, **extra) -> None:
    entry = state.setdefault("steps", {}).setdefault(step.name, {})
    entry.update({
        "status": status,
        "description": step.description,
        "command": step.command,
        "updated_at": utc_now(),
        **extra,
    })
    save_state(client_dir, state)


def sync_input_docs(input_dir: Path, client_dir: Path) -> dict:
    """Copy supported source docs into client_dir/raw_docs without deleting files."""
    if not input_dir.exists():
        raise FileNotFoundError(f"input directory not found: {input_dir}")
    raw_dir = client_dir / "raw_docs"
    raw_dir.mkdir(parents=True, exist_ok=True)

    copied = []
    skipped = []
    for src in sorted(p for p in input_dir.iterdir() if p.is_file()):
        if src.suffix.lower() not in SUPPORTED_DOCS:
            skipped.append(src.name)
            continue
        dst = raw_dir / src.name
        if dst.exists() and dst.stat().st_size == src.stat().st_size and int(dst.stat().st_mtime) >= int(src.stat().st_mtime):
            skipped.append(src.name)
            continue
        shutil.copy2(src, dst)
        copied.append(src.name)

    return {"raw_dir": str(raw_dir), "copied": copied, "skipped": skipped}


def outputs_exist(outputs: Iterable[Path]) -> bool:
    return all(path.exists() for path in outputs)


def run_command(step: Step, client_dir: Path) -> int:
    log_dir = logs_dir(client_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / f"{step.name}.log"
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["PYTHONUNBUFFERED"] = "1"

    with log_path.open("w", encoding="utf-8", newline="") as log:
        log.write(f"$ {' '.join(step.command)}\n\n")
        log.flush()

        proc = subprocess.Popen(
            step.command,
            cwd=Path.cwd(),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )

        assert proc.stdout is not None
        for line in proc.stdout:
            print(line, end="")
            log.write(line)
        return proc.wait()


def build_steps(args: argparse.Namespace, client_dir: Path) -> list[Step]:
    py = sys.executable
    knowledge = client_dir / "knowledge"
    chunks = knowledge / "chunks"

    ai_execute = not args.no_execute_ai
    routing_cmd = [py, "-m", "ingest.document_routing.orchestrator", "--client-dir", str(client_dir), "--resume"]
    term_cmd = [py, "-m", "ingest.term_extraction.orchestrator", "--client-dir", str(client_dir), "--resume"]
    fact_cmd = [py, "-m", "ingest.fact_extraction.orchestrator", "--client-dir", str(client_dir), "--resume"]
    rel_cmd = [py, "-m", "ingest.relation_extraction.orchestrator", "--client-dir", str(client_dir), "--resume"]
    resolve_conflicts_cmd = [py, "-m", "ingest.conflict_resolution", "--client-dir", str(client_dir)]
    gap_cmd = [py, "-m", "ingest.gap_detection.orchestrator", "--client-dir", str(client_dir), "--resume"]

    if ai_execute:
        routing_cmd.append("--execute")
        term_cmd.append("--execute")
        fact_cmd.append("--execute")
        rel_cmd.append("--execute")
        if not args.structural_gaps_only:
            gap_cmd.append("--execute")

    term_model = args.llm_model or args.claude_model
    if term_model:
        term_cmd.extend(["--model", term_model])
    if args.force:
        routing_cmd.append("--force")
        term_cmd.append("--force")
        fact_cmd.append("--force")
        rel_cmd.append("--force")
    if args.llm_model:
        routing_cmd.extend(["--model", args.llm_model])
        fact_cmd.extend(["--model", args.llm_model])
        rel_cmd.extend(["--model", args.llm_model])
        resolve_conflicts_cmd.extend(["--model", args.llm_model])
        gap_cmd.extend(["--model", args.llm_model])

    merge_cmd = [py, "-m", "ingest.kg_construction.merge_and_export", "--client-dir", str(client_dir)]

    fill_gaps_cmd = [
        py, "-m", "ingest.kg_construction.fill_gaps",
        "--client-dir", str(client_dir),
        "--api-key", args.gap_fill_api_key,
        "--base-url", args.gap_fill_api_url,
        "--model", args.gap_fill_model,
    ]
    if args.gap_fill_limit:
        fill_gaps_cmd.extend(["--limit", str(args.gap_fill_limit)])
    if args.gap_fill_scope:
        fill_gaps_cmd.extend(["--gap-scope", args.gap_fill_scope])
    if args.force:
        fill_gaps_cmd.append("--force")

    audit_cmd = [
        py, "-m", "ingest.kg_construction.audit_relations",
        "--client-dir", str(client_dir),
        "--api-key", args.audit_api_key,
        "--base-url", args.audit_base_url,
        "--model", args.audit_model,
    ]
    if args.audit_limit:
        audit_cmd.extend(["--limit", str(args.audit_limit)])

    repair_cmd = [
        py, "-m", "ingest.kg_construction.repair_relations",
        "--client-dir", str(client_dir),
        "--api-key", args.audit_api_key,
        "--base-url", args.audit_base_url,
    ]
    # Cross-model loop: A fills gaps, B audits and repairs rejections,
    # then A performs the final approval of B's repair candidates.
    repair_model = args.audit_model
    if repair_model:
        repair_cmd.extend(["--model", repair_model])

    audit_repairs_cmd = [
        py, "-m", "ingest.kg_construction.audit_relations",
        "--client-dir", str(client_dir),
        "--api-key", args.gap_fill_api_key,
        "--base-url", args.gap_fill_api_url,
        "--model", args.gap_fill_model,
        "--only-pending",
    ]
    if args.audit_limit:
        audit_repairs_cmd.extend(["--limit", str(args.audit_limit)])

    neo4j_cmd = [
        py, "-m", "ingest.kg_construction.import_to_neo4j",
        "--uri", args.neo4j_uri,
        "--user", args.neo4j_user,
        "--password", args.neo4j_password,
        "--client-dir", str(client_dir),
    ]

    rag_cmd = [
        py, "-m", "ingest.rag_build.build_rag",
        "--client-dir", str(client_dir),
        "--milvus-host", args.milvus_host,
        "--milvus-port", args.milvus_port,
        "--skip-test",
    ]
    if args.collection:
        rag_cmd.extend(["--collection", args.collection])
    if args.embedding_model:
        rag_cmd.extend(["--embedding-model", args.embedding_model])
    if args.rag_rebuild:
        rag_cmd.append("--rebuild")

    ingest_cmd = [py, "-m", "ingest.cli", "--client-dir", str(client_dir)]
    if args.force:
        ingest_cmd.append("--force")

    steps = [
        Step(
            "ingest",
            "解析 raw_docs 中的 PDF/DOCX/PPTX/XLSX，生成结构化 JSON",
            ingest_cmd,
            [
                knowledge / "document_outline.json",
                knowledge / "ingest_summary.json",
                chunks / "text_sections.json",
                chunks / "parameters.json",
            ],
        ),
        Step(
            "validate",
            "校验解析结果质量",
            [py, "-m", "ingest.cli", "--client-dir", str(client_dir), "--validate"],
            [],
            optional=True,
        ),
        Step(
            "document_routing",
            "将低叙述材料压缩为可追溯摘要，其余材料保留全文",
            routing_cmd,
            [knowledge / "document_routing.json", chunks / "routed_text_sections.json"],
        ),
        Step("terms", "抽取术语表 term_glossary.json", term_cmd, [knowledge / "term_glossary.json"]),
        Step("facts", "抽取事实三元组并生成 knowledge_graph.json", fact_cmd, [knowledge / "knowledge_graph.json"]),
        Step("relations", "抽取概念关系并合并进 knowledge_graph.json", rel_cmd, [knowledge / "knowledge_graph.json"]),
        Step("resolve_conflicts", "解决新旧材料之间的实体和属性冲突", resolve_conflicts_cmd, [knowledge / "knowledge_graph.json"]),
        Step("gaps", "检测知识缺口并生成 knowledge_gaps.json", gap_cmd, [knowledge / "knowledge_gaps.json"]),
        Step(
            "fill_gaps",
            "使用补齐模型填补缺口，生成 knowledge_graph_enhanced.json",
            fill_gaps_cmd,
            [knowledge / "knowledge_graph_enhanced.json"],
            optional=True,
        ),
        Step(
            "audit_relations",
            "审核 AI 补齐的关系边，并写回 knowledge_graph_enhanced.json",
            audit_cmd,
            [knowledge / "knowledge_graph_enhanced.json"],
            optional=True,
        ),
        Step(
            "repair_relations",
            "为审核拒绝的补齐关系生成受约束的修复候选",
            repair_cmd,
            [knowledge / "knowledge_graph_repair_report.json"],
            optional=True,
        ),
        Step(
            "audit_repairs",
            "二次审核修复候选边，只保留通过的关系",
            audit_repairs_cmd,
            [knowledge / "knowledge_graph_enhanced.json"],
            optional=True,
        ),
        Step(
            "merge_export",
            "导出 Neo4j/Milvus 外部使用的实体和关系 CSV",
            merge_cmd,
            [knowledge / "import" / "entities.csv", knowledge / "import" / "edges.csv"],
        ),
        Step("neo4j_import", "将知识图谱 CSV 全量导入 Neo4j", neo4j_cmd, [], optional=True),
        Step("rag", "基于 text_sections.json 构建 Milvus RAG collection", rag_cmd, [], optional=True),
    ]

    if not args.import_neo4j:
        steps = [s for s in steps if s.name != "neo4j_import"]
    if not args.fill_gaps:
        steps = [s for s in steps if s.name != "fill_gaps"]
    if not args.audit_relations:
        steps = [s for s in steps if s.name not in {"audit_relations", "repair_relations", "audit_repairs"}]
    if args.no_execute_ai:
        steps = [s for s in steps if s.name in {"ingest", "validate"}]
    if args.skip_rag:
        steps = [s for s in steps if s.name != "rag"]
    if args.skip_gaps:
        steps = [s for s in steps if s.name != "gaps"]
    if args.skip_validate:
        steps = [s for s in steps if s.name != "validate"]
    if args.only:
        wanted = set(args.only)
        steps = [s for s in steps if s.name in wanted]

    return steps


def select_steps(steps: list[Step], from_step: str | None) -> list[Step]:
    if not from_step:
        return steps
    names = [s.name for s in steps]
    if from_step not in names:
        raise ValueError(f"unknown step '{from_step}'. Available: {', '.join(names)}")
    return steps[names.index(from_step):]


_ROUTING_DOWNSTREAM_STEPS = {
    "terms",
    "facts",
    "relations",
    "resolve_conflicts",
    "gaps",
    "fill_gaps",
    "audit_relations",
    "repair_relations",
    "audit_repairs",
    "merge_export",
    "neo4j_import",
}


def invalidate_downstream_after_routing(
    state: dict,
    steps: list[Step],
    routing_index: int,
) -> list[str]:
    """Ensure a newly routed input cannot reuse graph artifacts from raw text."""
    invalidated: list[str] = []
    for step in steps[routing_index + 1:]:
        if step.name not in _ROUTING_DOWNSTREAM_STEPS:
            continue
        state.setdefault("steps", {}).pop(step.name, None)
        invalidated.append(step.name)

        if step.name in {"ingest", "terms", "facts", "relations", "fill_gaps"} and "--force" not in step.command:
            step.command.append("--force")
        if step.name == "gaps":
            # Semantic gap cache keys depend on entity clusters, which may have
            # changed after terms/facts were rebuilt from routed sections.
            step.command = [part for part in step.command if part != "--resume"]
    return invalidated


def run_pipeline(args: argparse.Namespace) -> int:
    client_dir = Path(args.client_dir).resolve()
    client_dir.mkdir(parents=True, exist_ok=True)

    state = load_state(client_dir)
    state["client_dir"] = str(client_dir)
    state["last_started_at"] = utc_now()
    save_state(client_dir, state)

    if args.input_dir:
        result = sync_input_docs(Path(args.input_dir).resolve(), client_dir)
        state["input_sync"] = {"at": utc_now(), **result}
        if result["copied"]:
            # New or updated source files invalidate every downstream artifact.
            # Existing phase-level response caches remain in place and are reused
            # by their own --resume behavior.
            state["steps"] = {}
            args.force = True
        save_state(client_dir, state)
        print(f"输入同步完成: copied={len(result['copied'])}, skipped={len(result['skipped'])}")

    steps = select_steps(build_steps(args, client_dir), args.from_step)

    print("=" * 72)
    print(f"doc2geo pipeline: {client_dir.name}")
    print(f"状态文件: {state_path(client_dir)}")
    print(f"日志目录: {logs_dir(client_dir)}")
    print("=" * 72)

    for step_index, step in enumerate(steps):
        entry = state.get("steps", {}).get(step.name, {})
        already_done = entry.get("status") == "succeeded" and outputs_exist(step.outputs)
        if already_done and args.resume and not args.force:
            print(f"\n[{step.name}] 已完成，跳过。")
            continue

        print(f"\n[{step.name}] {step.description}")
        mark_step(client_dir, state, step, "running", started_at=utc_now(), error="")
        start = time.time()

        code = run_command(step, client_dir)
        elapsed = round(time.time() - start, 2)
        state = load_state(client_dir)

        missing = [str(p) for p in step.outputs if not p.exists()]
        if code != 0 or missing:
            error = f"exit_code={code}"
            if missing:
                error += f"; missing_outputs={missing}"
            mark_step(
                client_dir,
                state,
                step,
                "failed",
                ended_at=utc_now(),
                elapsed_s=elapsed,
                exit_code=code,
                error=error,
                log=str(logs_dir(client_dir) / f"{step.name}.log"),
            )
            print(f"\n步骤失败: {step.name}")
            print(f"修复问题后重新运行同一命令，默认会从失败步骤继续。")
            return code or 1

        mark_step(
            client_dir,
            state,
            step,
            "succeeded",
            ended_at=utc_now(),
            elapsed_s=elapsed,
            exit_code=code,
            outputs=[str(p) for p in step.outputs],
            log=str(logs_dir(client_dir) / f"{step.name}.log"),
        )
        if step.name == "document_routing":
            invalidated = invalidate_downstream_after_routing(state, steps, step_index)
            if invalidated:
                save_state(client_dir, state)
                print(f"[document_routing] downstream artifacts invalidated: {', '.join(invalidated)}")
        print(f"[{step.name}] 完成，用时 {elapsed}s")

    state = load_state(client_dir)
    state["last_finished_at"] = utc_now()
    save_state(client_dir, state)
    print("\n全部步骤完成。")
    return 0


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="doc2geo 端到端流水线")
    parser.add_argument("--env-file", default=".env", help="配置文件路径，默认项目根目录 .env")
    parser.add_argument("--client-dir", default=None, help="客户端目录，例如 clients/baishan")
    parser.add_argument("--input-dir", default=None, help="原始材料目录；会复制支持的文档到 client-dir/raw_docs")
    parser.add_argument("--resume", action="store_true", default=True, help="跳过已成功且输出存在的步骤")
    parser.add_argument("--force", action="store_true", help="不跳过已成功步骤，强制重跑所选范围")
    pipeline_steps = ["ingest", "validate", "document_routing", "terms", "facts", "relations", "resolve_conflicts", "gaps", "fill_gaps", "audit_relations", "repair_relations", "audit_repairs", "merge_export", "neo4j_import", "rag"]
    parser.add_argument("--from-step", choices=pipeline_steps, help="从指定步骤开始执行")
    parser.add_argument("--only", nargs="+", choices=pipeline_steps, help="只执行指定步骤")
    parser.add_argument("--no-execute-ai", action="store_true", help="只执行确定性解析和校验，不调用 LLM")
    parser.add_argument("--structural-gaps-only", action="store_true", help="缺口阶段只做结构性分析，不做 LLM 语义分析")
    parser.add_argument("--skip-validate", action="store_true", help="跳过解析结果校验")
    parser.add_argument("--skip-gaps", action="store_true", help="跳过知识缺口检测")
    parser.add_argument("--skip-rag", action="store_true", help="跳过 Milvus RAG 构建")
    parser.add_argument("--filter-reject", action="store_true", help="兼容旧命令；审计拒绝边现在默认不会导出")
    parser.add_argument("--claude-model", default=None, help="兼容旧配置；术语抽取默认使用 OpenAI 兼容 API")
    parser.add_argument("--api-url", default=None, help="通用 OpenAI 兼容 API URL")
    parser.add_argument("--api-key", default=None, help="通用 OpenAI 兼容 API Key")
    parser.add_argument("--model", default=None, help="通用 OpenAI 兼容模型名称")
    parser.add_argument("--llm-model", default=None, help="事实/关系/缺口阶段传给 OpenAI 兼容 API 的模型")
    parser.add_argument("--milvus-host", default=None, help="Milvus 主机")
    parser.add_argument("--milvus-port", default=None, help="Milvus 端口")
    parser.add_argument("--collection", default=None, help="Milvus collection 名称，默认 {client}_rag")
    parser.add_argument("--embedding-model", default=None, help="本地 Embedding 模型路径或 Hugging Face 模型名")
    parser.add_argument("--rag-rebuild", action="store_true", help="删除已有 Milvus Collection 后从零构建")
    parser.add_argument("--import-neo4j", action="store_true", help="全量导入 Neo4j（会清空目标数据库）")
    parser.add_argument("--neo4j-uri", default=None, help="Neo4j Bolt URI")
    parser.add_argument("--neo4j-user", default=None, help="Neo4j 用户名")
    parser.add_argument("--neo4j-password", default=None, help="Neo4j 密码")
    parser.add_argument("--fill-gaps", action="store_true", help="使用外部模型自动补齐知识图谱缺口")
    parser.add_argument("--gap-fill-api-key", default=None, help="知识缺口补齐 API Key")
    parser.add_argument("--gap-fill-api-url", default=None, help="知识缺口补齐 API URL")
    parser.add_argument("--gap-fill-model", default=None, help="知识缺口补齐模型，可用逗号分隔回退模型")
    parser.add_argument("--gap-fill-limit", type=int, default=None, help="本次最多补齐多少个缺口，默认全部")
    parser.add_argument("--audit-relations", action="store_true", help="审核 AI 补齐的关系边")
    parser.add_argument("--audit-api-key", default=None, help="关系审计 API Key")
    parser.add_argument("--audit-base-url", default=None, help="关系审计 OpenAI 兼容 API 地址")
    parser.add_argument("--audit-model", default=None, help="关系审计模型")
    parser.add_argument("--audit-limit", type=int, default=None, help="本次最多审核多少条关系，默认全部")
    parser.add_argument(
        "--gap-fill-scope",
        choices=["core", "all"],
        default=None,
        help="core = only priorities 0-2; all = priorities 0-4",
    )
    args = parser.parse_args()

    try:
        load_dotenv(Path(args.env_file).resolve())
        args.client_dir = args.client_dir or env_value("DOC2GEO_CLIENT_DIR")
        args.input_dir = args.input_dir or env_value("DOC2GEO_INPUT_DIR")
        args.claude_model = args.claude_model or env_value("DOC2GEO_CLAUDE_MODEL")
        args.api_url = args.api_url or env_value("DOC2GEO_API_URL", env_value("LLM_BASE_URL"))
        args.api_key = args.api_key or env_value("DOC2GEO_API_KEY", env_value("LLM_API_KEY"))
        args.model = args.model or env_value("DOC2GEO_MODEL", env_value("LLM_MODEL"))
        if args.api_url:
            os.environ["LLM_BASE_URL"] = args.api_url
        if args.api_key:
            os.environ["LLM_API_KEY"] = args.api_key
        if args.model:
            os.environ["LLM_MODEL"] = args.model

        args.llm_model = args.llm_model or env_value("DOC2GEO_LLM_MODEL", args.model)
        args.milvus_host = args.milvus_host or env_value("DOC2GEO_MILVUS_HOST", "192.168.77.187")
        args.milvus_port = args.milvus_port or env_value("DOC2GEO_MILVUS_PORT", "19530")
        args.collection = args.collection or env_value("DOC2GEO_MILVUS_COLLECTION")
        args.embedding_model = args.embedding_model or env_value(
            "DOC2GEO_EMBEDDING_MODEL", "BAAI/bge-base-zh"
        )
        args.rag_rebuild = args.rag_rebuild or env_bool("DOC2GEO_RAG_REBUILD")
        args.import_neo4j = args.import_neo4j or env_bool("DOC2GEO_IMPORT_NEO4J")
        args.neo4j_uri = args.neo4j_uri or env_value("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
        args.neo4j_user = args.neo4j_user or env_value("DOC2GEO_NEO4J_USER", "neo4j")
        args.neo4j_password = args.neo4j_password or env_value("DOC2GEO_NEO4J_PASSWORD")
        args.fill_gaps = args.fill_gaps or env_bool("DOC2GEO_FILL_GAPS")
        args.gap_fill_api_key = args.gap_fill_api_key or env_value("DOC2GEO_GAP_FILL_API_KEY", args.api_key)
        args.gap_fill_api_url = args.gap_fill_api_url or env_value("DOC2GEO_GAP_FILL_API_URL", args.api_url)
        args.gap_fill_model = args.gap_fill_model or env_value("DOC2GEO_GAP_FILL_MODEL", args.model)
        args.gap_fill_limit = args.gap_fill_limit if args.gap_fill_limit is not None else int(
            env_value("DOC2GEO_GAP_FILL_LIMIT", "0")
        )
        args.gap_fill_scope = args.gap_fill_scope or env_value("DOC2GEO_GAP_FILL_SCOPE", "core")
        args.audit_relations = args.audit_relations or env_bool("DOC2GEO_AUDIT_RELATIONS")
        args.audit_api_key = args.audit_api_key or env_value("DOC2GEO_AUDIT_API_KEY", args.api_key)
        args.audit_base_url = args.audit_base_url or env_value(
            "DOC2GEO_AUDIT_BASE_URL",
            args.api_url,
        )
        args.audit_model = args.audit_model or env_value("DOC2GEO_AUDIT_MODEL", args.model)
        args.audit_limit = args.audit_limit if args.audit_limit is not None else int(
            env_value("DOC2GEO_AUDIT_LIMIT", "0")
        )

        if not args.client_dir:
            raise ValueError("missing client directory: set DOC2GEO_CLIENT_DIR in .env or pass --client-dir")
        if args.import_neo4j and not args.neo4j_password:
            raise ValueError("Neo4j import is enabled but DOC2GEO_NEO4J_PASSWORD is missing")
        if args.fill_gaps and not args.gap_fill_api_key:
            raise ValueError("gap filling is enabled but DOC2GEO_GAP_FILL_API_KEY is missing")
        if args.fill_gaps and not args.gap_fill_api_url:
            raise ValueError("gap filling is enabled but DOC2GEO_GAP_FILL_API_URL is missing")
        if args.fill_gaps and not args.gap_fill_model:
            raise ValueError("gap filling is enabled but DOC2GEO_GAP_FILL_MODEL or DOC2GEO_MODEL is missing")
        if args.audit_relations and not args.audit_api_key:
            raise ValueError("relation audit is enabled but DOC2GEO_AUDIT_API_KEY or LLM_API_KEY is missing")
        if args.audit_relations and not args.audit_base_url:
            raise ValueError("relation audit is enabled but DOC2GEO_AUDIT_BASE_URL is missing")
        if args.audit_relations and not args.audit_model:
            raise ValueError("relation audit is enabled but DOC2GEO_AUDIT_MODEL or DOC2GEO_MODEL is missing")
        raise SystemExit(run_pipeline(args))
    except Exception as exc:
        print(f"Pipeline error: {exc}", file=sys.stderr)
        traceback.print_exc()
        raise SystemExit(1)


if __name__ == "__main__":
    main()
