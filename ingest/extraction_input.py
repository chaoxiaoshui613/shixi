"""Select the parsed section file used by downstream extraction stages."""

from __future__ import annotations

from pathlib import Path


RAW_SECTIONS_FILENAME = "text_sections.json"
ROUTED_SECTIONS_FILENAME = "routed_text_sections.json"


def raw_sections_path(client_dir: str | Path) -> Path:
    return Path(client_dir) / "knowledge" / "chunks" / RAW_SECTIONS_FILENAME


def routed_sections_path(client_dir: str | Path) -> Path:
    return Path(client_dir) / "knowledge" / "chunks" / ROUTED_SECTIONS_FILENAME


def extraction_sections_path(client_dir: str | Path) -> Path:
    """Prefer document-routing output, falling back to the parsed source sections."""
    routed = routed_sections_path(client_dir)
    return routed if routed.exists() else raw_sections_path(client_dir)
