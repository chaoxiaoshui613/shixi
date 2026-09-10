"""Route parsed documents to full text or a concise, evidence-backed brief.

This stage never changes the parsed source sections. It writes a second section
file for downstream extraction: documents marked ``full`` are copied unchanged;
documents marked ``brief`` become a single one- or two-sentence section.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

from ingest.extraction_input import raw_sections_path, routed_sections_path
from ingest.llm.client import LLMClient, get_reasoning_effort
from ingest.section_text import section_to_text


SYSTEM_PROMPT = """You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": ONLY for single-record evidence documents whose sole graph value is
  that something was granted, registered, issued, tested, assessed, or passed.
  This is restricted to: patent certificates, compliance certificates, licences,
  awards, registration extracts, and test or assessment reports. If the document
  is NOT one of these types, choose "full".
- "full": Preserve the original document in all other cases. This includes but
  is not limited to: company introductions, product and technical explanations,
  capability descriptions, business processes, customer cases, comparisons,
  strategy documents, contact directories, specification matrices, promotional
  materials, video transcripts, presentation scripts, and any narrative or
  explanatory text that contains reusable knowledge, product names, numerical
  data, or technical details.

Default to "full" when uncertain. A document is "brief" only if it is a formal
certificate, licence, or test report — not merely because it is short, simple,
or conversational.

Use filename, title, and headings as hints, but confirm against the
content sample. The deciding question is:
- Is this a certificate, licence, or test report whose value is a single record?
  Choose "brief".
