"""Tests for the pipeline orchestration modules."""

from datetime import time
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from time_lag_strategy.pipeline import Universe, load_universe
from time_lag_strategy.pipeline.execution_plan import (
    CouplingStatus,
    ExecutionPlan,
    format_execution_plan,
    format_no_trade_summary,
)
from time_lag_strategy.pipeline.orchestrator import (
    _build_events,
    _build_research_events,
    _collect_live,
    _collect_research_data,
)
from time_lag_strategy.pipeline.scanner import scan_couplings
from time_lag_strategy.pipeline.settings_loader import load_settings
from time_lag_strategy.pipeline.strategy_builder import (
    build_strategy_events,
    predict_expected_return_today,
)
from time_lag_strategy.storage.duckdb_store import MarketDataStore
from time_lag_strategy.strategy.sizing import PositionSize


# ---------------------------------------------------------------------------
# Universe loader tests
# ---------------------------------------------------------------------------


def test_load_universe_parses_asia_core_toml():
    universe = load_universe("config/universe.asia-core.toml")

    assert universe.host.market == "US"
    assert universe.host.event_time == time(15, 50)
    assert "QQQ" in universe.host.index_etf_symbols
    assert "SPY" in universe.host.index_etf_symbols
    assert "DIA" in universe.host.index_etf_symbols
    assert len(universe.markets) == 5

    korea = universe.markets[0]
    assert korea.name == "Korea"
    assert "EWY" in korea.proxies
    assert "KORU" in korea.leveraged_proxies
    assert korea.fx_proxy == "KRW=X"


def test_universe_properties():
    universe = load_universe("config/universe.asia-core.toml")

    assert "EWY" in universe.all_proxy_symbols
    assert "EWT" in universe.all_proxy_symbols
    assert universe.foreign_market_by_proxy["EWY"] == "Korea"
    assert universe.foreign_market_by_proxy["EWT"] == "Taiwan"
    assert universe.fx_symbol_by_proxy["EWY"] == "KRW=X"
    assert "KORU" in universe.leveraged_proxies
    assert "EWY" not in universe.leveraged_proxies

    all_symbols = universe.all_collect_symbols
    assert "QQQ" in all_symbols
    assert "EWY" in all_symbols
    assert "KRW=X" in all_symbols


def test_universe_market_for_proxy():
    universe = load_universe("config/universe.asia-core.toml")
    market = universe.market_for_proxy("EWJ")
    assert market is not None
    assert market.name == "Japan"
    assert universe.market_for_proxy("INVALID") is None


# ---------------------------------------------------------------------------
# Settings loader tests
# ---------------------------------------------------------------------------


def test_load_settings_parses_example_toml():
    settings = load_settings("config/settings.example.toml")

    assert settings.storage.database_path == "data/lag.duckdb"
    assert settings.data.provider == "yfinance"
    assert settings.data.research_price_mode == "intraday"
    assert settings.data.daily_history_period == "max"
    assert settings.validation.fdr_alpha == 0.05
    assert settings.costs.base_cost_bps == 10
    assert settings.sizing.account_equity == 100_000
    assert settings.alerts.dry_run is True
    assert settings.strategy.signal_name == "mean_us_indices"
    assert settings.strategy.entry_threshold == 0.005
    assert settings.strategy.max_holding_events == 3


# ---------------------------------------------------------------------------
# Strategy builder tests
# ---------------------------------------------------------------------------


def _synthetic_features_and_labels(n=60, seed=42):
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2026-01-05", periods=n)
    us_returns = rng.normal(0.005, 0.015, size=n)
    # Proxy return follows US with lag + noise
    proxy_returns = 0.4 * us_returns + rng.normal(0, 0.01, size=n)

    features = pd.DataFrame({
        "event_date": dates.date,
        "proxy_symbol": "EWY",
        "event_time_et": "15:50",
        "latest_feature_timestamp_utc": pd.Timestamp("2026-01-05 20:50:00+00:00"),
        "QQQ_intraday_return_to_event": us_returns * 1.1,
        "SPY_intraday_return_to_event": us_returns * 0.9,
        "DIA_intraday_return_to_event": us_returns * 0.8,
        "QQQ_event_volume": 10_000_000.0,
        "SPY_event_volume": 8_000_000.0,
        "DIA_event_volume": 5_000_000.0,
        "EWY_intraday_return_to_event": proxy_returns,
        "EWY_event_volume": 3_000_000.0,
    })

    labels_t = pd.DataFrame({
        "event_date": dates.date,
        "proxy_symbol": "EWY",
        "entry_timestamp_utc": pd.Timestamp("2026-01-05 20:50:00+00:00"),
        "entry_price": 50.0,
        "exit_timestamp_utc": pd.Timestamp("2026-01-06 21:00:00+00:00"),
        "exit_price": 50.0 * (1 + proxy_returns),
        "return_t_t_plus_1": proxy_returns,
    })

    return features, labels_t


