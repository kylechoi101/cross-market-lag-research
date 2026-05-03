from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd


CORE_TABLES = {
    "bars_raw",
    "daily_prices",
    "bars_normalized",
    "foreign_sessions",
    "quotes_snapshot",
    "events_1550_et",
    "features_a_t",
    "labels_b_t_plus_1",
    "labels_t_t_plus_1",
    "leadlag_test_results",
    "volatility_model_results",
    "strategy_backtests",
    "paper_alerts",
    "promoted_pairs",
    "daily_signal_decisions",
    "active_paper_trades",
    "provider_freshness",
    "symbol_metadata",
    "raw_provider_rows",
    "calibration_reports",
}


class MarketDataStore:
    def __init__(self, database_path: str | Path, parquet_dir: str | Path):
        self.database_path = Path(database_path)
        self.parquet_dir = Path(parquet_dir)
        self.parquet_dir.mkdir(parents=True, exist_ok=True)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

    def write_table(self, table_name: str, frame: pd.DataFrame) -> Path:
        self._validate_table_name(table_name)
        parquet_path = self.parquet_dir / f"{table_name}.parquet"
        frame.to_parquet(parquet_path, index=False)
        with duckdb.connect(str(self.database_path)) as con:
            con.register("frame_to_write", frame)
            con.execute(
                f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM frame_to_write"
            )
        return parquet_path

    def upsert_table(
        self,
        table_name: str,
        frame: pd.DataFrame,
        *,
        key_columns: list[str],
    ) -> Path:
        self._validate_table_name(table_name)
        if not key_columns:
            raise ValueError("key_columns cannot be empty")
        missing = set(key_columns) - set(frame.columns)
        if missing:
            raise ValueError(f"upsert frame missing key columns: {sorted(missing)}")

        existing = (
            self.read_table(table_name) if self.table_exists(table_name) else pd.DataFrame()
        )
        combined = pd.concat([existing, frame], ignore_index=True)
        combined = self._normalize_upsert_key_types(combined, key_columns)
        combined = combined.drop_duplicates(subset=key_columns, keep="last")
        return self.write_table(table_name, combined)

    def read_table(self, table_name: str) -> pd.DataFrame:
        self._validate_table_name(table_name)
        with duckdb.connect(str(self.database_path)) as con:
            return con.execute(f"SELECT * FROM {table_name}").fetchdf()

    def table_exists(self, table_name: str) -> bool:
        self._validate_table_name(table_name)
        with duckdb.connect(str(self.database_path)) as con:
            found = con.execute(
                "SELECT COUNT(*) FROM information_schema.tables WHERE table_name = ?",
                [table_name],
            ).fetchone()[0]
        return bool(found)

    @staticmethod
    def _validate_table_name(table_name: str) -> None:
        if table_name not in CORE_TABLES:
            raise ValueError(f"unsupported core table: {table_name}")

    @staticmethod
    def _normalize_upsert_key_types(
        frame: pd.DataFrame,
        key_columns: list[str],
    ) -> pd.DataFrame:
        out = frame.copy()
        if "session_date" not in key_columns or "session_date" not in out.columns:
            return out
        converted = pd.to_datetime(out["session_date"], errors="coerce")
        original_non_null = out["session_date"].notna()
        if converted.notna().sum() == original_non_null.sum():
            out["session_date"] = converted.dt.normalize()
        return out
