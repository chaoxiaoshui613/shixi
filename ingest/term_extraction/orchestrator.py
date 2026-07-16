"""Orchestrator: coordinates term extraction across all parsed documents.

Architecture:
  Python orchestrator handles data I/O and workflow.
  Claude Code CLI (subprocess) is the LLM engine — text in, JSON out.
  No tool approval needed: prompts are self-contained with document text inline.

Usage:
    # Build prompts only (review before executing)
    python -m ingest.term_extraction.orchestrator --client-dir clients/baishan

    # Build + execute via claude CLI subprocess + auto dedup
    python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path
from dataclasses import dataclass, field

from ingest.term_extraction.service import build_and_save_glossary, parse_llm_terms, dedup_and_merge

SYSTEM_PROMPT = """You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}"""


def section_to_text(sec: dict) -> str:
    """Render a section as compact text."""
    heading = sec.get("heading", "")
    level = sec.get("level", 1)
    paras = sec.get("paragraphs", [])
    text_parts = []
    for p in paras:
        t = p.get("text", "") if isinstance(p, dict) else str(p)
        if t.strip():
            text_parts.append(t.strip())
    body = " ".join(text_parts)
    if not body:
        return ""
    prefix = "#" * min(level, 6)
    return f"{prefix} {heading}\n{body}\n"


@dataclass
class PromptJob:
    source_file: str
    prompt_text: str
    char_count: int = 0


def build_prompts(
    text_sections_path: str,
    max_chars: int = 10000,
    exclude: set[str] | None = None,
) -> list[PromptJob]:
    """Group sections by source_file, build one self-contained prompt per doc.
    
    Large docs are split into sequential chunks. Each prompt is a standalone
    extraction request with full document text inline.
    """
    with open(text_sections_path, encoding="utf-8") as f:
        sections = json.load(f)

    # Group by source_file preserving order
    seen = {}
    for sec in sections:
        sf = sec.get("source_file", "unknown")
        if sf not in seen:
            seen[sf] = []
        seen[sf].append(sec)

    if exclude:
        seen = {k: v for k, v in seen.items() if k not in exclude}

    jobs: list[PromptJob] = []
    for source_file, secs in seen.items():
        # Render all sections text
        all_text = []
        for sec in secs:
            rendered = section_to_text(sec)
            if rendered:
                all_text.append(rendered)

        full_text = "\n".join(all_text)

        # Split into chunks if too large
        if len(full_text) <= max_chars:
            prompt = (
                f"Document: {source_file}\n\n"
                f"---BEGIN DOCUMENT---\n{full_text}\n---END DOCUMENT---\n\n"
                f"Extract industry terms. Return ONLY valid JSON per the schema."
            )
            jobs.append(PromptJob(
                source_file=source_file,
                prompt_text=prompt,
                char_count=len(full_text),
            ))
        else:
            # Split into chunks by section boundary
            chunks = []
            current = []
            current_len = 0
            for line in full_text.split("\n"):
                line_len = len(line) + 1
                if current_len + line_len > max_chars and current:
                    chunks.append("\n".join(current))
                    current = []
                    current_len = 0
                current.append(line)
                current_len += line_len
            if current:
                chunks.append("\n".join(current))

            for i, chunk in enumerate(chunks):
                prompt = (
                    f"Document: {source_file} (part {i + 1}/{len(chunks)})\n\n"
                    f"---BEGIN DOCUMENT CHUNK---\n{chunk}\n---END DOCUMENT CHUNK---\n\n"
                    f"Extract industry terms. Return ONLY valid JSON per the schema."
                )
                jobs.append(PromptJob(
                    source_file=f"{source_file} [part {i + 1}]",
                    prompt_text=prompt,
                    char_count=len(chunk),
                ))

    # Filter out empty chunks
    jobs = [j for j in jobs if j.char_count > 0]
    return jobs


def save_prompts(jobs: list[PromptJob], output_dir: str) -> list[str]:
    """Save each prompt as a standalone file. Returns list of file paths."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for job in jobs:
        safe_name = _safe_name(job.source_file)
        path = out / f"{safe_name}.prompt.md"
        content = f"{SYSTEM_PROMPT}\n\n---\n\n{job.prompt_text}"
        path.write_text(content, encoding="utf-8")
        paths.append(str(path))
    return paths


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_")
            .replace("/", "_")
            .replace(".", "_")
            .replace("[", "")
            .replace("]", ""))


