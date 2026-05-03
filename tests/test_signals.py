"""Tests for signal generator functions and registry."""

import numpy as np
import pandas as pd

from time_lag_strategy.strategy.signals import (
    SIGNAL_REGISTRY,
    score_events,
    score_events_all_signals,
    signal_fx_adjusted_basket,
    signal_mean_us_indices,
    signal_min_us_indices,
    signal_nasdaq_only,
    signal_sector_led_basket,
    signal_sp500_only,
    signal_volatility_adjusted_basket,
    signal_weighted_us_basket,
)


def _make_feature_row(**overrides) -> pd.Series:
    base = {
        "event_date": pd.Timestamp("2026-01-05").date(),
        "proxy_symbol": "EWY",
        "QQQ_intraday_return_to_event": 0.015,
        "SPY_intraday_return_to_event": 0.010,
        "DIA_intraday_return_to_event": 0.005,
        "QQQ_event_volume": 10_000_000.0,
        "SPY_event_volume": 8_000_000.0,
        "DIA_event_volume": 5_000_000.0,
    }
    base.update(overrides)
    return pd.Series(base)


def test_signal_mean_us_indices():
    row = _make_feature_row()
    score = signal_mean_us_indices(row)
    expected = (0.015 + 0.010 + 0.005) / 3
    assert abs(score - expected) < 1e-10


def test_signal_min_us_indices():
    row = _make_feature_row()
    score = signal_min_us_indices(row)
    assert score == 0.005


def test_signal_nasdaq_only():
    row = _make_feature_row()
    assert signal_nasdaq_only(row) == 0.015


def test_signal_sp500_only():
    row = _make_feature_row()
    assert signal_sp500_only(row) == 0.010


def test_signal_weighted_us_basket_tilts_toward_qqq():
    row = _make_feature_row()
    score = signal_weighted_us_basket(row)
    mean = signal_mean_us_indices(row)
    # QQQ has highest weight and highest return, so weighted > mean
    assert score > mean


def test_signal_fx_adjusted_basket_adjusts_for_fx():
    row_no_fx = _make_feature_row()
    row_pos_fx = _make_feature_row(**{"KRWX_fx_return": 0.01})
    row_neg_fx = _make_feature_row(**{"KRWX_fx_return": -0.01})

    base = signal_fx_adjusted_basket(row_no_fx)
    pos = signal_fx_adjusted_basket(row_pos_fx)
    neg = signal_fx_adjusted_basket(row_neg_fx)

    # Positive FX return should boost signal, negative should dampen
    assert pos > base
    assert neg < base


def test_signal_volatility_adjusted_dampens_on_vix_rise():
    row_no_vix = _make_feature_row()
    row_vix_up = _make_feature_row(vix_intraday_change=0.05)
    row_vix_down = _make_feature_row(vix_intraday_change=-0.03)

    base = signal_volatility_adjusted_basket(row_no_vix)
    dampened = signal_volatility_adjusted_basket(row_vix_up)
    # When VIX rises, signal should be dampened
    assert dampened < base
    # When VIX falls, dampening factor = 1/(1+max(-0.03, 0)) = 1, so same as base
    assert signal_volatility_adjusted_basket(row_vix_down) == base


def test_signal_sector_led_basket_uses_top_n():
    row = _make_feature_row(
        XLK_intraday_return_to_event=0.03,
        XLF_intraday_return_to_event=0.02,
        XLE_intraday_return_to_event=0.01,
        XLI_intraday_return_to_event=-0.01,
        XLV_intraday_return_to_event=-0.02,
    )
    score = signal_sector_led_basket(row, top_n=3)
    expected = (0.03 + 0.02 + 0.01) / 3
    assert abs(score - expected) < 1e-10


def test_signal_gracefully_handles_missing_columns():
    empty = pd.Series({"event_date": "2026-01-05", "proxy_symbol": "EWY"})
    # All signals should return 0 when data is missing, not raise
    for spec in SIGNAL_REGISTRY:
        score = spec.fn(empty)
        assert isinstance(score, float)


def test_score_events_applies_named_signal_to_frame():
    frame = pd.DataFrame(
        [
            _make_feature_row().to_dict(),
            _make_feature_row(
                QQQ_intraday_return_to_event=0.02,
                SPY_intraday_return_to_event=0.02,
                DIA_intraday_return_to_event=0.02,
            ).to_dict(),
        ]
    )
    scores = score_events(frame, "mean_us_indices")
    assert len(scores) == 2
    assert scores.iloc[0] < scores.iloc[1]


def test_score_events_all_signals_returns_one_column_per_family():
    frame = pd.DataFrame([_make_feature_row().to_dict()])
    result = score_events_all_signals(frame)
    assert len(result.columns) == len(SIGNAL_REGISTRY)
    for spec in SIGNAL_REGISTRY:
        assert spec.name in result.columns


def test_registry_contains_all_ten_signal_families():
    assert len(SIGNAL_REGISTRY) == 10
    names = {s.name for s in SIGNAL_REGISTRY}
    expected = {
        "mean_us_indices",
        "min_us_indices",
        "nasdaq_only",
        "sp500_only",
        "weighted_us_basket",
        "fx_adjusted_basket",
        "volatility_adjusted_basket",
        "sector_led_basket",
        "prior_b_adjusted_basket",
        "controlled_linear_features",
    }
    assert names == expected