def test_build_strategy_events_produces_valid_backtest_input():
    features, labels_t = _synthetic_features_and_labels()
    events = build_strategy_events(
        features, labels_t,
        signal_name="mean_us_indices",
        cost_bps=10,
        min_train_window=20,
    )

    assert not events.empty
    required_cols = {
        "event_date", "proxy_symbol", "score", "expected_net_return",
        "realized_t_plus_1_return", "liquidity_ok", "model_health_ok",
    }
    assert required_cols.issubset(set(events.columns))
    # First 20 rows should be dropped (min train window)
    assert len(events) <= len(features) - 20
    assert events["liquidity_ok"].all()
    assert events["model_health_ok"].all()


def test_predict_expected_return_today():
    rng = np.random.default_rng(99)
    scores = pd.Series(rng.normal(0.01, 0.005, size=50))
    returns = 0.5 * scores + rng.normal(0, 0.002, size=50)

    expected = predict_expected_return_today(
        historical_scores=scores,
        historical_returns=returns,
        today_score=0.02,
        cost_bps=10,
    )

    # With a strong positive relationship, a high score should predict positive return
    assert expected > 0


def test_build_events_uses_cached_foreign_sessions(tmp_path: Path):
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    universe = load_universe("config/universe.asia-core.toml")
    settings = load_settings("config/settings.example.toml")

    store.write_table(
        "bars_raw",
        pd.DataFrame(
            [
                {
                    "timestamp": "2026-01-05 09:30:00-05:00",
                    "symbol": "QQQ",
                    "open": 100.0,
                    "high": 100.0,
                    "low": 100.0,
                    "close": 100.0,
                    "volume": 10_000,
                },
                {
                    "timestamp": "2026-01-05 15:50:00-05:00",
                    "symbol": "QQQ",
                    "open": 100.0,
                    "high": 102.0,
                    "low": 99.0,
                    "close": 102.0,
                    "volume": 20_000,
                },
                {
                    "timestamp": "2026-01-05 09:30:00-05:00",
                    "symbol": "EWY",
                    "open": 50.0,
                    "high": 50.0,
                    "low": 50.0,
                    "close": 50.0,
                    "volume": 15_000,
                },
                {
                    "timestamp": "2026-01-05 15:50:00-05:00",
                    "symbol": "EWY",
                    "open": 50.0,
                    "high": 51.0,
                    "low": 49.0,
                    "close": 51.0,
                    "volume": 25_000,
                },
                {
                    "timestamp": "2026-01-06 16:00:00-05:00",
                    "symbol": "EWY",
                    "open": 51.5,
                    "high": 53.0,
                    "low": 51.0,
                    "close": 52.0,
                    "volume": 45_000,
                },
            ]
        ),
    )
    store.write_table(
        "foreign_sessions",
        pd.DataFrame(
            [
                {
                    "session_date": "2026-01-05",
                    "market": "Korea",
                    "symbol": "^KS11",
                    "open": 1000.0,
                    "close": 1001.0,
                },
                {
                    "session_date": "2026-01-06",
                    "market": "Korea",
                    "symbol": "^KS11",
                    "open": 1000.0,
                    "close": 1030.0,
                },
            ]
        ),
    )

    _, labels_b, _ = _build_events(universe, settings, store)

    ewy_labels = labels_b[labels_b["proxy_symbol"] == "EWY"]
    assert ewy_labels.iloc[0]["target_date"] == pd.Timestamp("2026-01-06").date()
    assert ewy_labels.iloc[0]["return_b_t_plus_1"] == 0.03


