from __future__ import annotations

import argparse
import shlex
import sys
from pathlib import Path

from ingest.pipeline import env_bool, env_value, load_dotenv

from .models import AgentConfig
from .supervisor import PipelineSupervisor


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="doc2geo pipeline supervisor agent")
    parser.add_argument("--env-file", default=".env")
    parser.add_argument("--client-dir", default=None)
    parser.add_argument("--mode", choices=["observe", "safe", "auto"], default=None)
    parser.add_argument("--max-rounds", type=int, default=None)
    parser.add_argument("--retry-delay", type=int, default=None)
    parser.add_argument("--repair-backend", choices=["claude", "pi"], default=None)
    parser.add_argument("--allow-claude", action="store_true")
    parser.add_argument("--allow-pi", action="store_true", help="Allow Pi Agent to repair uncertain/code failures")
    parser.add_argument("--pi-command", default=None, help="Pi Agent executable, default: pi")
    parser.add_argument("--pi-args", default=None, help='Arguments before the prompt, default: "-p"')
    parser.add_argument("--allow-reset-repairs", action="store_true")
    parser.add_argument("--use-llm-diagnosis", action="store_true", help="Use project LLM as a second-opinion diagnoser")
    parser.add_argument("--llm-diagnosis-always", action="store_true", help="Call LLM diagnosis even for high-confidence rule matches")
    parser.add_argument("pipeline_args", nargs=argparse.REMAINDER, help="extra args passed to ingest.pipeline after --")
    args = parser.parse_args()

    env_file = Path(args.env_file).resolve()
    load_dotenv(env_file)

    client_dir = args.client_dir or env_value("DOC2GEO_CLIENT_DIR")
    if not client_dir:
        raise SystemExit("missing client dir: set DOC2GEO_CLIENT_DIR or pass --client-dir")

    pipeline_args = args.pipeline_args
    if pipeline_args and pipeline_args[0] == "--":
        pipeline_args = pipeline_args[1:]

    config = AgentConfig(
        env_file=env_file,
        client_dir=Path(client_dir).resolve(),
        mode=args.mode or env_value("DOC2GEO_AGENT_MODE", "safe"),
        max_rounds=args.max_rounds if args.max_rounds is not None else int(env_value("DOC2GEO_AGENT_MAX_ROUNDS", "3")),
        retry_delay_s=args.retry_delay if args.retry_delay is not None else int(env_value("DOC2GEO_AGENT_RETRY_DELAY", "30")),
        repair_backend=(args.repair_backend or env_value("DOC2GEO_AGENT_REPAIR_BACKEND", "pi")).lower(),
        allow_claude=args.allow_claude or env_bool("DOC2GEO_AGENT_ALLOW_CLAUDE"),
        allow_pi=args.allow_pi or env_bool("DOC2GEO_AGENT_ALLOW_PI"),
        pi_command=args.pi_command or env_value("DOC2GEO_AGENT_PI_COMMAND", "pi"),
        pi_args=shlex.split(args.pi_args or env_value("DOC2GEO_AGENT_PI_ARGS", "-p")),
        allow_reset_repairs=args.allow_reset_repairs or env_bool("DOC2GEO_AGENT_ALLOW_RESET_REPAIRS"),
        use_llm_diagnosis=args.use_llm_diagnosis or env_bool("DOC2GEO_AGENT_USE_LLM_DIAGNOSIS", False),
        llm_diagnosis_always=args.llm_diagnosis_always or env_bool("DOC2GEO_AGENT_LLM_DIAGNOSIS_ALWAYS"),
        pipeline_args=pipeline_args,
    )
    raise SystemExit(PipelineSupervisor(config).run())


if __name__ == "__main__":
    main()
