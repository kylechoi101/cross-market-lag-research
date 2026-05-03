from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from time_lag_strategy.pipeline.calibration import (
    score_feature_model,
    select_feature_model_walk_forward,
    run_validation_suite,
)
from time_lag_strategy.pipeline.orchestrator import daily_pipeline, research_pipeline
from time_lag_strategy.pipeline.scanner import scan_couplings
from time_lag_strategy.storage.duckdb_store import MarketDataStore


def _settings_text(tmp_path: Path, *, dry_run: bool = True) -> str:
    return f"""
[storage]
database_path = "{tmp_path / 'lag.duckdb'}"
parquet_dir = "{tmp_path / 'parquet'}"

[data]
provider = "yfinance"
daily_provider = "none"
history_period = "60d"
intraday_interval = "5m"
prepost = false
guru_focus_api_key_env = "GURUFOCUS_API_KEY"
guru_focus_start_date = "2024-01-01"
guru_focus_end_date = ""
eodhd_api_key_env = "EODHD_API_KEY"
polygon_api_key_env = "POLYGON_API_KEY"
max_live_bar_age_minutes = 10

[validation]
walk_forward_splits = 3
test_size = 10
purge = 1
embargo = 0
fdr_alpha = 0.05

[costs]
base_cost_bps = 0
stress_bps = [0, 5]
spread_double = true
volume_haircut = 0.5

[sizing]
account_equity = 100000
k_fraction = 0.20
z_score = 1.0
max_account_risk_fraction = 0.005
max_etf_notional_fraction = 0.04
leveraged_etf_fraction_multiplier = 0.3333333333

[alerts]
channel = "telegram"
dry_run = {str(dry_run).lower()}
token_env = "TELEGRAM_BOT_TOKEN"
chat_id_env = "TELEGRAM_CHAT_ID"

[strategy]
signal_name = "mean_us_indices"
entry_threshold = 0.005
exit_threshold = 0.0
max_holding_events = 3
drawdown_stop_pct = 0.03
stop_loss_pct = 0.01
"""


def _universe_text() -> str:
    return """
[host]
market = "US"
timezone = "America/New_York"
event_time_et = "15:50"

[host.symbols]
indices = ["^IXIC", "^GSPC", "^DJI"]
volatility = []
index_etfs = ["QQQ", "SPY", "DIA"]
sectors = []

[[markets]]
name = "Korea"
timezone = "Asia/Seoul"
foreign_symbol = "^KS11"
proxies = ["KORU"]
leveraged_proxies = ["KORU"]
fx_proxy = ""
"""


def _write_configs(tmp_path: Path) -> tuple[Path, Path]:
    settings = tmp_path / "settings.toml"
    universe = tmp_path / "universe.toml"
    settings.write_text(_settings_text(tmp_path), encoding="utf-8")
    universe.write_text(_universe_text(), encoding="utf-8")
    return universe, settings


def _daily_research_artifacts(tmp_path: Path, *, promoted: bool = True) -> None:
    research_dir = tmp_path / "research"
    research_dir.mkdir(exist_ok=True)
    (research_dir / "research_results.json").write_text(
        f"""
{{
  "signal": {{"KORU": {{"selected_signal": "controlled_linear_features"}}}},
  "feature_model": {{
    "KORU": {{
      "selected_features": ["QQQ_intraday_return_to_event"],
      "coefficients": {{"QQQ_intraday_return_to_event": 1.0}},
      "intercept": 0.0,
      "score_column": "controlled_linear_score"
    }}
  }},
  "coupling": {{
    "KORU": {{
      "market": "Korea",
      "coupled": true,
      "granger_p": 0.01,
      "ardl_p": 0.01,
      "dtw_p": 0.01
    }}
  }},
  "optimization": {{
    "KORU": {{
      "best_entry_threshold": 0.005,
      "best_exit_threshold": 0.0,
      "threshold_source": "purged_walk_forward"
    }}
  }},
  "validation": {{
    "KORU": {{"promoted": {str(promoted).lower()}, "failed_reasons": []}}
  }},
  "promotion": {{
    "KORU": {{"promoted": {str(promoted).lower()}, "failed_reasons": []}}
  }}
}}
""",
        encoding="utf-8",
    )


