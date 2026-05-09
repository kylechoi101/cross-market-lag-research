from __future__ import annotations

from datetime import date, time, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from scripts.scan_global_couplings import (
    apply_fdr_across_scan,
    build_null_distribution,
    build_pair_frame,
    count_promotions,
    scan_pairs,
)
from time_lag_strategy.research.coupling import benjamini_hochberg, classify_direction
from time_lag_strategy.research.global_universe import (
    DirectedPair,
    GlobalUniverse,
    MarketNode,
    load_global_universe,
)


def _node(
    name: str,
    *,
    timezone: str,
    primary_index: str,
    open_: time,
    close_: time,
    foreign_proxies: tuple[str, ...] = (),
    us_proxies: tuple[str, ...] = (),
    region: str = "TestRegion",
) -> MarketNode:
    return MarketNode(
        name=name,
        region=region,
        timezone=timezone,
        primary_index=primary_index,
        foreign_listed_proxies=foreign_proxies,
        us_listed_proxies=us_proxies,
        local_open=open_,
        local_close=close_,
    )


def test_directed_pairs_emit_asia_to_us_same_day_with_correct_lead():
    asia = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )
    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
    )

    universe = GlobalUniverse(nodes=(asia, us))
    pairs = universe.directed_pairs(reference_date=date(2026, 5, 6))

    by_label = {(p.cause.name, p.target.name): p for p in pairs}
    assert ("Korea", "US") in by_label
    asia_to_us = by_label[("Korea", "US")]
    assert asia_to_us.same_calendar_day is True
    assert asia_to_us.lead_hours == pytest.approx(7.0, abs=0.5)


def test_directed_pairs_emit_us_to_asia_next_day_with_correct_lead():
    asia = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )
    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
    )

    universe = GlobalUniverse(nodes=(asia, us))
    pairs = universe.directed_pairs(reference_date=date(2026, 5, 6))

    by_label = {(p.cause.name, p.target.name): p for p in pairs}
    us_to_asia = by_label[("US", "Korea")]
    assert us_to_asia.same_calendar_day is False
    # NYSE close 20:00 UTC on day d, KOSPI open 00:00 UTC on day d+1 -> 4h lead.
    assert us_to_asia.lead_hours == pytest.approx(4.0, abs=0.5)


def test_overlapping_sessions_are_excluded():
    a = _node(
        "Tokyo",
        timezone="Asia/Tokyo",
        primary_index="^N225",
        open_=time(9, 0),
        close_=time(15, 0),
    )
    b = _node(
        "Seoul",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )

    universe = GlobalUniverse(nodes=(a, b))
    pairs = universe.directed_pairs(reference_date=date(2026, 5, 6), min_lead_hours=0.5)

    same_day_labels = {(p.cause.name, p.target.name) for p in pairs if p.same_calendar_day}
    # Same-day pairs require a real session gap, so heavily overlapping markets
    # cannot produce a same-day directed relationship. Next-day pairs are still
    # legitimate (yesterday's session leading today's open elsewhere).
    assert ("Tokyo", "Seoul") not in same_day_labels
    assert ("Seoul", "Tokyo") not in same_day_labels


def test_classify_direction_remains_strict():
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.04) == "positive"
    assert classify_direction(beta=-0.2, ic=-0.1, p_value=0.04) == "negative"
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.06) == "none"
    assert classify_direction(beta=0.2, ic=-0.1, p_value=0.04) == "none"


def test_benjamini_hochberg_rejects_smallest_p_under_fdr():
    p_values = [0.001, 0.012, 0.06, 0.5, 0.9]
    rejects = benjamini_hochberg(p_values, alpha=0.05)
    assert rejects[0] is True
    assert rejects[1] is True
    assert all(not item for item in rejects[2:])


def test_load_global_universe_reads_repo_config():
    universe = load_global_universe(Path("config/universe.global.toml"))
    names = {node.name for node in universe.nodes}
    assert {"US", "Japan", "Korea", "UK"}.issubset(names)
    pairs = universe.directed_pairs()
    assert len(pairs) > 0


