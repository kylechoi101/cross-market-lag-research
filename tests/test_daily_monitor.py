from pathlib import Path

import pandas as pd

from time_lag_strategy.pipeline.monitor import (
    ActiveTrade,
    CouplingArtifact,
    SignalCandidate,
    evaluate_viability,
    load_active_trade,
    persist_active_trade,
    persist_coupling_artifacts,
    persist_trade_decisions,
    send_viable_alerts,
)
from time_lag_strategy.storage.duckdb_store import MarketDataStore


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


def test_persist_coupling_artifacts_upserts_by_proxy(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    persist_coupling_artifacts(
        store,
        [
            CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
            CouplingArtifact("EWT", "Taiwan", False, 1.0, 1.0, 1.0, 80, "2026-05-01"),
        ],
    )
    persist_coupling_artifacts(
        store,
        [
            CouplingArtifact("EWY", "Korea", False, 0.5, 0.6, 0.7, 81, "2026-05-02"),
        ],
    )

    out = store.read_table("promoted_pairs").sort_values("proxy_symbol")

    assert out["proxy_symbol"].tolist() == ["EWT", "EWY"]
    ewy = out[out["proxy_symbol"] == "EWY"].iloc[0]
    assert bool(ewy["promoted"]) is False
    assert ewy["as_of"] == "2026-05-02"


def test_send_viable_alerts_only_sends_buy_decisions():
    sent = []

    def sender(text: str):
        sent.append(text)
        return object()

    buy = evaluate_viability(
        _candidate(),
        coupling=CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=None,
    )
    no_trade = evaluate_viability(
        _candidate(proxy_symbol="EWT", market="Taiwan", score=0.001),
        coupling=CouplingArtifact("EWT", "Taiwan", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=None,
    )

    results = send_viable_alerts([buy, no_trade], sender=sender)

    assert len(results) == 1
    assert len(sent) == 1
    assert "BUY EWY" in sent[0]
    assert "EWT" not in sent[0]


def test_persist_trade_decisions_upserts_by_proxy_and_date(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    first = evaluate_viability(
        _candidate(),
        coupling=CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=None,
    )
    replacement = evaluate_viability(
        _candidate(expected_net_return=-0.01),
        coupling=CouplingArtifact("EWY", "Korea", True, 0.01, 0.02, 0.03, 80, "2026-05-01"),
        active_trade=None,
    )

    persist_trade_decisions(store, [first])
    persist_trade_decisions(store, [replacement])

    out = store.read_table("daily_signal_decisions")
    assert len(out) == 1
    assert out.iloc[0]["reason"] == "expected_net_return_non_positive"


def test_active_trade_persistence_round_trips_latest_trade(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    persist_active_trade(store, ActiveTrade("EWY", "2026-05-01", "BUY", 51.0, 10))
    persist_active_trade(store, ActiveTrade("EWY", "2026-05-02", "BUY", 52.0, 11))

    trade = load_active_trade(store, "EWY")

    assert trade == ActiveTrade("EWY", "2026-05-02", "BUY", 52.0, 11)
    assert load_active_trade(store, "EWT") is None
