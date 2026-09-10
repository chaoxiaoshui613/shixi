#!/usr/bin/env python
"""增量更新知识图谱和 RAG。

将 clients/{client}/manual_updates/ 下的新文件复制到 raw_docs/，
然后从 ingest 步骤跑流水线（不加 --force）。
- ingest 步骤：自动跳过已解析的旧文件，只解析新文件，追加到 text_sections.json
- terms/facts/relations 步骤：--resume 模式自动跳过已有缓存的旧文件，只提取新文件
- resolve_conflicts 步骤：检测新旧材料的实体/属性冲突，新值优先
- gaps/audit/export/neo4j/rag 步骤：基于完整数据重新分析

用法（自动读取项目 .env 配置）:
  python -m ingest.incremental_update
  python -m ingest.incremental_update --client-dir clients/xinkongan
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path


# --------------------------------------------------------------------------- #
# .env loader
# --------------------------------------------------------------------------- #

def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        os.environ[key] = value


_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_load_dotenv(_PROJECT_ROOT / ".env")

DEFAULT_CLIENT_DIR = os.environ.get("DOC2GEO_CLIENT_DIR", "clients/xinkongan")

SKIP_PREFIXES = {"~$"}


def is_temp_file(filepath: Path) -> bool:
    name = filepath.name
    if name.startswith("~$"):
        return True
    return False


def main():
    parser = argparse.ArgumentParser(description="增量更新知识图谱和 RAG")
    parser.add_argument("--client-dir", default=DEFAULT_CLIENT_DIR,
                        help="Client 目录路径")
    parser.add_argument("--force", action="store_true",
                        help="强制重跑所有 LLM 步骤，忽略 .response.json 缓存")
    args = parser.parse_args()

    client_dir = Path(args.client_dir)
    client_id = client_dir.name
    updates_dir = client_dir / "manual_updates"
    raw_docs_dir = client_dir / "raw_docs"
    processed_dir = updates_dir / "processed"
    knowledge_dir = client_dir / "knowledge"
    pipeline_state = knowledge_dir / ".pipeline_state.json"

    if not updates_dir.exists():
        print(f"目录不存在: {updates_dir}")
        print(f"请创建该目录并放入新文件:")
        print(f"  mkdir -p {updates_dir}")
        return

    files = [f for f in updates_dir.iterdir()
             if f.is_file() and not is_temp_file(f)]
    if not files:
        print(f"没有待处理的文件 ({updates_dir})")
        return

    processed_dir.mkdir(exist_ok=True)
    raw_docs_dir.mkdir(exist_ok=True)

    print(f"=== 增量更新: {client_id} ===")
    print(f"待处理文件: {len(files)} 个")

    # 1. 复制新文件到 raw_docs/
    copied = []
    for f in files:
        dest = raw_docs_dir / f.name
        if dest.exists():
            print(f"  ⚠️ {f.name} 在 raw_docs/ 已存在，跳过复制")
        else:
            shutil.copy2(str(f), str(dest))
            copied.append(f.name)
            print(f"  📄 复制: {f.name} → raw_docs/")

    # 2. 移动原文件到 processed/
    for f in files:
        shutil.move(str(f), str(processed_dir / f.name))
        print(f"  ✅ 已归档: {f.name} → processed/")

    if not copied:
        print("\n没有新文件需要处理（文件已存在于 raw_docs/）")
        print("可直接运行: python -m ingest.pipeline --from-step ingest")
        return

    # 3. 清除流水线状态（让所有步骤重新执行，但各步骤用 --resume 跳过旧文件）
    if pipeline_state.exists():
        print(f"\n  🧹 清除流水线状态: {pipeline_state.name}")
        pipeline_state.unlink()

    # 3.5 写入增量清单（供 resolve_conflicts 步骤检测新旧冲突）
    manifest_path = knowledge_dir / ".incremental_manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps({
        "new_files": copied,
        "client_id": client_id,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  📋 增量清单: {manifest_path.name} ({len(copied)} 新文件)")

    # 4. 从 ingest 步骤跑流水线
    force_flag = args.force
    mode_desc = "force 模式, 忽略所有缓存" if force_flag else "resume 模式, 跳过旧文件缓存"
    print(f"\n{'='*50}")
    print(f"🚀 启动流水线 (从 ingest 步骤, {mode_desc})")
    if force_flag:
        print(f"   ingest:           重新解析所有文件")
        print(f"   terms/facts/rels: 忽略缓存, 重新调用 LLM")
    else:
        print(f"   ingest:           只解析新文件，追加到 text_sections.json")
        print(f"   terms/facts:      --resume 跳过已缓存文件，只提取新文件")
    print(f"   resolve_conflicts: 检测新旧材料冲突，新值优先")
    print(f"   gaps/audit:      基于完整数据重新分析")
    print(f"   neo4j/rag:       全量重建")
    print(f"{'='*50}\n")

    os.chdir(_PROJECT_ROOT)
    cmd = [sys.executable, "-m", "ingest.pipeline",
           "--client-dir", str(client_dir),
           "--from-step", "ingest"]
    if force_flag:
        cmd.append("--force")
    os.execvp(sys.executable, cmd)


if __name__ == "__main__":
    main()