def test_build_pair_frame_links_us_event_to_next_korea_session():
    daily = pd.DataFrame(
        [
            {"session_date": date(2026, 1, 5), "symbol": "^GSPC", "open": 100, "close": 101, "high": 102, "low": 99, "volume": 0.0},
            {"session_date": date(2026, 1, 6), "symbol": "^GSPC", "open": 101, "close": 103, "high": 104, "low": 100, "volume": 0.0},
            {"session_date": date(2026, 1, 5), "symbol": "^KS11", "open": 1000, "close": 1010, "high": 1020, "low": 990, "volume": 0.0},
            {"session_date": date(2026, 1, 6), "symbol": "^KS11", "open": 1015, "close": 1030, "high": 1040, "low": 1010, "volume": 0.0},
            {"session_date": date(2026, 1, 5), "symbol": "EWY", "open": 50, "close": 51, "high": 52, "low": 49, "volume": 0.0},
            {"session_date": date(2026, 1, 6), "symbol": "EWY", "open": 51, "close": 52, "high": 53, "low": 50, "volume": 0.0},
        ]
    )

    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
        us_proxies=("EWY",),
    )
    korea = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
        us_proxies=("EWY",),
    )
    pair = DirectedPair(cause=us, target=korea, same_calendar_day=False, lead_hours=4.0)

    frame = build_pair_frame(daily_prices=daily, pair=pair)

    assert not frame.empty
    row = frame.iloc[0]
    assert row["event_date"] == date(2026, 1, 5)
    assert row["target_session_date"] == date(2026, 1, 6)
    assert row["cause_return"] == pytest.approx(0.01)
    # Korea index next-session open->close return.
    assert row["target_index_return"] == pytest.approx((1030 / 1015) - 1.0, abs=1e-9)


def test_build_pair_frame_handles_same_day_asia_to_us_pair():
    daily = pd.DataFrame(
        [
            {"session_date": date(2026, 1, 5), "symbol": "^KS11", "open": 1000, "close": 1010, "high": 1020, "low": 990, "volume": 0.0},
            {"session_date": date(2026, 1, 5), "symbol": "^GSPC", "open": 100, "close": 102, "high": 103, "low": 99, "volume": 0.0},
        ]
    )
    korea = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )
    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
    )
    pair = DirectedPair(cause=korea, target=us, same_calendar_day=True, lead_hours=7.0)

    frame = build_pair_frame(daily_prices=daily, pair=pair)
    assert not frame.empty
    row = frame.iloc[0]
    assert row["event_date"] == date(2026, 1, 5)
    assert row["target_session_date"] == date(2026, 1, 5)


def _synthetic_daily_panel(n_days: int, seed: int = 11) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows: list[dict[str, object]] = []
    base_date = date(2024, 1, 2)
    days_added = 0
    real_days = 0
    while real_days < n_days:
        candidate = base_date + timedelta(days=days_added)
        days_added += 1
        if candidate.weekday() >= 5:
            continue
        cause_return = float(rng.normal(0.0, 0.01))
        target_return = float(rng.normal(0.0, 0.01))
        rows.extend(
            [
                {
                    "session_date": candidate,
                    "symbol": "^GSPC",
                    "open": 100.0,
                    "close": 100.0 * (1.0 + cause_return),
                    "high": 101.0,
                    "low": 99.0,
                    "volume": 0.0,
                },
                {
                    "session_date": candidate,
                    "symbol": "^KS11",
                    "open": 1000.0,
                    "close": 1000.0 * (1.0 + target_return),
                    "high": 1010.0,
                    "low": 990.0,
                    "volume": 0.0,
                },
            ]
        )
        real_days += 1
    return pd.DataFrame(rows)


def test_permutation_null_produces_finite_distribution_on_random_data():
    daily = _synthetic_daily_panel(n_days=320)
    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
    )
    korea = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )
    pair = DirectedPair(cause=us, target=korea, same_calendar_day=False, lead_hours=4.0)

    analyses = scan_pairs(pairs=[pair], daily_prices=daily, window=180, step=21)
    assert analyses, "expected at least one pair frame to survive cleaning"
    real_promotions = count_promotions(analyses)

    null = build_null_distribution(
        pairs=[pair],
        daily_prices=daily,
        window=180,
        step=21,
        permutations=12,
        seed=7,
    )
    assert len(null.promotion_counts) == 12
    assert all(0 <= count <= 1 for count in null.promotion_counts)
    # On purely random data we expect the null mean to be small but valid.
    assert 0.0 <= null.mean <= 1.0
    assert isinstance(real_promotions["latest"], int)


def test_apply_fdr_across_scan_does_not_inflate_rejections_under_null():
    daily = _synthetic_daily_panel(n_days=320, seed=42)
    us = _node(
        "US",
        timezone="America/New_York",
        primary_index="^GSPC",
        open_=time(9, 30),
        close_=time(16, 0),
    )
    korea = _node(
        "Korea",
        timezone="Asia/Seoul",
        primary_index="^KS11",
        open_=time(9, 0),
        close_=time(15, 30),
    )
    pair = DirectedPair(cause=us, target=korea, same_calendar_day=False, lead_hours=4.0)

    analyses = scan_pairs(pairs=[pair], daily_prices=daily, window=180, step=21)
    rejects = apply_fdr_across_scan(analyses, alpha=0.05)
    assert len(rejects) == sum(len(a.targets) for a in analyses)
    # On synthetic random data the FDR procedure should reject few or no nulls.
    assert sum(rejects) <= 1