def test_scanner_requires_granger_ardl_dtw_for_coupling(monkeypatch):
    n = 80
    dates = pd.bdate_range("2026-01-02", periods=n).date
    cause = np.linspace(-0.02, 0.02, n)
    target = cause * 0.8
    features = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "us_basket_intraday_return_to_event": cause,
        }
    )
    labels_t = pd.DataFrame(
        {"event_date": dates, "proxy_symbol": "KORU", "return_t_t_plus_1": target}
    )
    labels_b = pd.DataFrame(
        {"event_date": dates, "proxy_symbol": "KORU", "return_b_t_plus_1": target}
    )

    class Granger:
        best_p_value = 0.50
        best_lag = 1

    class Ardl:
        p_values = {"cause_lag_1": 0.50}
        coefficients = {"cause_lag_1": 0.1}

    class Dtw:
        p_value = 0.50

    monkeypatch.setattr("time_lag_strategy.pipeline.scanner.run_granger", lambda *a, **k: Granger())
    monkeypatch.setattr("time_lag_strategy.pipeline.scanner.run_ardl", lambda *a, **k: Ardl())
    monkeypatch.setattr("time_lag_strategy.pipeline.scanner.dtw_lead_lag_test", lambda *a, **k: Dtw())

    report = scan_couplings(
        features,
        labels_t,
        us_signal_col="us_basket_intraday_return_to_event",
        proxy_symbols=["KORU"],
        foreign_market_by_proxy={"KORU": "Korea"},
        labels_b=labels_b,
        dtw_permutations=5,
        min_samples=30,
    )

    pair = report.pairs[0]
    assert not pair.coupled
    assert "granger_not_significant" in pair.rejection_reasons
    assert "ardl_not_significant" in pair.rejection_reasons
    assert "dtw_not_significant" in pair.rejection_reasons


def test_validation_unavailable_diagnostics_are_promotion_failures():
    report = run_validation_suite(
        selected_signal="controlled_linear_features",
        selected_returns=pd.Series([0.01, 0.02]),
        strategy_returns=pd.DataFrame({"only": [0.01, 0.02]}),
        cost_stress=pd.DataFrame(),
        fold_ic=[],
        trials=1,
    )

    assert not report.promoted
    assert "dsr_unavailable" in report.failed_reasons
    assert "pbo_unavailable" in report.failed_reasons
    assert "white_reality_unavailable" in report.failed_reasons
    assert "holdout_unavailable" in report.failed_reasons
    # paper_decay_ok=None is a soft gate — it does NOT produce a failure.
    # Only paper_decay_ok=False would append "paper_decay_failed".
    assert "paper_decay_unavailable" not in report.failed_reasons


def test_controlled_feature_model_selects_features_and_scores_rows():
    n = 90
    dates = pd.bdate_range("2026-01-02", periods=n).date
    driver = np.linspace(-0.03, 0.03, n)
    features = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "QQQ_intraday_return_to_event": driver,
            "SPY_intraday_return_to_event": driver * 0.8,
            "noise_event_volume": np.arange(n) % 7,
        }
    )
    labels = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "return_t_t_plus_1": driver * 0.7,
        }
    )

    report = select_feature_model_walk_forward(
        features,
        labels,
        n_splits=3,
        test_size=10,
        purge=1,
        max_features=2,
    )
    scores = score_feature_model(features.tail(3), report)

    assert report.selected_features
    assert report.selected_signal == "controlled_linear_features"
    assert "QQQ_intraday_return_to_event" in report.selected_features
    assert scores.iloc[-1] > scores.iloc[0]


