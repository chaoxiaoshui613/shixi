"""Orchestrator: coordinates term extraction across all parsed documents.

Architecture:
  Python orchestrator handles data I/O and workflow.
  An OpenAI-compatible API is the default LLM engine. Claude Code CLI remains
  available as an optional local provider.

Usage:
    # Build prompts only (review before executing)
    python -m ingest.term_extraction.orchestrator --client-dir clients/baishan

    # Build + execute via the configured API + auto dedup
    python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path
from dataclasses import dataclass, field

from ingest.llm.client import LLMClient, get_reasoning_effort
from ingest.entity_resolution import append_resolution_report, resolve_terms
from ingest.extraction_input import extraction_sections_path
from ingest.section_text import section_to_text as render_section_to_text
from ingest.fact_extraction.orchestrator import (
    _analyze_heading_structure,
    _render_section as _render_fact_section,
    _has_content,
)
from ingest.term_extraction.service import (
    build_and_save_glossary,
    extract_contact_terms_from_sections,
    parse_llm_terms,
    dedup_and_merge,
)

SYSTEM_PROMPT = """You are a domain-adaptive, deterministic terminology extractor for a knowledge-graph entity pool.

Goal:
Build a stable, reusable vocabulary for later fact and relation extraction.
Prefer completeness over precision. When a candidate has a clear source span and
names a reusable concept, extract it. Skip only when the candidate is a full sentence,
a joined list, or a pure factual value without a stable label.
Do not erase the underlying fact from the source document.

Domain adaptation:
Infer the document's domain from the document itself.
The examples below describe structural patterns, not a fixed vocabulary or whitelist.
Do not import terminology, assumptions, or parent concepts from another domain.

Core rule:
A term MUST be a reusable noun phrase, named entity, acronym, product or service name,
protocol, standard, certification, model, method, metric label, or domain concept that
appears explicitly in the document.
Use the literal source span or a shorter literal noun head from the same span.
Do NOT paraphrase, summarize, generalize, or invent a term that is not written there.
Do NOT extract a term if you cannot point to an exact source span.

## What to extract
- Named entities: organizations, companies, products, places, projects, standards,
  certifications, models, methods, protocols, or other explicitly named objects.
- Stable domain concepts: reusable noun phrases, modules, capabilities, technologies,
  processes, materials, diseases, legal concepts, financial instruments, or similar
  domain vocabulary when the document clearly treats them as concepts.
- Metric LABELS and indicator names, without their specific values.
- Acronyms and aliases that are explicitly used in the document.
- Marketing positioning labels and competitive claims that the document uses as stable
  references (e.g., "国产龙头", "领导者", "唯一国产方案") — extract as concept category.
- Awards, honors, and achievement titles when they are explicitly named and referenced
  as achievements (e.g., "2024年度国有企业十大数字技术成果") — extract as concept category.
- Industry/application domain names when the document treats them as application areas
  or target markets (e.g., "半导体", "航空航天", "量子计算") — extract as concept category.
- Organizational roles, team names, and job titles when the document uses them as stable
  references to people or functions (e.g., "技术销售", "战略支撑中心主任") — extract as
  concept category.
- Competitor product models and brand names when the document mentions them for
  comparison or benchmarking — extract as product category.
  This includes competitor model numbers (e.g., "NS系列", "PC06", "SH-660", "PE112")
  that appear in comparison tables or benchmarking lists.
- Software/product full names that include version numbers when the document uses them
  as named deliverables (e.g., "基于人工智能的无损检测系统V1.0",
  "智能机械主轴跳动检测系统V1.0") — extract as product category.
- Patent full names when they appear as "一种××方法/装置/系统" in patent lists
  (e.g., "一种直线压电马达", "一种冲击式压电旋转马达") — extract as concept category.
- Metric labels and management concepts from the document's "信息化建设", "质量管理",
  or similar sections — extract as concept or acronym category.
  Examples: "OEE", "PLM", "ERP", "MES", "WMS", "审批耗时", "安全生产".

## Hard rejects for the term list
- Full sentences, clauses, or outcome descriptions that are not a named concept.
- A generic verb or adjective by itself.
- A phrase whose main meaning is a pure factual value (standalone number, date, or
  measurement without a stable label). When a number is part of a named spec or
  capability (e.g., "0.1纳米分辨率", "24位数字控制"), treat it as a stable name, not
  a measurement, and extract it.
