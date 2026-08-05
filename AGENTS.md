# doc2geo Agent Workflow

Use Chinese for user-facing summaries.

## Goal

Make the current `python -m ingest.pipeline` run complete successfully with the smallest safe change.

## Pipeline Context

The pipeline is fixed and ordered. Repairs must preserve the contract of the failed step and all downstream steps.

1. `ingest`: parse `clients/{client}/raw_docs` into `knowledge/chunks/text_sections.json`, `knowledge/chunks/parameters.json`, `knowledge/document_outline.json`, and `knowledge/ingest_summary.json`. MinerU may be used for PDF/PPT/DOC/Excel extraction. Its output must be adapted to the original section/table JSON schema.
2. `validate`: check parsed sections, paragraphs, pages, and tables are usable before LLM extraction.
3. `terms`: extract `term_glossary.json`; these terms are the main knowledge graph entity pool.
4. `facts`: extract factual triples from source material and add supported source/target entities when needed.
5. `relations`: extract concept relations and merge them into `knowledge_graph.json`.
6. `gaps`: analyze semantic and structural graph gaps and write `knowledge_gaps.json`.
7. `fill_gaps`: use the gap-fill model to generate candidate observations and edges in `knowledge_graph_enhanced.json`.
8. `audit_relations`: audit AI-generated gap-fill edges and mark `audit_verdict` as `pass`, `reject`, or `pending`.
9. `repair_relations`: generate constrained repair candidates for rejected AI edges.
10. `audit_repairs`: final-audit repair candidates. Only passed repair edges are eligible for export.
11. `merge_export`: export `entities.csv` and `edges.csv`; `reject` and `pending` edges must not be exported.
12. `neo4j_import`: import only the current `client_id` graph into Neo4j without deleting other clients.
13. `rag`: build the current client's Milvus collection from `text_sections.json`.

Do not make a failed step "pass" by writing empty outputs, swallowing exceptions broadly, or changing schemas in a way that breaks downstream KG, Neo4j, or RAG stages.

## Required Workflow

1. Run or inspect the failing pipeline command.
2. Read `clients/{client}/knowledge/.pipeline_state.json` to identify the failed step.
3. Read `clients/{client}/knowledge/.pipeline_logs/{failed_step}.log`.
4. Classify the failure:
   - transient network/model/service failure: do not edit code; retry is appropriate.
   - configuration or dependency failure: stop and report the missing item.
   - source file issue: only remove or ignore `~$` Office temporary files.
   - code compatibility bug: make the smallest relevant code change.
5. If code changes are made, run `python -m py_compile` on changed Python files.
6. Verify with `python -m ingest.pipeline --from-step {failed_step} --force`.
7. Stop after the same step fails repeatedly; report the root cause and logs.

## Hard Bans

- Do not edit `.env` secrets, API keys, or passwords.
- Do not delete `clients/*/raw_docs` files, except `~$` Office temporary files.
- Do not clear all Neo4j data.
- Do not drop Milvus collections unless explicitly requested by the user.
- Do not reinstall Torch, CUDA, Docker, or system packages.
- Do not run `git reset`, `git checkout`, or destructive cleanup commands.
- Do not make broad refactors unrelated to the failed step.

## Preferred Fix Style

- Prefer deterministic retry for HTTP 429/500, timeout, connection reset, MinerU API temporary failure, Milvus/Neo4j transient connection failure.
- Prefer small parser/adapter compatibility fixes for new document or API response formats.
- Preserve customer isolation by `client_id`.
- Keep generated knowledge artifacts backed up before modifying them.