def test_daily_pipeline_blocks_stale_features_before_buy(tmp_path: Path, monkeypatch):
    universe, settings = _write_configs(tmp_path)
    _daily_research_artifacts(tmp_path, promoted=True)
    features = pd.DataFrame(
        {
            "event_date": [date(2026, 5, 1)],
            "proxy_symbol": ["KORU"],
            "latest_feature_timestamp_utc": [pd.Timestamp("2026-05-01 19:50:00+00:00")],
            "QQQ_intraday_return_to_event": [0.02],
        }
    )
    labels = pd.DataFrame(
        {"event_date": [date(2026, 5, 1)], "proxy_symbol": ["KORU"], "return_t_t_plus_1": [0.01]}
    )
    bars = pd.DataFrame(
        {
            "timestamp": [pd.Timestamp("2026-05-01 19:50:00+00:00")],
            "symbol": ["KORU"],
            "open": [10.0],
            "high": [10.0],
            "low": [10.0],
            "close": [10.0],
            "volume": [1000.0],
        }
    )

    def fake_build_events(universe, settings, store):
        store.write_table("bars_raw", bars)
        store.write_table("features_a_t", features)
        store.write_table("labels_t_t_plus_1", labels)
        return features, pd.DataFrame(), labels

    monkeypatch.setattr("time_lag_strategy.pipeline.orchestrator._build_events", fake_build_events)

    messages = daily_pipeline(universe, settings, skip_collect=True)

    assert "NO TRADE" in messages[0]
    assert "stale_data" in messages[0]
    decisions = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet").read_table("daily_signal_decisions")
    assert decisions.iloc[0]["reason"] == "stale_data"


def test_daily_dry_run_buy_persists_active_paper_trade(tmp_path: Path, monkeypatch):
    universe, settings = _write_configs(tmp_path)
    _daily_research_artifacts(tmp_path, promoted=True)
    today = pd.Timestamp.now(tz="UTC")
    features = pd.DataFrame(
        {
            "event_date": [today.date()],
            "proxy_symbol": ["KORU"],
            "latest_feature_timestamp_utc": [today],
            "QQQ_intraday_return_to_event": [0.02],
        }
    )
    labels = pd.DataFrame(
        {"event_date": [today.date()], "proxy_symbol": ["KORU"], "return_t_t_plus_1": [0.01]}
    )
    bars = pd.DataFrame(
        {
            "timestamp": [today],
            "symbol": ["KORU"],
            "open": [10.0],
            "high": [10.0],
            "low": [10.0],
            "close": [10.0],
            "volume": [1000.0],
        }
    )

    def fake_build_events(universe, settings, store):
        store.write_table("bars_raw", bars)
        store.write_table("features_a_t", pd.concat([features] * 12, ignore_index=True))
        store.write_table("labels_t_t_plus_1", pd.concat([labels] * 12, ignore_index=True))
        return features, pd.DataFrame(), labels

    monkeypatch.setattr("time_lag_strategy.pipeline.orchestrator._build_events", fake_build_events)

    messages = daily_pipeline(universe, settings, skip_collect=True)

    assert "EXECUTION PLAN" in messages[0]
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    active = store.read_table("active_paper_trades")
    assert active.iloc[0]["proxy_symbol"] == "KORU"


def test_research_pipeline_uses_basket_and_feature_model_artifacts(tmp_path: Path, monkeypatch):
    universe, settings = _write_configs(tmp_path)
    n = 90
    dates = pd.bdate_range("2025-01-02", periods=n).date
    driver = np.linspace(-0.03, 0.03, n)
    features = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "QQQ_intraday_return_to_event": driver,
            "SPY_intraday_return_to_event": driver * 0.8,
            "DIA_intraday_return_to_event": driver * 0.7,
        }
    )
    labels_t = pd.DataFrame(
        {"event_date": dates, "proxy_symbol": "KORU", "return_t_t_plus_1": driver * 0.6}
    )
    labels_b = pd.DataFrame(
        {"event_date": dates, "proxy_symbol": "KORU", "return_b_t_plus_1": driver * 0.5}
    )
    bars = pd.DataFrame(
        {
            "timestamp": [pd.Timestamp("2026-01-01 20:50:00+00:00")],
            "symbol": ["KORU"],
            "open": [10.0],
            "high": [10.0],
            "low": [10.0],
            "close": [10.0],
            "volume": [1000.0],
        }
    )

    def fake_build_events(universe, settings, store):
        store.write_table("bars_raw", bars)
        return features, labels_b, labels_t

    monkeypatch.setattr("time_lag_strategy.pipeline.orchestrator._build_events", fake_build_events)

    result = research_pipeline(universe, settings, skip_collect=True)

    assert result["coupling"]["KORU"]["cause_column"] == "us_basket_intraday_return_to_event"
    assert result["signal"]["KORU"]["selected_signal"] == "controlled_linear_features"
    assert result["feature_model"]["KORU"]["selected_features"]