def execute_prompt(prompt: str, claude_cmd: str = "claude", model: str | None = None) -> str:
    """Execute a self-contained prompt via claude CLI subprocess.

    The prompt must be fully self-contained (no file reads needed).
    Returns stdout text on success, raises on failure.
    """
    cmd = [claude_cmd, "-p", prompt]
    if model:
        cmd += ["--model", model]
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=300,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"claude CLI failed (exit {result.returncode}):\n"
            f"stderr: {result.stderr[:500]}"
        )
    return result.stdout.strip()


def extract_json_from_response(response: str) -> str:
    """Extract JSON (object or array) from claude response.
    Handles markdown fences, leading/trailing text,
    and both {...} and [...] top-level constructs.
    """
    stripped = response.strip()

    if stripped.startswith("{") or stripped.startswith("["):
        return stripped

    if "```" in stripped:
        parts = stripped.split("```")
        for part in parts:
            part = part.strip()
            if part.startswith("json"):
                part = part[4:].strip()
            if part.startswith("{") or part.startswith("["):
                return part

    for delim, rdelim in [("{", "}"), ("[", "]")]:
        start = stripped.find(delim)
        end = stripped.rfind(rdelim)
        if start >= 0 and end > start:
            return stripped[start : end + 1]

    return stripped


def process_all(
    client_dir: str,
    execute: bool = False,
    max_chars: int = 10000,
    skip_docs: list[str] | None = None,
    claude_cmd: str = "claude",
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
) -> dict:
    """Full orchestrator pipeline.

    1. Build prompts from text_sections.json
    2. Optionally execute via claude CLI
    3. Always dedup and save via Python module

    Returns summary dict.
    """
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "prompts"
    text_sections_path = chunks_dir / "text_sections.json"

    if not text_sections_path.exists():
        raise FileNotFoundError(f"text_sections.json not found: {text_sections_path}")

    print("=" * 60)
    print(f"Orchestrator: {client_path.name}")
    print("=" * 60)

    # Completion guard: skip if term_glossary.json already has terms
    glossary_path = client_path / "knowledge" / "term_glossary.json"
    if glossary_path.exists() and not force:
        try:
            existing = json.loads(glossary_path.read_text(encoding="utf-8"))
            existing_terms = existing.get("terms", []) if isinstance(existing, dict) else []
            if len(existing_terms) > 0:
                print(f"  term_glossary.json 已存在（{len(existing_terms)} 条术语），跳过。")
                print(f"  加 --force 重新执行。")
                return {"skipped": True, "reason": "already_exists", "term_count": len(existing_terms)}
        except Exception:
            pass  # Corrupted or empty, re-run

    # Step 1: Build prompts
    print("\n[1/3] Building extraction prompts...")
    jobs = build_prompts(
        str(text_sections_path),
        max_chars=max_chars,
        exclude=set(skip_docs) if skip_docs else None,
    )
    prompt_paths = save_prompts(jobs, str(prompts_dir))
    print(f"  {len(jobs)} prompt(s) generated")
    print(f"  Saved to {prompts_dir}/")

    # Stats
    total_chars = sum(j.char_count for j in jobs)
    print(f"  Total content: {total_chars:,} chars")
    for j in jobs:
        print(f"    {j.char_count:>6,} chars | {j.source_file}")

    # Step 2: Execute
    if execute:
        print(f"\n[2/3] Executing via claude CLI ({claude_cmd})...")
        all_llm_outputs: list[dict] = []

        for i, job in enumerate(jobs):
            if resume:
                cached = prompts_dir / f"{_safe_name(job.source_file)}.response.json"
                if cached.exists():
                    try:
                        wrapper = json.loads(cached.read_text(encoding="utf-8"))
                        all_llm_outputs.append(wrapper)
                        print(f"  [{i + 1}/{len(jobs)}] {job.source_file} ... {len(wrapper.get('terms', []))} terms (cached) ✓")
                        continue
                    except Exception:
                        pass  # Corrupted cache, re-run

            print(f"  [{i + 1}/{len(jobs)}] {job.source_file} ...", end=" ", flush=True)
            try:
                response = execute_prompt(job.prompt_text, claude_cmd=claude_cmd, model=model)
                json_str = extract_json_from_response(response)
                parsed = json.loads(json_str)
                # Normalize: handle both {"terms": [...]} and raw [...] format
                if isinstance(parsed, list):
                    wrapper = {"terms": parsed}
                elif isinstance(parsed, dict) and "terms" in parsed:
                    wrapper = parsed
                else:
                    raise ValueError(f"Unexpected JSON structure: {type(parsed)}")
                terms = wrapper["terms"]
                # Tag source
                base_source = job.source_file.replace(" [part", "").replace("]", "").split(" [part")[0].strip()
                for t in terms:
                    t["source"] = base_source
                all_llm_outputs.append(wrapper)
                cached = prompts_dir / f"{_safe_name(job.source_file)}.response.json"
                cached.write_text(json.dumps(wrapper, ensure_ascii=False), encoding="utf-8")
                print(f"{len(terms)} terms ✓")
            except Exception as e:
                print(f"FAILED: {e}")
                # Continue with next doc

        # Merge all LLM outputs
        print(f"\n  Merging {len(all_llm_outputs)} LLM outputs...")
        merged_terms = []
        for out in all_llm_outputs:
            merged_terms.extend(out.get("terms", []))

        # Step 3: Dedup and save
        print(f"\n[3/3] Dedup and save...")
        llm_raw = json.dumps({"terms": merged_terms}, ensure_ascii=False)
        glossary = build_and_save_glossary(
            client_dir=client_dir,
            llm_raw_output=llm_raw,
        )
        print(f"  {len(glossary.terms)} terms saved to term_glossary.json")
    else:
        print(f"\n[2/3] Skipped (use --execute to run)")
        print(f"[3/3] Skipped")

    # Summary
    summary = {
        "client": client_path.name,
        "prompts_generated": len(jobs),
        "prompts_dir": str(prompts_dir),
        "executed": execute,
    }
    return summary


