from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from time_lag_strategy.data.eodhd_provider import (
    EODHDPriceRequest,
    EODHDProvider,
    eodhd_prices_to_foreign_sessions,
)
from time_lag_strategy.data.provider_contracts import (
    ProviderCapabilities,
    ProviderFreshness,
    FreshnessError,
    require_freshness,
)
from time_lag_strategy.data.polygon_provider import PolygonBarsRequest, PolygonProvider
from time_lag_strategy.pipeline.calibration import (
    build_signal_performance_matrix,
    optimize_threshold_walk_forward,
    run_validation_suite,
    select_signal_family_walk_forward,
)
from time_lag_strategy.pipeline.orchestrator import daily_pipeline, research_pipeline
from time_lag_strategy.pipeline.monitor import TradeDecision, persist_trade_decisions
from time_lag_strategy.pipeline.scanner import scan_couplings
from time_lag_strategy.storage.duckdb_store import MarketDataStore


def test_provider_capabilities_and_freshness_reject_stale_live_data():
    capabilities = ProviderCapabilities(
        provider_name="polygon",
        daily=True,
        intraday=True,
        realtime=True,
        calendar=False,
        adjusted_prices=True,
        timezone="America/New_York",
    )
    assert capabilities.can_support_live_event_alerts

    checked_at = datetime(2026, 5, 1, 19, 55, tzinfo=timezone.utc)
    fresh = ProviderFreshness(
        provider_name="polygon",
        dataset="bars_raw",
        latest_timestamp_utc=checked_at - timedelta(minutes=3),
        checked_at_utc=checked_at,
        max_age_minutes=10,
        row_count=12,
    )
    require_freshness(fresh)

    stale = ProviderFreshness(
        provider_name="polygon",
        dataset="bars_raw",
        latest_timestamp_utc=checked_at - timedelta(minutes=30),
        checked_at_utc=checked_at,
        max_age_minutes=10,
        row_count=12,
    )
    with pytest.raises(FreshnessError, match="stale"):
        require_freshness(stale)


def test_eodhd_provider_normalizes_prices_and_foreign_sessions():
    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return [
                {
                    "date": "2026-01-05",
                    "open": "1000",
                    "high": "1020",
                    "low": "990",
                    "close": "1015",
                    "volume": "12345",
                }
            ]

    class FakeSession:
        def get(self, url, *, params, timeout):
            assert "000660.KO" in url
            assert params["api_token"] == "token"
            assert params["fmt"] == "json"
            assert params["from"] == "2026-01-01"
            assert timeout == 30
            return FakeResponse()

    provider = EODHDProvider(api_key="token", session=FakeSession())
    prices = provider.download_daily_prices(
        EODHDPriceRequest(symbols=["000660.KO"], start_date="2026-01-01")
    )

    assert prices.to_dict("records") == [
        {
            "session_date": date(2026, 1, 5),
            "symbol": "000660.KO",
            "open": 1000.0,
            "high": 1020.0,
            "low": 990.0,
            "close": 1015.0,
            "volume": 12345.0,
            "provider": "eodhd",
            "adjusted": True,
        }
    ]

    sessions = eodhd_prices_to_foreign_sessions(
        prices, market_by_symbol={"000660.KO": "Korea"}
    )
    assert sessions[["session_date", "market", "symbol", "open", "close"]].to_dict(
        "records"
    ) == [
        {
            "session_date": date(2026, 1, 5),
            "market": "Korea",
            "symbol": "000660.KO",
            "open": 1000.0,
            "close": 1015.0,
        }
    ]


