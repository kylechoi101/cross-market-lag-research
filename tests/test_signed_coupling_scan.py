import pandas as pd

from scripts.scan_signed_couplings import (
    WindowResult,
    apply_clean_overnight_filter,
    build_pair_frame,
    classify_direction,
    longest_streak,
    scan_universe,
)
from time_lag_strategy.pipeline import ForeignMarket


def test_classify_direction_requires_significance_and_matching_ic():
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.04) == "positive"
    assert classify_direction(beta=-0.2, ic=-0.1, p_value=0.04) == "negative"
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.06) == "none"
    assert classify_direction(beta=0.2, ic=-0.1, p_value=0.04) == "none"


def test_longest_streak_tracks_signed_consecutive_windows():
    windows = [
        WindowResult(
            start="d1",
            end="d2",
            beta=1.0,
            p_value=0.01,
            ic=0.2,
            sample_count=10,
        ),
        WindowResult(
            start="d2",
            end="d3",
            beta=1.0,
            p_value=0.01,
            ic=0.2,
            sample_count=10,
        ),
        WindowResult(
            start="d3",
            end="d4",
            beta=0.0,
            p_value=1.0,
            ic=0.0,
            sample_count=10,
        ),
        WindowResult(
            start="d4",
            end="d5",
            beta=-1.0,
            p_value=0.01,
            ic=-0.2,
            sample_count=10,
        ),
    ]

    assert longest_streak(windows, "positive") == {
        "count": 2,
        "start": "d1",
        "end": "d3",
    }
    assert longest_streak(windows, "negative") == {
        "count": 1,
        "start": "d4",
        "end": "d5",
    }


def test_build_pair_frame_aligns_us_t0_to_next_foreign_session_and_proxy_next_close():
    daily_prices = pd.DataFrame(
        [
            {"session_date": "2026-01-05", "symbol": "QQQ", "open": 100, "close": 102},
            {"session_date": "2026-01-06", "symbol": "QQQ", "open": 102, "close": 103},
            {
                "session_date": "2026-01-05",
                "symbol": "^KS11",
                "open": 1000,
                "close": 1010,
            },
            {
                "session_date": "2026-01-06",
                "symbol": "^KS11",
                "open": 1010,
                "close": 1040,
            },
            {"session_date": "2026-01-05", "symbol": "EWY", "open": 50, "close": 51},
            {"session_date": "2026-01-06", "symbol": "EWY", "open": 51, "close": 52},
        ]
    )

    frame = build_pair_frame(
        daily_prices,
        cause_symbol="QQQ",
        foreign_symbol="^KS11",
        proxy_symbol="EWY",
    )

    assert list(frame.columns) == [
        "event_date",
        "cause_return",
        "foreign_target_date",
        "foreign_return_t_plus_1",
        "proxy_target_date",
        "proxy_return_t_plus_1",
    ]
    assert len(frame) == 1
    assert frame.iloc[0]["event_date"] == pd.Timestamp("2026-01-05").date()
    assert frame.iloc[0]["cause_return"] == 0.02
    assert frame.iloc[0]["foreign_target_date"] == pd.Timestamp("2026-01-06").date()
    assert frame.iloc[0]["foreign_return_t_plus_1"] == round((1040 / 1010) - 1.0, 12)
    assert frame.iloc[0]["proxy_target_date"] == pd.Timestamp("2026-01-06").date()
    # Proxy return is close (event day) -> open (target day): the overnight gap.
    # This avoids the next-day intraday fade documented in strategy_so_far.md.
    assert frame.iloc[0]["proxy_return_t_plus_1"] == round((51 / 51) - 1.0, 12)


def test_apply_clean_overnight_filter_excludes_weekends_and_holiday_gaps():
    frame = pd.DataFrame(
        [
            {
                "event_date": pd.Timestamp("2026-01-05").date(),  # Monday
                "foreign_target_date": pd.Timestamp("2026-01-06").date(),
                "proxy_target_date": pd.Timestamp("2026-01-06").date(),
                "cause_return": 1.0,
            },
            {
                "event_date": pd.Timestamp("2026-01-08").date(),  # Thursday
                "foreign_target_date": pd.Timestamp("2026-01-09").date(),
                "proxy_target_date": pd.Timestamp("2026-01-09").date(),
                "cause_return": 2.0,
            },
            {
                "event_date": pd.Timestamp("2026-01-09").date(),  # Friday
                "foreign_target_date": pd.Timestamp("2026-01-12").date(),
                "proxy_target_date": pd.Timestamp("2026-01-12").date(),
                "cause_return": 3.0,
            },
            {
                "event_date": pd.Timestamp("2026-01-05").date(),
                "foreign_target_date": pd.Timestamp("2026-01-07").date(),
                "proxy_target_date": pd.Timestamp("2026-01-06").date(),
                "cause_return": 4.0,
            },
            {
                "event_date": pd.Timestamp("2026-01-05").date(),
                "foreign_target_date": pd.Timestamp("2026-01-06").date(),
                "proxy_target_date": pd.Timestamp("2026-01-07").date(),
                "cause_return": 5.0,
            },
        ]
    )

    filtered = apply_clean_overnight_filter(frame)

    assert filtered["cause_return"].tolist() == [1.0, 2.0]


def test_scan_universe_accepts_custom_cause_symbols():
    dates = pd.bdate_range("2026-01-05", periods=12)
    rows = []
    for index, date in enumerate(dates):
        for symbol, base in {"SMH": 100.0, "^KS11": 1000.0, "EWY": 50.0}.items():
            rows.append(
                {
                    "session_date": date.date(),
                    "symbol": symbol,
                    "open": base + index,
                    "high": base + index + 2.0,
                    "low": base + index - 1.0,
                    "close": base + index + 1.0,
                    "volume": 1000.0,
                }
            )
    market = ForeignMarket(
        name="Korea",
        timezone="Asia/Seoul",
        foreign_symbol="^KS11",
        proxies=["EWY"],
        leveraged_proxies=[],
        fx_proxy="",
    )

    results = scan_universe(
        daily_prices=pd.DataFrame(rows),
        markets=[market],
        us_symbols=["QQQ"],
        cause_symbols=["SMH"],
        window=5,
        step=1,
        clean_overnight=False,
    )

    assert [item.cause for item in results] == ["SMH"]