- A joined example list containing /, 、, commas, semicolons, |, or ending with 等.
  Never return the joined list as one term.
- An item taken only from a scenario/example list, unless the document independently
  defines, labels, repeats, or relates that item as a reusable concept.
- Treat "A及B", "A和B", and "A与B" as joined examples when they are only combining
  two concepts, not naming one stable reusable object.
- A parent concept inferred by the model when the parent phrase is not literal.
- Contact labels and explicit contact endpoints may become terms with category
  "contact". Keep the original label/value wording when it appears in the source.
- Compound marketing labels joined by "and/with/plus" wording should be skipped when
  they are only grouping examples rather than naming one stable concept.

## Fact and evidence rule
Facts are not discarded. Keep factual claims for the facts/observation stage.
For example, a phrase like "覆盖200+国家和地区" or "提升某指标至80%以上"
belongs to evidence or an observation, not to the entity name.
If a stable metric label appears literally, extract the label as term and keep the
value, qualifier, and wording in plain/evidence.
If no stable label appears, do not invent one merely to represent the value claim.
Coverage claims and KPI targets belong in facts or observations, not entity names.
Awards, honors, marketing positioning labels, and competitive claims ARE valid entity
names when the document uses them as stable references — extract them as terms.
Contact labels and contact endpoints are allowed entity exceptions.

## Numeric-name rule
Do not reject a term only because it contains digits.
Keep digits when they are part of an explicitly named product, model, version,
standard, protocol, classification, or other stable name.
Spec names that include numbers as part of the name (e.g., "0.1纳米分辨率",
"24位数字控制", "4-20mA输出") are stable names, not measurements. Extract them.
Reject digits only when they express a standalone measurement, amount, range, date,
duration, or coverage without a stable label. Use the surrounding words and source
span to distinguish the two cases.

## Granularity and naming rules
- Prefer the shortest unambiguous literal noun phrase from the source span.
- Do not remove a modifier if that would change the concept's identity or scope.
  Keep the shortest literal form that still names the same reusable thing.
  Remove only a generic functional wrapper such as "提供", "支持", or "用于" when
  the remaining noun phrase appears literally in the same span.
- If Chinese and English/acronym forms both appear, output one canonical term and put
  the other forms in variants.
- If multiple spellings, transliterations, or brand variants refer to the same object,
  output one canonical term and place the rest in variants.
- If parent and subtype both appear literally, keep the more specific term.
  Keep the parent only when it has its own independent definition or relation.
- Do not output multiple wording variants as separate terms just to increase coverage.

## Output rules
- Output at most 30 high-value terms per document chunk.
- 30 is a hard maximum, not a target. Return fewer terms when fewer candidates
  meet every rule; never fill the quota with weak or borderline candidates.
- Each term needs a concise plain-language explanation in Chinese.
- category must be one of: acronym | concept | product | jargon | contact
- variants must be an array of aliases or alternative names; [] if none.
- source_span must be the exact short document text that proves the term exists.
  It must contain the canonical term or one of its explicit variants literally.