def test_polygon_provider_normalizes_aggregate_bars():
    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {
                "results": [
                    {
                        "t": 1_767_288_600_000,
                        "o": 100.0,
                        "h": 101.0,
                        "l": 99.0,
                        "c": 100.5,
                        "v": 1234,
                    }
                ]
            }

    class FakeSession:
        def get(self, url, *, params, timeout):
            assert "ticker/QQQ/range/5/minute" in url
            assert params["apiKey"] == "polygon-key"
            assert params["adjusted"] == "true"
            assert params["sort"] == "asc"
            assert timeout == 30
            return FakeResponse()

    provider = PolygonProvider(api_key="polygon-key", session=FakeSession())
    bars = provider.download_aggregate_bars(
        PolygonBarsRequest(
            symbols=["QQQ"],
            start_date="2026-01-01",
            end_date="2026-01-02",
            multiplier=5,
            timespan="minute",
        )
    )

    assert bars.to_dict("records") == [
        {
            "timestamp": pd.Timestamp("2026-01-01 17:30:00+0000", tz="UTC"),
            "symbol": "QQQ",
            "open": 100.0,
            "high": 101.0,
            "low": 99.0,
            "close": 100.5,
            "volume": 1234.0,
            "provider": "polygon",
            "adjusted": True,
        }
    ]


def _coupled_fixture(n: int = 120, seed: int = 11):
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2025-01-02", periods=n).date
    cause = rng.normal(0.002, 0.012, size=n)
    target_t = 0.65 * cause + rng.normal(0.0, 0.003, size=n)
    target_b = 0.45 * cause + rng.normal(0.0, 0.003, size=n)
    features = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "QQQ_intraday_return_to_event": cause,
            "SPY_intraday_return_to_event": cause * 0.8,
            "DIA_intraday_return_to_event": cause * 0.6,
        }
    )
    labels_t = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "return_t_t_plus_1": target_t,
        }
    )
    labels_b = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": "KORU",
            "return_b_t_plus_1": target_b,
        }
    )
    return features, labels_t, labels_b


def test_coupling_report_includes_economic_tradable_beta_ic_and_rejection_notes():
    features, labels_t, labels_b = _coupled_fixture()

    report = scan_couplings(
        features,
        labels_t,
        us_signal_col="QQQ_intraday_return_to_event",
        proxy_symbols=["KORU"],
        foreign_market_by_proxy={"KORU": "Korea"},
        labels_b=labels_b,
        dtw_permutations=25,
        min_samples=30,
    )

    pair = report.pairs[0]
    assert pair.sample_count == 120
    assert pair.a_to_t_beta > 0
    assert pair.a_to_b_beta > 0
    assert pair.a_to_t_ic > 0.5
    assert pair.a_to_b_ic > 0.5
    assert pair.a_to_t_stable_positive
    assert pair.a_to_b_stable_positive
    assert not pair.coupled
    assert "granger_not_significant" in pair.rejection_reasons


def test_signal_selection_reports_selected_family_and_performance_matrix():
    features, labels_t, _ = _coupled_fixture(n=90)
    features = features.assign(vix_intraday_change=0.01)

    report = select_signal_family_walk_forward(
        features,
        labels_t,
        candidate_signals=["mean_us_indices", "nasdaq_only", "prior_b_adjusted_basket"],
        n_splits=3,
        test_size=10,
        purge=1,
    )
    matrix = build_signal_performance_matrix(
        features,
        labels_t,
        candidate_signals=["mean_us_indices", "nasdaq_only"],
    )

    assert report.selected_signal in {"mean_us_indices", "nasdaq_only"}
    assert report.candidate_count == 3
    assert report.fold_count == 3
    assert report.score_quantiles["q50"] != 0
    assert set(matrix.columns) == {"mean_us_indices", "nasdaq_only"}


def test_threshold_optimization_uses_training_folds_not_full_sample():
    dates = pd.bdate_range("2026-01-02", periods=60).date
    events = pd.DataFrame(
        {
            "event_date": dates,
            "proxy_symbol": ["KORU"] * 60,
            "score": [0.02] * 40 + [0.002] * 20,
            "expected_net_return": [0.02] * 40 + [0.02] * 20,
            "realized_t_plus_1_return": [0.02] * 40 + [0.05] * 20,
            "liquidity_ok": [True] * 60,
            "model_health_ok": [True] * 60,
        }
    )

    result = optimize_threshold_walk_forward(
        events,
        entry_thresholds=[0.001, 0.01],
        exit_thresholds=[0.0],
        n_splits=1,
        test_size=20,
        purge=0,
        embargo=0,
        base_cost_bps=0,
        min_trade_count=1,
    )

    assert result.recommended_entry_threshold == 0.01
    assert result.fold_results.iloc[0]["train_end_date"] == date(2026, 2, 26)
    assert result.fold_results.iloc[0]["test_net_return"] == 0.0


