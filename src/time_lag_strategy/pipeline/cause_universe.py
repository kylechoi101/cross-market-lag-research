"""Load optional A-side cause symbol universes."""

from __future__ import annotations

import tomllib
from pathlib import Path


def load_cause_symbols(path: str | Path) -> list[str]:
    """Load ordered unique cause symbols from a grouped TOML file."""
    raw = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    symbols: list[str] = []
    seen: set[str] = set()
    for group in raw.get("groups", []):
        for symbol in group.get("symbols", []):
            if symbol in seen:
                continue
            symbols.append(symbol)
            seen.add(symbol)
    return symbols
