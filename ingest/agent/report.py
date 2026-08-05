from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Any


class AgentReporter:
    def __init__(self, client_dir: Path):
        self.root = client_dir / "knowledge" / ".agent"
        self.root.mkdir(parents=True, exist_ok=True)
        self.run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.events: list[dict[str, Any]] = []

    def add(self, event: str, **data: Any) -> None:
        item = {
            "at": datetime.now().isoformat(timespec="seconds"),
            "event": event,
            **data,
        }
        self.events.append(item)
        self.write()

    def write(self) -> Path:
        path = self.root / f"run_{self.run_id}.json"
        serializable = []
        for item in self.events:
            clean = {}
            for key, value in item.items():
                clean[key] = asdict(value) if hasattr(value, "__dataclass_fields__") else value
            serializable.append(clean)
        path.write_text(json.dumps(serializable, ensure_ascii=False, indent=2), encoding="utf-8")
        return path