def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Term extraction orchestrator",
    )
    parser.add_argument("--client-dir", required=True, help="Client directory path")
    parser.add_argument("--execute", action="store_true", help="Execute prompts via claude CLI")
    parser.add_argument("--max-chars", type=int, default=10000, help="Max chars per prompt chunk")
    parser.add_argument("--skip", nargs="*", default=None, help="Document filenames to skip")
    parser.add_argument("--claude-cmd", default="claude", help="Claude CLI command path")
    parser.add_argument("--model", default=None, help="Claude model to use (e.g. sonnet, opus)")
    parser.add_argument("--resume", action="store_true", help="Skip already-cached prompts (断点续跑)")
    parser.add_argument("--force", action="store_true", help="强制执行，即使 term_glossary.json 已存在")
    args = parser.parse_args()

    try:
        summary = process_all(
            client_dir=args.client_dir,
            execute=args.execute,
            max_chars=args.max_chars,
            skip_docs=args.skip,
            claude_cmd=args.claude_cmd,
            model=args.model,
            resume=args.resume,
            force=args.force,
        )
        if summary.get("skipped"):
            print(f"\nDone (skipped — {summary.get('term_count', 0)} terms already exist)")
        else:
            print(f"\nDone. {summary['prompts_generated']} prompt(s) in {summary['prompts_dir']}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
