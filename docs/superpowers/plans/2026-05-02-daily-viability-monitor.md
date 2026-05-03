# Daily Viability Monitor Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a daily-updating monitor that pools data, validates coupling, detects viable buy signals, and stays silent unless every viability gate passes.

**Architecture:** Extend the existing DuckDB/Parquet store with append/upsert writes and new state tables. Add a focused monitor module that persists coupling artifacts, evaluates latest proxy decisions, suppresses duplicate alerts for active paper trades, and sends Telegram only for actionable BUY decisions.

**Tech Stack:** Python 3.11+, pandas, DuckDB, pytest, existing `time_lag_strategy` pipeline modules.

---

## File Structure

- Modify `src/time_lag_strategy/storage/duckdb_store.py`: add state tables and append/upsert helper.
- Create `src/time_lag_strategy/pipeline/monitor.py`: daily monitor data classes, artifact persistence, viability gate, quiet alert runner.
- Modify `src/time_lag_strategy/cli/lag_pipeline.py`: add `monitor` command.
- Modify `src/time_lag_strategy/pipeline/orchestrator.py`: use append/upsert for collection helpers where possible.
- Create `tests/test_store_upsert.py`: store pooling tests.
- Create `tests/test_daily_monitor.py`: viability, persistence, and duplicate alert tests.

## Task 1: Persistent Data Pooling

**Files:**
- Modify: `src/time_lag_strategy/storage/duckdb_store.py`
- Test: `tests/test_store_upsert.py`

- [ ] **Step 1: Write failing append/upsert tests**

```python
from pathlib import Path

import pandas as pd

from time_lag_strategy.storage.duckdb_store import MarketDataStore


def test_upsert_table_deduplicates_by_key_and_keeps_newer_values(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    first = pd.DataFrame([
        {"session_date": "2026-01-02", "symbol": "AAPL", "close": 100.0},
        {"session_date": "2026-01-03", "symbol": "AAPL", "close": 101.0},
    ])
    second = pd.DataFrame([
        {"session_date": "2026-01-03", "symbol": "AAPL", "close": 102.0},
        {"session_date": "2026-01-04", "symbol": "AAPL", "close": 103.0},
    ])

    store.upsert_table("daily_prices", first, key_columns=["symbol", "session_date"])
    store.upsert_table("daily_prices", second, key_columns=["symbol", "session_date"])

    out = store.read_table("daily_prices").sort_values("session_date")
    assert out["close"].tolist() == [100.0, 102.0, 103.0]
```

- [ ] **Step 2: Run red test**

Run: `rtk .venv/bin/python -m pytest tests/test_store_upsert.py -q`

Expected: fail because `MarketDataStore.upsert_table` does not exist.

- [ ] **Step 3: Implement `upsert_table`**

Add method:

```python
def upsert_table(self, table_name: str, frame: pd.DataFrame, *, key_columns: list[str]) -> Path:
    self._validate_table_name(table_name)
    if not key_columns:
        raise ValueError("key_columns cannot be empty")
    missing = set(key_columns) - set(frame.columns)
    if missing:
        raise ValueError(f"upsert frame missing key columns: {sorted(missing)}")
    existing = self.read_table(table_name) if self.table_exists(table_name) else pd.DataFrame()
    combined = pd.concat([existing, frame], ignore_index=True)
    combined = combined.drop_duplicates(subset=key_columns, keep="last")
    return self.write_table(table_name, combined)
```

- [ ] **Step 4: Run green test**

Run: `rtk .venv/bin/python -m pytest tests/test_store_upsert.py -q`

Expected: pass.

## Task 2: Monitor State Tables and Viability Gate

**Files:**
- Modify: `src/time_lag_strategy/storage/duckdb_store.py`
- Create: `src/time_lag_strategy/pipeline/monitor.py`
- Test: `tests/test_daily_monitor.py`

- [ ] **Step 1: Write failing viability tests**

