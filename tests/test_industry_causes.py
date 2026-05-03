from pathlib import Path

import pandas as pd

from time_lag_strategy.pipeline.cause_universe import load_cause_symbols


def test_load_cause_symbols_preserves_group_order_and_deduplicates(tmp_path: Path):
    path = tmp_path / "causes.toml"
    path.write_text(
        """
[[groups]]
name = "Semiconductors"
symbols = ["SMH", "SOXX"]

[[groups]]
name = "Duplicate"
symbols = ["SMH", "PBJ"]
""",
        encoding="utf-8",
    )

    assert load_cause_symbols(path) == ["SMH", "SOXX", "PBJ"]


def test_industry_cause_config_contains_core_symbols():
    symbols = load_cause_symbols("config/us_industry_causes.toml")

    assert "SMH" in symbols
    assert "SOXX" in symbols
    assert "CARZ" in symbols
    assert "PBJ" in symbols
    assert "XLF" in symbols
    assert len(symbols) == len(set(symbols))
