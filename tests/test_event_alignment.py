from datetime import time

import pandas as pd

from time_lag_strategy.data.events import build_daily_event_tables, build_event_tables


def test_event_features_exclude_bars_after_1550_et_and_create_lagged_labels():
    us_bars = pd.DataFrame(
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
                "timestamp": "2026-01-05 15:55:00-05:00",
                "symbol": "QQQ",
                "open": 100.0,
                "high": 110.0,
                "low": 99.0,
                "close": 110.0,
                "volume": 30_000,
            },
            {
                "timestamp": "2026-01-06 09:30:00-05:00",
                "symbol": "QQQ",
                "open": 103.0,
                "high": 103.0,
                "low": 103.0,
                "close": 103.0,
                "volume": 10_000,
            },
        ]
    )
    proxy_bars = pd.DataFrame(
        [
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
    )
    foreign_sessions = pd.DataFrame(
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
    )

    tables = build_event_tables(
        us_bars=us_bars,
        proxy_bars=proxy_bars,
        foreign_sessions=foreign_sessions,
        event_time=time(15, 50),
        us_symbols=["QQQ"],
        proxy_symbols=["EWY"],
        foreign_market_by_proxy={"EWY": "Korea"},
    )

    features = tables.features_a_t
    labels_b = tables.labels_b_t_plus_1
    labels_t = tables.labels_t_t_plus_1

    assert len(features) == 1
    row = features.iloc[0]
    assert row["event_date"] == pd.Timestamp("2026-01-05").date()
    assert row["QQQ_intraday_return_to_event"] == 0.02
    assert row["EWY_intraday_return_to_event"] == 0.02
    assert row["latest_feature_timestamp_utc"] == pd.Timestamp(
        "2026-01-05 20:50:00+00:00"
    )

    assert labels_b.iloc[0]["target_date"] == pd.Timestamp("2026-01-06").date()
    assert labels_b.iloc[0]["return_b_t_plus_1"] == 0.03
    assert labels_t.iloc[0]["exit_timestamp_utc"] == pd.Timestamp(
        "2026-01-06 21:00:00+00:00"
    )
    assert labels_t.iloc[0]["return_t_t_plus_1"] == (52.0 / 51.0) - 1.0


def test_event_builder_rejects_naive_timestamps():
    us_bars = pd.DataFrame(
        [
            {
                "timestamp": "2026-01-05 15:50:00",
                "symbol": "QQQ",
                "open": 100.0,
                "high": 100.0,
                "low": 100.0,
                "close": 100.0,
                "volume": 1,
            }
        ]
    )

    try:
        build_event_tables(
            us_bars=us_bars,
            proxy_bars=us_bars.assign(symbol="EWY"),
            foreign_sessions=pd.DataFrame(),
            us_symbols=["QQQ"],
            proxy_symbols=["EWY"],
            foreign_market_by_proxy={"EWY": "Korea"},
        )
    except ValueError as exc:
        assert "timezone-aware" in str(exc)
    else:
        raise AssertionError("expected timezone-aware timestamp validation")


def test_daily_event_builder_uses_close_as_event_approximation_and_labels_next_session():
    daily_prices = pd.DataFrame(
        [
            {
                "session_date": "2026-01-05",
                "symbol": "QQQ",
                "open": 100.0,
                "high": 103.0,
                "low": 99.0,
                "close": 102.0,
                "volume": 10_000.0,
            },
            {
                "session_date": "2026-01-06",
                "symbol": "QQQ",
                "open": 102.0,
                "high": 104.0,
                "low": 101.0,
                "close": 103.0,
                "volume": 11_000.0,
            },
            {
                "session_date": "2026-01-05",
                "symbol": "EWY",
                "open": 50.0,
                "high": 52.0,
                "low": 49.0,
                "close": 51.0,
                "volume": 20_000.0,
            },
            {
                "session_date": "2026-01-06",
                "symbol": "EWY",
                "open": 51.0,
                "high": 53.0,
                "low": 50.0,
                "close": 52.0,
                "volume": 21_000.0,
            },
            {
                "session_date": "2026-01-05",
                "symbol": "^KS11",
                "open": 1000.0,
                "high": 1015.0,
                "low": 995.0,
                "close": 1010.0,
                "volume": 100.0,
            },
            {
                "session_date": "2026-01-06",
                "symbol": "^KS11",
                "open": 1010.0,
                "high": 1045.0,
                "low": 1005.0,
                "close": 1040.0,
                "volume": 100.0,
            },
        ]
    )

    tables = build_daily_event_tables(
        daily_prices=daily_prices,
        us_symbols=["QQQ"],
        proxy_symbols=["EWY"],
        foreign_market_by_proxy={"EWY": "Korea"},
        foreign_symbol_by_market={"Korea": "^KS11"},
        event_time=time(15, 50),
    )

    features = tables.features_a_t
    labels_b = tables.labels_b_t_plus_1
    labels_t = tables.labels_t_t_plus_1

    first = features[features["event_date"] == pd.Timestamp("2026-01-05").date()].iloc[0]
    assert first["event_time_et"] == "15:50"
    assert first["QQQ_intraday_return_to_event"] == 0.02
    assert first["EWY_intraday_return_to_event"] == 0.02
    assert first["latest_feature_timestamp_utc"] == pd.Timestamp(
        "2026-01-05 20:50:00+00:00"
    )
    assert first["prior_b_return"] == 0.01

    assert labels_b.iloc[0]["target_date"] == pd.Timestamp("2026-01-06").date()
    assert labels_b.iloc[0]["return_b_t_plus_1"] == round((1040.0 / 1010.0) - 1.0, 12)
    assert labels_t.iloc[0]["entry_price"] == 51.0
    assert labels_t.iloc[0]["exit_price"] == 52.0
    assert labels_t.iloc[0]["return_t_t_plus_1"] == (52.0 / 51.0) - 1.0
