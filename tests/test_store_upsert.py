from pathlib import Path

import pandas as pd

from time_lag_strategy.storage.duckdb_store import MarketDataStore


def test_upsert_table_deduplicates_by_key_and_keeps_newer_values(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    first = pd.DataFrame(
        [
            {"session_date": "2026-01-02", "symbol": "AAPL", "close": 100.0},
            {"session_date": "2026-01-03", "symbol": "AAPL", "close": 101.0},
        ]
    )
    second = pd.DataFrame(
        [
            {"session_date": "2026-01-03", "symbol": "AAPL", "close": 102.0},
            {"session_date": "2026-01-04", "symbol": "AAPL", "close": 103.0},
        ]
    )

    store.upsert_table("daily_prices", first, key_columns=["symbol", "session_date"])
    store.upsert_table("daily_prices", second, key_columns=["symbol", "session_date"])

    out = store.read_table("daily_prices").sort_values("session_date")
    assert out["close"].tolist() == [100.0, 102.0, 103.0]
