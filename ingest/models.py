from __future__ import annotations

import dataclasses
import json
from typing import Any, Optional


@dataclasses.dataclass
class Table:
    headers: list[str]
    rows: list[list[str]]
    source_file: str = ""
    nearest_heading: str = ""


@dataclasses.dataclass
class Section:
    heading: str
    level: int
    paragraphs: list[str]
    tables: list[Table]
    page_number: Optional[int] = None
    needs_llm_segmentation: bool = False


@dataclasses.dataclass
class ParsedDoc:
    source_file: str
    file_type: str
    total_pages: Optional[int]
    sections: list[Section]
    tables: list[Table]
    has_native_toc: bool = False
    parser_backend: str = "builtin"


class EnhancedEncoder(json.JSONEncoder):
    def default(self, o):
        if dataclasses.is_dataclass(o):
            return dataclasses.asdict(o)
        return super().default(o)


def to_json(obj: Any, **kwargs) -> str:
    return json.dumps(obj, cls=EnhancedEncoder, ensure_ascii=False, **kwargs)
