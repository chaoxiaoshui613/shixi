"""
doc-ingest 主服务
用法：

  # CLI模式：直接处理一个客户目录，跑完退出
  python doc_ingest_service.py --mode cli --client-dir /data/clients/acme

  # Worker模式：监听Redis队列，持续处理任务（接入Orchestrator架构用）
  python doc_ingest_service.py --mode worker

产出（写入 {client_dir}/knowledge/ 下）：
  document_outline.json   -- 汇总大纲索引
  chunks/parameters.json  -- 所有表格，代码解析，未经LLM改写
  chunks/text_sections.json -- 所有文本段落，按标题分好，供下一步(LLM语义抽取)使用
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

from parsers import parse_docx, parse_pdf, parse_xlsx, parse_pptx
from outline import build_outline

SUPPORTED_EXTENSIONS = {".docx", ".pdf", ".xlsx", ".pptx"}


def _parse_one_file(filepath: str) -> dict:
    ext = Path(filepath).suffix.lower()
    if ext == ".docx":
        return parse_docx(filepath)
    elif ext == ".pdf":
        return parse_pdf(filepath)
    elif ext == ".xlsx":
        return parse_xlsx(filepath)
    elif ext == ".pptx":
        return parse_pptx(filepath)
    else:
        raise ValueError(f"不支持的文件类型: {ext}（当前支持 {SUPPORTED_EXTENSIONS}）")


def process_client(client_dir: str) -> dict:
    """
    处理单个客户目录：
      {client_dir}/raw_docs/*.docx|*.pdf  -> 输入
      {client_dir}/knowledge/             -> 输出
    返回处理摘要，便于worker模式回报结果。
    """
    client_dir = Path(client_dir)
    raw_docs_dir = client_dir / "raw_docs"
    knowledge_dir = client_dir / "knowledge"
    chunks_dir = knowledge_dir / "chunks"

    if not raw_docs_dir.exists():
        raise FileNotFoundError(f"找不到 raw_docs 目录: {raw_docs_dir}")

    knowledge_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)

    input_files = [
        str(p) for p in raw_docs_dir.iterdir()
        if p.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not input_files:
        raise FileNotFoundError(
            f"{raw_docs_dir} 下没有找到支持的文件（{SUPPORTED_EXTENSIONS}）"
        )

    parsed_docs = []
    errors = []
    for f in input_files:
        try:
            parsed_docs.append(_parse_one_file(f))
        except Exception as e:
            errors.append({"file": f, "error": str(e)})

    # 大纲索引
    outline = build_outline(parsed_docs)
    with open(knowledge_dir / "document_outline.json", "w", encoding="utf-8") as fp:
        json.dump(outline, fp, ensure_ascii=False, indent=2)

    # 表格（参数表）—— 代码解析结果，不过LLM，直接可用
    all_tables = []
    for doc in parsed_docs:
        all_tables.extend(doc.get("tables", []))
    with open(chunks_dir / "parameters.json", "w", encoding="utf-8") as fp:
        json.dump(all_tables, fp, ensure_ascii=False, indent=2)

    # 文本段落 —— 交给下一步LLM语义抽取（术语表/FAQ/场景/竞品）
    all_sections = []
    for doc in parsed_docs:
        for sec in doc.get("sections", []):
            all_sections.append({
                "source_file": doc["source_file"],
                **sec,
            })
    with open(chunks_dir / "text_sections.json", "w", encoding="utf-8") as fp:
        json.dump(all_sections, fp, ensure_ascii=False, indent=2)

    summary = {
        "client_dir": str(client_dir),
        "files_processed": len(parsed_docs),
        "files_failed": len(errors),
        "errors": errors,
        "total_sections": len(all_sections),
        "total_tables": len(all_tables),
        "sections_needing_llm_segmentation": outline["stats"]["sections_needing_llm_segmentation"],
        "output_files": [
            str(knowledge_dir / "document_outline.json"),
            str(chunks_dir / "parameters.json"),
            str(chunks_dir / "text_sections.json"),
        ],
    }

    with open(knowledge_dir / "ingest_summary.json", "w", encoding="utf-8") as fp:
        json.dump(summary, fp, ensure_ascii=False, indent=2)

    return summary


def run_cli(args):
    print(f"[doc-ingest] 开始处理客户目录: {args.client_dir}")
    try:
        summary = process_client(args.client_dir)
    except Exception as e:
        print(f"[doc-ingest] 处理失败: {e}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary["files_failed"] > 0:
        print(f"[doc-ingest] 警告：{summary['files_failed']} 个文件解析失败，详情见 errors 字段", file=sys.stderr)
    print("[doc-ingest] 完成。")


def run_worker(args):
    """
    Redis worker模式：监听队列 'doc_ingest:tasks'，任务格式:
      {"client_dir": "/data/clients/acme"}
    处理完成后把结果推到 'doc_ingest:results'，供Orchestrator消费。
    """
    import redis

    redis_url = os.environ.get("REDIS_URL", "redis://redis:6379")
    r = redis.from_url(redis_url)
    task_queue = "doc_ingest:tasks"
    result_queue = "doc_ingest:results"

    print(f"[doc-ingest-worker] 已连接 {redis_url}，监听队列 {task_queue} ...")

    while True:
        item = r.blpop(task_queue, timeout=5)
        if item is None:
            continue
        _, raw_task = item
        try:
            task = json.loads(raw_task)
            client_dir = task["client_dir"]
            print(f"[doc-ingest-worker] 收到任务: {client_dir}")
            summary = process_client(client_dir)
            result = {"status": "success", "task": task, "summary": summary}
        except Exception as e:
            result = {"status": "error", "task": raw_task.decode() if isinstance(raw_task, bytes) else raw_task, "error": str(e)}
            print(f"[doc-ingest-worker] 任务失败: {e}", file=sys.stderr)

        r.rpush(result_queue, json.dumps(result, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="GEO引擎 - 文档摄取服务")
    parser.add_argument("--mode", choices=["cli", "worker"], default="cli")
    parser.add_argument("--client-dir", help="客户目录路径（cli模式必填），如 /data/clients/acme")
    args = parser.parse_args()

    if args.mode == "cli":
        if not args.client_dir:
            parser.error("--mode cli 时必须提供 --client-dir")
        run_cli(args)
    else:
        run_worker(args)


if __name__ == "__main__":
    main()