def test_daily_research_mode_collects_foreign_symbols_and_builds_daily_events(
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
research_price_mode = "daily"
daily_history_period = "max"
history_period = "60d"
intraday_interval = "5m"
prepost = false
guru_focus_api_key_env = "GURUFOCUS_API_KEY"
guru_focus_start_date = ""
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
base_cost_bps = 10
stress_bps = [25, 50, 100]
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
index_etfs = ["QQQ"]
sectors = []

[[markets]]
name = "Korea"
timezone = "Asia/Seoul"
foreign_symbol = "^KS11"
proxies = ["EWY"]
leveraged_proxies = []
fx_proxy = ""
""",
        encoding="utf-8",
    )
    captured_symbols = []

    def fake_download_daily_prices(self, request):
        captured_symbols.extend(request.symbols)
        rows = []
        for symbol, base in {"QQQ": 100.0, "EWY": 50.0, "^KS11": 1000.0}.items():
            rows.extend(
                [
                    {
                        "session_date": pd.Timestamp("2026-01-05").date(),
                        "symbol": symbol,
                        "open": base,
                        "high": base + 3.0,
                        "low": base - 1.0,
                        "close": base + 2.0,
                        "volume": 1000.0,
                        "provider": "yfinance",
                        "adjusted": True,
                    },
                    {
                        "session_date": pd.Timestamp("2026-01-06").date(),
                        "symbol": symbol,
                        "open": base + 2.0,
                        "high": base + 4.0,
                        "low": base + 1.0,
                        "close": base + 3.0,
                        "volume": 1100.0,
                        "provider": "yfinance",
                        "adjusted": True,
                    },
                ]
            )
        return pd.DataFrame(rows)

    monkeypatch.setattr(
        "time_lag_strategy.data.yfinance_provider.YFinanceProvider.download_daily_prices",
        fake_download_daily_prices,
    )

    universe = load_universe(universe_path)
    settings = load_settings(settings_path)
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")

    _collect_research_data(universe, settings, store)
    features, labels_b, labels_t = _build_research_events(universe, settings, store)

    assert set(captured_symbols) == {"QQQ", "EWY", "^KS11"}
    daily_prices = store.read_table("daily_prices")
    assert "^KS11" in set(daily_prices["symbol"])
    assert "QQQ_intraday_return_to_event" in features.columns
    assert labels_b.iloc[0]["foreign_symbol"] == "^KS11"
    assert labels_t.iloc[0]["entry_price"] == 52.0


def test_daily_live_collection_remains_intraday_when_research_mode_is_daily(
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
research_price_mode = "daily"
daily_history_period = "max"
history_period = "60d"
intraday_interval = "5m"
prepost = false
guru_focus_api_key_env = "GURUFOCUS_API_KEY"
guru_focus_start_date = ""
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
base_cost_bps = 10
stress_bps = [25, 50, 100]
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
    universe = load_universe("config/universe.korea-anchor.toml")
    settings = load_settings(settings_path)
    store = MarketDataStore(tmp_path / "lag.duckdb", tmp_path / "parquet")
    captured = {}

    def fake_download_bars(self, request):
        captured["period"] = request.period
        captured["interval"] = request.interval
        return pd.DataFrame(
            [
                {
                    "timestamp": pd.Timestamp("2026-01-05 20:50:00+00:00"),
                    "symbol": "QQQ",
                    "open": 100.0,
                    "high": 101.0,
                    "low": 99.0,
                    "close": 100.5,
                    "volume": 1000.0,
                }
            ]
        )

    def fail_daily_prices(*args, **kwargs):
        raise AssertionError("daily price collection should not run for live mode")

    monkeypatch.setattr(
        "time_lag_strategy.data.yfinance_provider.YFinanceProvider.download_bars",
        fake_download_bars,
    )
    monkeypatch.setattr(
        "time_lag_strategy.data.yfinance_provider.YFinanceProvider.download_daily_prices",
        fail_daily_prices,
        raising=False,
    )

    _collect_live(universe, settings, store)

    assert captured == {"period": "1d", "interval": "5m"}


# ---------------------------------------------------------------------------
# Coupling scanner tests
# ---------------------------------------------------------------------------


def test_scan_couplings_with_synthetic_coupled_data():
    features, labels_t = _synthetic_features_and_labels(n=120, seed=7)
    report = scan_couplings(
        features,
        labels_t,
        us_signal_col="QQQ_intraday_return_to_event",
        proxy_symbols=["EWY"],
        foreign_market_by_proxy={"EWY": "Korea"},
        dtw_permutations=50,  # small for test speed
    )

    assert len(report.pairs) == 1
    pair = report.pairs[0]
    assert pair.proxy_symbol == "EWY"
    assert pair.market == "Korea"
    # With synthetic coupled data, at least Granger should detect the relationship
    assert pair.granger_p_value < 0.5  # loose bound for synthetic data


# ---------------------------------------------------------------------------
# Execution plan tests
# ---------------------------------------------------------------------------


def test_format_execution_plan_contains_all_sections():
    plan = ExecutionPlan(
        timestamp="2026-05-02 15:50 ET",
        action="BUY",
        proxy_symbol="EWY",
        market="Korea",
        signal_name="mean_us_indices",
        score=0.0142,
        entry_threshold=0.005,
        exit_threshold=0.0,
        coupling=CouplingStatus(
            granger_p=0.003,
            ardl_p=0.012,
            dtw_p=0.021,
            volatility_ok=True,
            promoted=True,
        ),
        position=PositionSize(
            target_fraction=0.021,
            target_notional=2100.0,
            shares=42,
            mu_conservative=0.008,
            raw_kelly_fraction=0.5,
        ),
        entry_price=50.12,
        stop_price=49.62,
        target_description="Next session close",
        max_hold_events=3,
        expected_gross_return=0.012,
        expected_net_return=0.007,
        cost_estimate_bps=5.0,
        account_equity=100_000,
    )

    text = format_execution_plan(plan)

    assert "BUY EWY" in text
    assert "Korea" in text
    assert "SIGNAL" in text
    assert "COUPLING STATUS" in text
    assert "POSITION" in text
    assert "EXECUTION" in text
    assert "EXPECTED EDGE" in text
    assert "$50.12" in text
    assert "$49.62" in text
    assert "42" in text
    assert "Next session close" in text
    assert "3 session(s)" in text


def test_format_no_trade_summary():
    text = format_no_trade_summary(
        timestamp="2026-05-02 15:50 ET",
        proxy_symbol="EWY",
        market="Korea",
        signal_name="mean_us_indices",
        score=0.002,
        entry_threshold=0.005,
        reason="Score below threshold",
    )

    assert "NO TRADE" in text
    assert "EWY" in text
    assert "Score below threshold" in text