def test_validation_suite_wires_dsr_pbo_white_reality_cost_and_ic():
    rng = np.random.default_rng(44)
    selected_returns = pd.Series(rng.normal(0.004, 0.004, size=220))
    strategy_returns = pd.DataFrame(
        {
            "mean_us_indices": selected_returns,
            "nasdaq_only": rng.normal(0.001, 0.005, size=220),
            "bad": rng.normal(-0.001, 0.005, size=220),
        }
    )
    cost_stress = pd.DataFrame(
        {
            "stress_bps": [10.0, 20.0, 50.0],
            "net_return": [0.30, 0.20, 0.05],
            "trade_count": [20, 20, 20],
            "survives": [True, True, True],
        }
    )

    report = run_validation_suite(
        selected_signal="mean_us_indices",
        selected_returns=selected_returns,
        strategy_returns=strategy_returns,
        cost_stress=cost_stress,
        fold_ic=[0.2, 0.3, 0.1],
        trials=3,
        white_reality_bootstrap=100,
        random_state=7,
        holdout_returns=pd.Series([0.08, 0.06, 0.04]),
        paper_decay_ok=True,
    )

    assert report.dsr_passed
    assert report.cost_stress_survives
    assert report.ic_stable_positive
    assert report.pbo is not None
    assert report.white_reality_p_value is not None
    assert report.promoted