- Everything else? Choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}"""


@dataclass
class RouteJob:
    source_file: str
    title: str
    sections: list[dict]
    prompt: str
    sample_text: str


def _json_object(content: str) -> dict:
    raw = (content or "").strip()
    if "```" in raw:
        parts = raw.split("```")
        raw = next(
            (
                part.removeprefix("json").strip()
                for part in parts
                if part.strip().startswith(("{", "json"))
            ),
            raw,
        )
    start = raw.find("{")
    end = raw.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("routing response did not contain a JSON object")
    parsed = json.loads(raw[start:end + 1])
    if not isinstance(parsed, dict):
        raise ValueError("routing response must be a JSON object")
    return parsed


def _text_compact(value: str) -> str:
    return re.sub(r"\s+", "", value or "")


def _document_title(source_file: str, outline_titles: dict[str, str]) -> str:
    return outline_titles.get(source_file) or Path(source_file).stem


def _load_outline_titles(client_path: Path) -> dict[str, str]:
    outline_path = client_path / "knowledge" / "document_outline.json"
    if not outline_path.exists():
        return {}
    try:
        items = json.loads(outline_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}

    titles: dict[str, str] = {}
    if not isinstance(items, list):
        return titles
    for item in items:
        if not isinstance(item, dict):
            continue
        source_file = str(item.get("source_file", "")).strip()
        title = str(item.get("title", "")).strip()
        if source_file and title:
            titles[source_file] = title
    return titles


def _render_with_page(section: dict) -> str:
    text = section_to_text(section).strip()
    if not text:
        return ""
    page = section.get("page_number")
    page_label = f"Page: {page}" if page is not None else "Page: unknown"
    return f"[{page_label}]\n{text}"


def _document_sample(sections: list[dict], max_chars: int) -> tuple[str, list[str]]:
    rendered = [_render_with_page(section) for section in sections]
    rendered = [text for text in rendered if text]
    headings = []
    for section in sections:
        heading = str(section.get("heading", "") or "").strip()
        if heading and heading not in headings:
            headings.append(heading)

    full_text = "\n\n".join(rendered)
    if len(full_text) <= max_chars:
        return full_text, headings

    first_budget = max_chars * 2 // 3
    last_budget = max_chars - first_budget
    first = full_text[:first_budget].rsplit("\n", 1)[0].strip() or full_text[:first_budget].strip()
    last = full_text[-last_budget:].split("\n", 1)[-1].strip() or full_text[-last_budget:].strip()
    return f"{first}\n\n[... middle omitted ...]\n\n{last}", headings


def build_route_jobs(client_dir: str | Path, sample_chars: int = 3600) -> list[RouteJob]:
    client_path = Path(client_dir)
    raw_path = raw_sections_path(client_path)
    if not raw_path.exists():
        raise FileNotFoundError(f"parsed sections not found: {raw_path}")

    sections = json.loads(raw_path.read_text(encoding="utf-8"))
    if not isinstance(sections, list):
        raise ValueError(f"parsed sections must be a JSON list: {raw_path}")

    by_source: OrderedDict[str, list[dict]] = OrderedDict()
    for section in sections:
        if not isinstance(section, dict):
            continue
        source_file = str(section.get("source_file", "unknown")).strip() or "unknown"
        by_source.setdefault(source_file, []).append(section)

    outline_titles = _load_outline_titles(client_path)
    jobs: list[RouteJob] = []
    for source_file, doc_sections in by_source.items():
        sample_text, headings = _document_sample(doc_sections, sample_chars)
        title = _document_title(source_file, outline_titles)
        heading_text = "\n".join(f"- {heading}" for heading in headings[:24]) or "(no headings)"
        prompt = (
            f"Filename: {source_file}\n"
            f"Document title: {title}\n"
            f"Headings:\n{heading_text}\n\n"
            f"---BEGIN CONTENT SAMPLE---\n{sample_text}\n---END CONTENT SAMPLE---\n\n"
            "Classify this document and return the required JSON."
        )
        jobs.append(RouteJob(
            source_file=source_file,
            title=title,
            sections=doc_sections,
            prompt=prompt,
            sample_text=sample_text,
        ))
    return jobs


def _cache_name(source_file: str) -> str:
    safe = re.sub(r'[\\/:*?"<>|]+', "_", source_file).strip(" ._")
    safe = re.sub(r"\s+", "_", safe)[:80] or "document"
    digest = hashlib.sha256(source_file.encode("utf-8")).hexdigest()[:12]
    return f"{safe}_{digest}"


def _locate_evidence(sections: list[dict], excerpt: str) -> dict | None:
    compact_excerpt = _text_compact(excerpt)
    if len(compact_excerpt) < 6:
        return None
    for section in sections:
        rendered = _text_compact(section_to_text(section))
        if compact_excerpt in rendered:
            return {
                "page_number": section.get("page_number"),
                "text": excerpt.strip(),
            }
    return None


_CJK_ORGANIZATION_RE = re.compile(
    r"[\u4e00-\u9fffA-Za-z0-9]{2,}"
    r"(?:有限责任公司|股份有限公司|有限公司|集团)"
)
_EN_ORGANIZATION_RE = re.compile(
    r"\b(?:[A-Z][A-Za-z0-9.,&']*\s+){1,12}"
    r"(?:Co\.,?\s*Ltd\.?|Ltd\.?|Inc\.?|LLC|Corp\.?|GmbH|Limited)\b",
)
_UPPER_IDENTIFIER_RE = re.compile(r"\b[A-Z]{2,}[A-Z0-9._/-]*\b")
_ALNUM_IDENTIFIER_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9._/-]*\d[A-Za-z0-9._/-]*\b")
_DATE_OR_NUMBER_RE = re.compile(
    r"\b\d{4}[-/.]\d{1,2}[-/.]\d{1,2}\b|"
    r"\b(?:\d{1,2}[-/.]){2}\d{2,4}\b|"
    r"\b\d{4}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\b"
)


def _literal_claim_tokens(text: str) -> list[str]:
    tokens = set()
    for pattern in (
        _CJK_ORGANIZATION_RE,
        _EN_ORGANIZATION_RE,
        _UPPER_IDENTIFIER_RE,
        _ALNUM_IDENTIFIER_RE,
        _DATE_OR_NUMBER_RE,
    ):
        for match in pattern.findall(text or ""):
            token = _text_compact(match)
            if len(token) >= 3:
                tokens.add(token)
    return sorted(tokens, key=len, reverse=True)


def _source_organization_names(source_text: str, pattern: re.Pattern, minimum_length: int) -> list[str]:
    return [
        compact
        for compact in {
            _text_compact(match)
            for match in pattern.findall(source_text)
        }
        if len(compact) >= minimum_length
    ]


def _literal_token_present(token: str, source_text: str, compact_source: str) -> bool:
    if token in compact_source:
        return True

    # Organization patterns can include their sentence lead-in, for example
    # "patent owner is <company>" or "This report is for <company>". Accept
    # the claim only when a complete organization name extracted from the
    # source occurs inside that claim. This tolerates role wording but rejects
    # translated, shortened, or otherwise altered organization names.
    organization_patterns = (
        (_CJK_ORGANIZATION_RE, 6),
        (_EN_ORGANIZATION_RE, 8),
    )
    for organization_pattern, minimum_length in organization_patterns:
        if not organization_pattern.search(token):
            continue
        source_names = _source_organization_names(
            source_text,
            organization_pattern,
            minimum_length,
        )
        if any(source_name in token for source_name in source_names):
            return True
    return False


def _validate_document_literals(text: str, job: RouteJob) -> list[str]:
    source_text = "\n".join(section_to_text(section) for section in job.sections)
    compact_source = _text_compact(source_text)
    return [
        token
        for token in _literal_claim_tokens(text)
        if not _literal_token_present(token, source_text, compact_source)
    ]


def _validated_decision(response: dict, job: RouteJob) -> tuple[dict, str | None]:
    mode = str(response.get("mode", "")).strip().lower()
    document_type = str(response.get("document_type", "")).strip()
    reason = str(response.get("reason", "")).strip()

    if mode == "full":
        return {
            "mode": "full",
            "document_type": document_type,
            "brief": "",
            "evidence": [],
            "reason": reason,
            "decision_source": "llm",
        }, None
    if mode != "brief":
        return {}, "mode must be full or brief"

    raw_sentences = response.get("sentences")
    if not isinstance(raw_sentences, list):
        # Keep old routing caches and the simpler brief format usable. Internally
        # the output still records evidence against its single concise section.
        raw_sentences = [{
            "text": str(response.get("brief", "")).strip(),
            "evidence": response.get("evidence", []),
        }]
    if not 1 <= len(raw_sentences) <= 2:
        return {}, "brief decision requires one or two concise sentences"

    sentence_evidence: list[dict] = []
    brief_parts: list[str] = []
    for item in raw_sentences:
        if not isinstance(item, dict):
            return {}, "each sentence must be an object"
        sentence = str(item.get("text", "")).strip()
        raw_evidence = item.get("evidence", [])
        if not sentence or not isinstance(raw_evidence, list):
            return {}, "each sentence requires text and an evidence array"

        evidence: list[dict] = []
        for excerpt in raw_evidence[:3]:
            located = _locate_evidence(job.sections, str(excerpt))
            if located and located not in evidence:
                evidence.append(located)
        if not evidence:
            return {}, "each brief sentence requires literal evidence from the parsed document"

        brief_parts.append(sentence)
        sentence_evidence.append({
            "sentence": sentence,
            "evidence": evidence,
        })

    brief = " ".join(brief_parts)
    if len(brief) < 12:
        return {}, "brief must be at least 12 characters"
    if len(brief) > 600:
        return {}, "brief must not exceed 600 characters"
    validation_warnings = []
    if len(brief) > 320:
        validation_warnings.append(
            f"brief is {len(brief)} characters; preferred maximum is 320"
        )
    missing_tokens = _validate_document_literals(brief, job)
    if missing_tokens:
        return {}, f"brief has identifiers not present in the source document: {', '.join(missing_tokens[:3])}"

    return {
        "mode": "brief",
        "document_type": document_type,
        "brief": brief,
        "evidence": sentence_evidence,
        "reason": reason,
        "decision_source": "llm",
        "validation_status": "warning" if validation_warnings else "pass",
        "validation_warnings": validation_warnings,
    }, None


def _fallback_full(error: str) -> dict:
    return {
        "mode": "full",
        "document_type": "",
        "brief": "",
        "evidence": [],
        "reason": "Routing could not verify a concise, evidence-backed brief; original text is preserved.",
        "decision_source": "fallback_full",
        "error": error,
    }


def _repair_prompt(job: RouteJob, raw_response: dict, reason: str) -> str:
    previous = json.dumps(raw_response, ensure_ascii=False)
    return (
        f"{job.prompt}\n\n"
        f"The previous JSON was rejected because: {reason}.\n"
        f"Previous JSON: {previous}\n\n"
        "Correct the JSON. Keep a single-record evidence document brief even when "
        "it has many fields, but use full for a multi-value directory, list, "
        "mapping, or matrix when a brief would lose independently useful entries. "
        "Use the required brief/evidence JSON format. The brief must be a complete "
        "12-600 character factual sentence, not a title alone. Prefer 12-320 "
        "characters and describe the record broadly rather than enumerating "
        "every model or standard. "
        "For an assessment "
        "report, state what was assessed and its scope or outcome when present. "
        "Multiple evidence excerpts may jointly support the brief. Keep named "
        "objects in their exact source spelling. Return ONLY the required JSON."
    )


def _brief_section(job: RouteJob, decision: dict) -> dict:
    pages = [
        item.get("page_number")
        for sentence in decision["evidence"]
        for item in sentence["evidence"]
        if item.get("page_number") is not None
    ]
    return {
        "source_file": job.source_file,
        "heading": f"{job.title} - concise document brief",
        "level": 1,
        "paragraphs": [decision["brief"]],
        "page_number": pages[0] if pages else None,
        "needs_llm_segmentation": False,
        "tables": [],
        "routing_mode": "brief",
        "routing_evidence": decision["evidence"],
        "routing_validation_status": decision.get("validation_status", "pass"),
        "routing_validation_warnings": decision.get("validation_warnings", []),
    }


def process_documents(
    client_dir: str,
    execute: bool = False,
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
    sample_chars: int = 3600,
) -> dict:
    """Write routing decisions and the section file consumed by later stages."""
    client_path = Path(client_dir)
    knowledge_dir = client_path / "knowledge"
    chunks_dir = knowledge_dir / "chunks"
    prompts_dir = chunks_dir / "routing"
    report_path = knowledge_dir / "document_routing.json"
    routed_path = routed_sections_path(client_path)

    jobs = build_route_jobs(client_path, sample_chars=sample_chars)
    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        (prompts_dir / f"{_cache_name(job.source_file)}.routing.prompt.md").write_text(
            f"{SYSTEM_PROMPT}\n\n---\n\n{job.prompt}",
            encoding="utf-8",
        )

    print("=" * 60)
    print(f"Document routing - {client_path.name}")
    print("=" * 60)
    print(f"  {len(jobs)} document(s) detected")
    if not execute:
        print("  Prompts saved. Use --execute to create routed sections.")
        return {"client": client_path.name, "documents": len(jobs), "executed": False}

    llm = LLMClient(model=model)
    decisions: dict[str, dict] = {}
    for index, job in enumerate(jobs, start=1):
        cache_path = prompts_dir / f"{_cache_name(job.source_file)}.routing.response.json"
        print(f"  [{index}/{len(jobs)}] {job.source_file} ...", end=" ", flush=True)
        try:
            if resume and not force and cache_path.exists():
                raw_response = json.loads(cache_path.read_text(encoding="utf-8"))
                cached_label = "cached"
            else:
                reply = llm.chat(
                    system=SYSTEM_PROMPT,
                    user=job.prompt,
                    max_tokens=1024,
                    reasoning_effort=get_reasoning_effort("DOCUMENT_ROUTING", "none"),
                )
                raw_response = _json_object(reply.content)
                cache_path.write_text(
                    json.dumps(raw_response, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
                cached_label = "llm"

            decision, validation_error = _validated_decision(raw_response, job)
            if validation_error:
                repair = llm.chat(
                    system=SYSTEM_PROMPT,
                    user=_repair_prompt(job, raw_response, validation_error),
                    max_tokens=1024,
                    reasoning_effort=get_reasoning_effort("DOCUMENT_ROUTING", "none"),
                )
                repaired_response = _json_object(repair.content)
                decision, validation_error = _validated_decision(repaired_response, job)
                if validation_error:
                    decision = _fallback_full(validation_error)
                    cached_label = f"fallback: {validation_error[:80]}"
                else:
                    raw_response = repaired_response
                    cache_path.write_text(
                        json.dumps(raw_response, ensure_ascii=False, indent=2),
                        encoding="utf-8",
                    )
                    cached_label = f"{cached_label}-repaired"
            decisions[job.source_file] = decision
            warning_suffix = ""
            if decision.get("validation_warnings"):
                warning_suffix = f"; warning: {decision['validation_warnings'][0]}"
            print(f"{decision['mode']} ({cached_label}{warning_suffix})")
        except Exception as exc:
            decisions[job.source_file] = _fallback_full(str(exc))
            print("full (fallback)")

    routed_sections: list[dict] = []
    report_docs: list[dict] = []
    for job in jobs:
        decision = decisions[job.source_file]
        if decision["mode"] == "brief":
            routed_sections.append(_brief_section(job, decision))
            output_sections = 1
        else:
            routed_sections.extend(job.sections)
            output_sections = len(job.sections)
        report_docs.append({
            "source_file": job.source_file,
            "title": job.title,
            "input_sections": len(job.sections),
            "output_sections": output_sections,
            **decision,
        })

    routed_path.write_text(
        json.dumps(routed_sections, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    summary = {
        "full": sum(item["mode"] == "full" for item in report_docs),
        "brief": sum(item["mode"] == "brief" for item in report_docs),
        "fallback_full": sum(item.get("decision_source") == "fallback_full" for item in report_docs),
    }
    report = {
        "version": 1,
        "input_sections": str(raw_sections_path(client_path)),
        "routed_sections": str(routed_path),
        "summary": summary,
        "documents": report_docs,
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  Routed sections: {len(routed_sections)}")
    print(f"  Summary: full={summary['full']}, brief={summary['brief']}, fallback_full={summary['fallback_full']}")
    return {
        "client": client_path.name,
        "documents": len(jobs),
        "executed": True,
        "routed_sections": str(routed_path),
        "report": str(report_path),
        **summary,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Route documents to full or concise extraction input")
    parser.add_argument("--client-dir", required=True, help="Client directory")
    parser.add_argument("--execute", action="store_true", help="Run routing with the configured LLM API")
    parser.add_argument("--model", default=None, help="LLM model")
    parser.add_argument("--resume", action="store_true", help="Reuse valid routing responses")
    parser.add_argument("--force", action="store_true", help="Ignore cached routing responses")
    parser.add_argument("--sample-chars", type=int, default=3600, help="Maximum sampled chars per document")
    args = parser.parse_args()

    try:
        process_documents(
            client_dir=args.client_dir,
            execute=args.execute,
            model=args.model,
            resume=args.resume,
            force=args.force,
            sample_chars=args.sample_chars,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