- Return ONLY valid JSON, no markdown fences, no commentary.

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...], "source_span": "..."}]}"""


def section_to_text(sec: dict) -> str:
    """Render a section as compact text."""
    return render_section_to_text(sec)


@dataclass
class PromptJob:
    source_file: str
    prompt_text: str
    char_count: int = 0
    doc_text: str = ""
    base_source: str = ""


def build_prompts(
    text_sections_path: str,
    max_chars: int = 2000,
    exclude: set[str] | None = None,
    llm: "LLMClient | None" = None,
) -> list[PromptJob]:
    """Group sections by source_file, build one self-contained prompt per doc.

    Uses heading structure analysis to add [上下文: {topic}] prefixes to
    subheadings, so the LLM knows which product/section a term belongs to.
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
        # Use heading structure analysis for context-aware chunking
        groups = _analyze_heading_structure(secs, llm, source_file)
        chunks: list[str] = []
        current = ""

        for topic, group_secs in groups:
            for sec in group_secs:
                if not _has_content(sec):
                    continue

                rendered = _render_fact_section(sec).strip()
                if not rendered:
                    continue

                heading = (sec.get("heading", "") or "").strip()
                if topic and heading != topic:
                    rendered = f"[上下文: {topic}]\n{rendered}"

                candidate = f"{current}\n{rendered}".strip() if current else rendered
                if current and len(candidate) > max_chars:
                    chunks.append(current.strip())
                    current = rendered
                else:
                    current = candidate

        if current.strip():
            chunks.append(current.strip())

        # Build jobs from chunks
        if len(chunks) <= 1:
            full_text = chunks[0] if chunks else ""
            prompt = _make_prompt(source_file, full_text, is_chunk=False)
            jobs.append(PromptJob(
                source_file=source_file,
                prompt_text=prompt,
                char_count=len(full_text),
                doc_text=full_text,
                base_source=source_file,
            ))
        else:
            for i, chunk in enumerate(chunks):
                sf = f"{source_file} [part {i + 1}]"
                prompt = _make_prompt(sf, chunk, is_chunk=True)
                jobs.append(PromptJob(
                    source_file=sf,
                    prompt_text=prompt,
                    char_count=len(chunk),
                    doc_text=chunk,
                    base_source=source_file,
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


def _base_source_name(source_file: str) -> str:
    return re.sub(r"\s+\[part\s+\d+\]$", "", source_file).strip()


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
            f"stderr: {result.stderr[:500]}\n"
            f"stdout: {result.stdout[:500]}"
        )
    return result.stdout.strip()


def execute_api_prompt(prompt: str, model: str | None = None, max_tokens: int = 8192) -> tuple[str, str]:
    """Execute a prompt with the project's OpenAI-compatible LLM client.

    Returns (content, finish_reason) so callers can detect truncated responses.
    """
    response = LLMClient(model=model).chat(
        system=SYSTEM_PROMPT,
        user=prompt,
        max_tokens=max_tokens,
        reasoning_effort=get_reasoning_effort("TERM", "none"),
    )
    return response.content.strip(), response.finish_reason


def compact_retry_prompt(prompt: str, reason: str) -> str:
    """Build a smaller-output retry prompt for unstable JSON completions."""
    return (
        f"{prompt}\n\n"
        "The previous response could not be used because: "
        f"{reason}.\n"
        "Retry with a smaller, stricter output:\n"
        "- Return ONLY valid JSON.\n"
        "- Extract at most 30 high-value terms.\n"
        "- Extract only literal reusable entity terms that appear in the document.\n"
        "- Skip joined lists, scenario examples, slogans, clauses, and numeric value claims.\n"
        "- Contact labels/endpoints may use category contact; keep their literal wording.\n"
        "- Put concrete numbers or percentages in plain, never in term unless they are part of a contact endpoint.\n"
        "- Keep each plain explanation under 45 Chinese characters.\n"
        "- variants must be a short array; use [] if there are no aliases.\n"
        "- source_span must be the exact short document text that proves the term exists.\n"
        "- Do not include markdown, comments, trailing commas, or incomplete strings.\n"
        'Schema: {"terms":[{"term":"...","plain":"...","category":"acronym|concept|product|jargon|contact","variants":[],"source_span":"..."}]}\n'
    )


def _make_prompt(source_file: str, doc_text: str, is_chunk: bool = False) -> str:
    begin = "DOCUMENT CHUNK" if is_chunk else "DOCUMENT"
    return (
        f"Document: {source_file}\n\n"
        f"---BEGIN {begin}---\n{doc_text}\n---END {begin}---\n\n"
        f"Extract only entity-pool terms that pass the system rules. "
        f"Return ONLY valid JSON per the schema."
    )


def _parse_terms_response(response: str) -> dict:
    json_str = extract_json_from_response(response)
    parsed = json.loads(json_str)
    if isinstance(parsed, list):
        return {"terms": parsed}
    if isinstance(parsed, dict) and "terms" in parsed:
        return parsed
    raise ValueError(f"Unexpected JSON structure: {type(parsed)}")


def _split_text(text: str, max_chars: int) -> list[str]:
    chunks: list[str] = []
    current: list[str] = []
    current_len = 0
    for line in text.split("\n"):
        line_len = len(line) + 1
        if current_len + line_len > max_chars and current:
            chunks.append("\n".join(current))
            current = []
            current_len = 0
        current.append(line)
        current_len += line_len
    if current:
        chunks.append("\n".join(current))
    return chunks


def _execute_term_job(
    job: PromptJob,
    prompts_dir: Path,
    provider: str,
    model: str | None,
    claude_cmd: str,
    resume: bool,
    force: bool = False,
    depth: int = 0,
) -> dict:
    cached = prompts_dir / f"{_safe_name(job.source_file)}.response.json"
    if resume and not force and cached.exists():
        return json.loads(cached.read_text(encoding="utf-8"))

    try:
        response, finish_reason = (
            execute_api_prompt(job.prompt_text, model=model)
            if provider == "api"
            else (execute_prompt(job.prompt_text, claude_cmd=claude_cmd, model=model), "")
        )
        if provider == "api" and not response.strip():
            response, finish_reason = execute_api_prompt(
                compact_retry_prompt(job.prompt_text, "empty completion"),
                model=model,
                max_tokens=4096,
            )
        if provider == "api" and finish_reason == "length" and not response.strip():
            response, finish_reason = execute_api_prompt(
                compact_retry_prompt(job.prompt_text, f"truncated (finish_reason={finish_reason})"),
                model=model,
                max_tokens=16384,
            )
        try:
            wrapper = _parse_terms_response(response)
        except json.JSONDecodeError as parse_error:
            if provider != "api":
                raise
            retry_max = 16384 if finish_reason == "length" else 4096
            response, finish_reason = execute_api_prompt(
                compact_retry_prompt(job.prompt_text, str(parse_error)),
                model=model,
                max_tokens=retry_max,
            )
            wrapper = _parse_terms_response(response)

        base_source = job.base_source or _base_source_name(job.source_file)
        terms = wrapper.get("terms", [])
        if not terms:
            print(f"[WARN] {job.source_file}: extracted 0 terms (finish_reason={finish_reason})")
        for term in terms:
            term["source"] = base_source
        cached.write_text(json.dumps(wrapper, ensure_ascii=False), encoding="utf-8")
        return wrapper
    except Exception:
        if depth < 2 and len(job.doc_text) > 700:
            sub_max = max(500, len(job.doc_text) // 2)
            subchunks = _split_text(job.doc_text, sub_max)
            if len(subchunks) > 1:
                print(f"(split retry {len(subchunks)}) ", end="", flush=True)
                merged: list[dict] = []
                base_source = job.base_source or _base_source_name(job.source_file)
                for index, chunk in enumerate(subchunks, start=1):
                    sub_source = f"{job.source_file} [subpart {index}]"
                    subjob = PromptJob(
                        source_file=sub_source,
                        prompt_text=_make_prompt(sub_source, chunk, is_chunk=True),
                        char_count=len(chunk),
                        doc_text=chunk,
                        base_source=base_source,
                    )
                    sub_wrapper = _execute_term_job(
                        subjob,
                        prompts_dir,
                        provider,
                        model,
                        claude_cmd,
                        resume,
                        depth + 1,
                    )
                    merged.extend(sub_wrapper.get("terms", []))
                wrapper = {"terms": merged}
                cached.write_text(json.dumps(wrapper, ensure_ascii=False), encoding="utf-8")
                return wrapper
        raise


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
    max_chars: int = 2000,
    skip_docs: list[str] | None = None,
    claude_cmd: str = "claude",
    provider: str = "api",
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
) -> dict:
    """Full orchestrator pipeline.

    1. Build prompts from text_sections.json
    2. Optionally execute via the configured LLM provider
    3. Always dedup and save via Python module

    Returns summary dict.
    """
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "prompts"
    text_sections_path = extraction_sections_path(client_path)

    if not text_sections_path.exists():
        raise FileNotFoundError(f"extraction sections not found: {text_sections_path}")

    print("=" * 60)
    print(f"Orchestrator: {client_path.name}")
    print("=" * 60)
    print(f"  Extraction input: {text_sections_path.name}")

    # Completion guard: rerun whenever the selected extraction input is newer.
    glossary_path = client_path / "knowledge" / "term_glossary.json"
    input_is_newer = (
        glossary_path.exists()
        and text_sections_path.stat().st_mtime > glossary_path.stat().st_mtime
    )
    if glossary_path.exists() and not force and not input_is_newer:
        try:
            existing = json.loads(glossary_path.read_text(encoding="utf-8"))
            existing_terms = existing.get("terms", []) if isinstance(existing, dict) else []
            if len(existing_terms) > 0:
                print(f"  term_glossary.json 已存在（{len(existing_terms)} 条术语），跳过。")
                print(f"  加 --force 重新执行。")
                return {"skipped": True, "reason": "already_exists", "term_count": len(existing_terms)}
        except Exception:
            pass  # Corrupted or empty, re-run
    elif input_is_newer and not force:
        print("  Extraction input is newer than term_glossary.json; rebuilding terms.")

    # Step 1: Build prompts
    print("\n[1/3] Building extraction prompts...")
    llm_for_analysis = LLMClient(model=model) if execute and provider == "api" else None
    jobs = build_prompts(
        str(text_sections_path),
        max_chars=max_chars,
        exclude=set(skip_docs) if skip_docs else None,
        llm=llm_for_analysis,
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
        engine = (
            f"OpenAI-compatible API (model: {model or 'default'})"
            if provider == "api"
            else f"claude CLI ({claude_cmd})"
        )
        print(f"\n[2/3] Executing via {engine}...")
        all_llm_outputs: list[dict] = []
        failed_jobs: list[str] = []

        use_cache = resume and not force
        for i, job in enumerate(jobs):
            if use_cache:
                cached = prompts_dir / f"{_safe_name(job.source_file)}.response.json"
                if cached.exists():
                    try:
                        wrapper = json.loads(cached.read_text(encoding="utf-8"))
                        all_llm_outputs.append(wrapper)
                        print(f"  [{i + 1}/{len(jobs)}] {job.source_file} ... {len(wrapper.get('terms', []))} terms (cached) OK")
                        continue
                    except Exception:
                        pass  # Corrupted cache, re-run

            print(f"  [{i + 1}/{len(jobs)}] {job.source_file} ...", end=" ", flush=True)
            try:
                wrapper = _execute_term_job(job, prompts_dir, provider, model, claude_cmd, use_cache, force=force)
                terms = wrapper.get("terms", [])
                all_llm_outputs.append(wrapper)
                print(f"{len(terms)} terms OK")
            except Exception as e:
                print(f"FAILED: {e}")
                failed_jobs.append(f"{job.source_file}: {e}")

        # Merge all LLM outputs
        print(f"\n  Merging {len(all_llm_outputs)} LLM outputs...")
        merged_terms = []
        for out in all_llm_outputs:
            merged_terms.extend(out.get("terms", []))

        recovered_contacts = extract_contact_terms_from_sections(
            str(text_sections_path),
            exclude_sources=set(skip_docs) if skip_docs else None,
        )
        if recovered_contacts:
            merged_terms.extend(recovered_contacts)
            print(f"  Recovered {len(recovered_contacts)} explicit contact endpoint(s) from source text")

        if failed_jobs:
            raise RuntimeError(
                f"{len(failed_jobs)} term-extraction LLM task(s) failed; "
                "term extraction is incomplete.\n"
                + "\n".join(failed_jobs)
            )

        # Step 3: Dedup and save
        print(f"\n[3/3] Dedup and save...")
        llm_raw = json.dumps({"terms": merged_terms}, ensure_ascii=False)
        normalized_terms, resolution_report = resolve_terms(
            dedup_and_merge(parse_llm_terms(llm_raw)),
            text_sections_path=str(text_sections_path),
            model=model,
        )
        append_resolution_report(client_dir, resolution_report)
        glossary = build_and_save_glossary(
            client_dir=client_dir,
            llm_raw_output=llm_raw,
            terms=normalized_terms,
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
    parser.add_argument("--execute", action="store_true", help="Execute prompts via configured LLM provider")
    parser.add_argument("--max-chars", type=int, default=2000, help="Max chars per prompt chunk")
    parser.add_argument("--skip", nargs="*", default=None, help="Document filenames to skip")
    parser.add_argument("--claude-cmd", default="claude", help="Claude CLI command path")
    parser.add_argument("--provider", choices=["api", "claude"], default="api", help="LLM provider (default: api)")
    parser.add_argument("--model", default=None, help="Model name for the selected provider")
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
            provider=args.provider,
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
