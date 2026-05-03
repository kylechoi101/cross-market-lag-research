from pathlib import Path

import pandas as pd

from time_lag_strategy.alerts.telegram import PaperAlert, format_paper_alert, send_telegram_message
from time_lag_strategy.storage.duckdb_store import MarketDataStore


def test_duckdb_store_round_trips_core_tables(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    frame = pd.DataFrame(
        {
            "event_date": [pd.Timestamp("2026-01-05").date()],
            "proxy_symbol": ["EWY"],
            "score": [0.9],
        }
    )

    store.write_table("events_1550_et", frame)
    out = store.read_table("events_1550_et")

    assert out["proxy_symbol"].tolist() == ["EWY"]
    assert out["score"].tolist() == [0.9]
    assert (tmp_path / "parquet" / "events_1550_et.parquet").exists()


def test_telegram_dry_run_formats_paper_alert_without_network():
    alert = PaperAlert(
        action="BUY",
        proxy_symbol="EWY",
        score=0.8,
        expected_net_return=0.012,
        confidence=0.74,
        liquidity_status="PASS",
        target_fraction=0.03,
        target_notional=3000.0,
        shares=60,
        reason="A_t -> T_t+1 edge passed validation gates",
    )

    message = format_paper_alert(alert)
    result = send_telegram_message(
        token="unused",
        chat_id="unused",
        text=message,
        dry_run=True,
    )

    assert "PAPER BUY EWY" in message
    assert "Expected net edge: 1.20%" in message
    assert result.sent is False
    assert result.dry_run is True
    assert result.text == message