def test_trade_decision_persists_daily_evidence_fields(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    decision = TradeDecision(
        proxy_symbol="KORU",
        market="Korea",
        action="NO_TRADE",
        reason="stale_data",
        score=0.01,
        entry_threshold=0.02,
        expected_net_return=0.0,
        shares=0,
        as_of="2026-05-01",
        data_freshness="stale: bars_raw latest 30m old",
        threshold_source="walk_forward",
        validation_status="not_promoted",
        evidence_json='{"self_check":"freshness failed"}',
    )

    persist_trade_decisions(store, [decision])

    out = store.read_table("daily_signal_decisions")
    assert out.iloc[0]["data_freshness"] == "stale: bars_raw latest 30m old"
    assert out.iloc[0]["threshold_source"] == "walk_forward"
    assert out.iloc[0]["validation_status"] == "not_promoted"
    assert "freshness failed" in out.iloc[0]["evidence_json"]


def test_research_pipeline_persists_signal_validation_and_promotion_artifacts(
    tmp_path: Path,
    monkeypatch,
):
    features, labels_t, labels_b = _coupled_fixture(n=90)
    bars = pd.DataFrame(
        {
            "timestamp": pd.date_range("2026-01-01", periods=3, tz="UTC"),
            "symbol": ["QQQ", "KORU", "EWY"],
            "open": [1.0, 1.0, 1.0],
            "high": [1.0, 1.0, 1.0],
            "low": [1.0, 1.0, 1.0],
            "close": [1.0, 1.0, 1.0],
            "volume": [1.0, 1.0, 1.0],
        }
    )

    settings_path = tmp_path / "settings.toml"
    settings_path.write_text(
        f"""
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
dry_run = true
token_env = "TELEGRAM_BOT_TOKEN"
chat_id_env = "TELEGRAM_CHAT_ID"

[strategy]
signal_name = "mean_us_indices"
entry_threshold = 0.005
exit_threshold = 0.0
max_holding_events = 3
drawdown_stop_pct = 0.03
stop_loss_pct = 0.01
""",
        encoding="utf-8",
    )
    universe_path = tmp_path / "universe.toml"
    universe_path.write_text(
        """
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
proxies = ["KORU", "EWY"]
leveraged_proxies = ["KORU"]
fx_proxy = ""
""",
        encoding="utf-8",
    )

    def fake_build_events(universe, settings, store):
        store.write_table("bars_raw", bars)
        return features, labels_b, labels_t

    monkeypatch.setattr(
        "time_lag_strategy.pipeline.orchestrator._build_events",
        fake_build_events,
    )

    result = research_pipeline(universe_path, settings_path, skip_collect=True)

    assert result["signal"]["KORU"]["selected_signal"] == "controlled_linear_features"
    assert result["feature_model"]["KORU"]["selected_features"]
    assert "pbo" in result["validation"]["KORU"]
    assert "white_reality_p_value" in result["validation"]["KORU"]
    assert result["promotion"]["KORU"]["promoted"] is False
    # paper_decay_ok=None is now a soft gate — coupling_not_promoted is
    # the actual blocking reason in this fixture.
    assert "coupling_not_promoted" in result["promotion"]["KORU"]["failed_reasons"]


def test_daily_pipeline_returns_no_trade_alert_and_persists_evidence(
    tmp_path: Path,
    monkeypatch,
):
    settings_path = tmp_path / "settings.toml"
    settings_path.write_text(
        f"""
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
dry_run = true
token_env = "TELEGRAM_BOT_TOKEN"
chat_id_env = "TELEGRAM_CHAT_ID"

[strategy]
signal_name = "mean_us_indices"
entry_threshold = 0.005
exit_threshold = 0.0
max_holding_events = 3
drawdown_stop_pct = 0.03
stop_loss_pct = 0.01
""",
        encoding="utf-8",
    )
    universe_path = tmp_path / "universe.toml"
    universe_path.write_text(
        """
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
""",
        encoding="utf-8",
    )
    research_dir = tmp_path / "research"
    research_dir.mkdir()
    (research_dir / "research_results.json").write_text(
        """
{
  "signal": {
    "KORU": {"selected_signal": "mean_us_indices"}
  },
  "coupling": {
    "KORU": {
      "market": "Korea",
      "coupled": true,
      "granger_p": 0.01,
      "ardl_p": 0.02,
      "dtw_p": 0.03
    }
  },
  "optimization": {
    "KORU": {
      "best_entry_threshold": 0.005,
      "best_exit_threshold": 0.0,
      "threshold_source": "purged_walk_forward"
    }
  },
  "validation": {
    "KORU": {"promoted": false, "failed_reasons": ["paper_decay_pending"]}
  },
  "promotion": {
    "KORU": {"promoted": false, "failed_reasons": ["paper_decay_pending"]}
  }
}
""",
        encoding="utf-8",
    )
    today = pd.Timestamp.now(tz="UTC")
    features = pd.DataFrame(
        {
            "event_date": [today.date()],
            "proxy_symbol": ["KORU"],
            "latest_feature_timestamp_utc": [today],
            "QQQ_intraday_return_to_event": [0.02],
            "SPY_intraday_return_to_event": [0.015],
            "DIA_intraday_return_to_event": [0.01],
        }
    )
    labels_t = pd.DataFrame(
        {
            "event_date": [today.date()],
            "proxy_symbol": ["KORU"],
            "return_t_t_plus_1": [0.01],
        }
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
        store.write_table("features_a_t", features)
        store.write_table("labels_t_t_plus_1", labels_t)
        return features, pd.DataFrame(), labels_t

    monkeypatch.setattr(
        "time_lag_strategy.pipeline.orchestrator._build_events",
        fake_build_events,
    )

    messages = daily_pipeline(universe_path, settings_path, skip_collect=True)

    assert len(messages) == 1
    assert "NO TRADE" in messages[0]
    assert "paper_decay_pending" in messages[0]

    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    decisions = store.read_table("daily_signal_decisions")
    assert decisions.iloc[0]["reason"] == "validation_not_promoted"
    assert decisions.iloc[0]["threshold_source"] == "purged_walk_forward"
    assert "paper_decay_pending" in decisions.iloc[0]["evidence_json"]