```python
import pandas as pd

from time_lag_strategy.pipeline.monitor import (
    ActiveTrade,
    CouplingArtifact,
    SignalCandidate,
    evaluate_viability,
)


def _candidate(**overrides):
    base = {
        "proxy_symbol": "EWY",
        "market": "Korea",
        "signal_name": "mean_us_indices",
        "score": 0.02,
        "entry_threshold": 0.005,
        "expected_net_return": 0.01,
        "liquidity_ok": True,
        "model_health_ok": True,
        "shares": 10,
        "as_of": pd.Timestamp("2026-05-01").date(),
    }
    base.update(overrides)
    return SignalCandidate(**base)


def test_evaluate_viability_rejects_uncoupled_candidate():
    decision = evaluate_viability(
        _candidate(),
        coupling=CouplingArtifact("EWY", "Korea", False, 1.0, 1.0, 1.0, 30, "2026-05-01"),
        active_trade=None,
    )
    assert decision.action == "NO_TRADE"
    assert decision.reason == "coupling_not_promoted"


def test_evaluate_viability_accepts_candidate_when_all_gates_pass():
    decision = evaluate_viability(
        _candidate(),
        coupling=CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=None,
    )
    assert decision.action == "BUY"
    assert decision.reason == "viable_trade"


def test_evaluate_viability_suppresses_duplicate_active_trade():
    decision = evaluate_viability(
        _candidate(),
        coupling=CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=ActiveTrade("EWY", "2026-04-30", "BUY", 51.0, 10),
    )
    assert decision.action == "NO_TRADE"
    assert decision.reason == "active_trade_exists"
```

- [ ] **Step 2: Run red test**

Run: `rtk .venv/bin/python -m pytest tests/test_daily_monitor.py -q`

Expected: fail because `pipeline.monitor` does not exist.

- [ ] **Step 3: Implement data classes and gate**

Create `monitor.py` with `CouplingArtifact`, `SignalCandidate`, `ActiveTrade`, `TradeDecision`, and `evaluate_viability`.

- [ ] **Step 4: Run green test**

Run: `rtk .venv/bin/python -m pytest tests/test_daily_monitor.py -q`

Expected: pass.

## Task 3: Persist Coupling Artifacts

**Files:**
- Modify: `src/time_lag_strategy/storage/duckdb_store.py`
- Modify: `src/time_lag_strategy/pipeline/monitor.py`
- Test: `tests/test_daily_monitor.py`

- [ ] **Step 1: Add state table names**

Add to `CORE_TABLES`: `promoted_pairs`, `daily_signal_decisions`, `active_paper_trades`.

- [ ] **Step 2: Write persistence test**

Test that a list of `CouplingArtifact` rows writes to `promoted_pairs` with upsert key `proxy_symbol`.

- [ ] **Step 3: Implement `persist_coupling_artifacts(store, artifacts)`**

Convert artifacts to a DataFrame and call `store.upsert_table("promoted_pairs", frame, key_columns=["proxy_symbol"])`.

- [ ] **Step 4: Run tests**

Run: `rtk .venv/bin/python -m pytest tests/test_daily_monitor.py tests/test_store_upsert.py -q`

Expected: pass.

## Task 4: Quiet Daily Monitor Runner

**Files:**
- Modify: `src/time_lag_strategy/pipeline/monitor.py`
- Modify: `src/time_lag_strategy/cli/lag_pipeline.py`
- Test: `tests/test_daily_monitor.py`

- [ ] **Step 1: Write quiet-mode test**

Create a test that passes one `BUY` decision and one `NO_TRADE` decision to `send_viable_alerts`, asserting the sender is called once.

- [ ] **Step 2: Implement `send_viable_alerts`**

Only call the sender for `decision.action == "BUY"`.

- [ ] **Step 3: Add CLI command**

Add `lag-pipeline monitor --universe ... --settings ... --skip-collect`, calling the monitor runner.

- [ ] **Step 4: Run focused tests**

Run: `rtk .venv/bin/python -m pytest tests/test_daily_monitor.py -q`

Expected: pass.

## Task 5: Full Verification

**Files:**
- All touched files.

- [ ] **Step 1: Run full suite**

Run: `rtk .venv/bin/python -m pytest`

Expected: all tests pass.

- [ ] **Step 2: Run CLI help smoke**

Run: `rtk .venv/bin/lag-pipeline monitor --help`

Expected: help text includes monitor options.

## Self-Review

- Spec coverage: data pooling is Task 1; viability gate is Task 2; coupling artifacts are Task 3; quiet alerting and CLI are Task 4; verification is Task 5.
- Placeholder scan: no TBD/TODO/fill-in placeholders remain.
- Type consistency: all task names use `CouplingArtifact`, `SignalCandidate`, `ActiveTrade`, and `TradeDecision` consistently.
- Repository caveat: this workspace is not a git repository, so commit steps are intentionally omitted.
