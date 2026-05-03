"""Signal generators for the pre-close proxy lag strategy.

Each signal function maps a feature row (the A_t observation at event time)
to a scalar score in roughly [-1, +1].  The backtest engine expects a
``score`` column; these functions produce it.

The registry at the bottom allows PBO / White's Reality Check to iterate
over all candidate signal families automatically.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# Signal family implementations
# ---------------------------------------------------------------------------

def _get_return_col(row: pd.Series, symbol: str) -> float | None:
    """Safely extract intraday return for *symbol* from a feature row."""
    col = f"{symbol}_intraday_return_to_event"
    if col in row.index:
        val = row[col]
        if pd.notna(val):
            return float(val)
    return None


def signal_mean_us_indices(
    row: pd.Series,
    *,
    symbols: tuple[str, ...] = ("QQQ", "SPY", "DIA"),
) -> float:
    """Mean intraday return of the three major US index ETFs."""
    values = [v for s in symbols if (v := _get_return_col(row, s)) is not None]
    return float(np.mean(values)) if values else 0.0


def signal_min_us_indices(
    row: pd.Series,
    *,
    symbols: tuple[str, ...] = ("QQQ", "SPY", "DIA"),
) -> float:
    """Minimum intraday return across US index ETFs (conservative)."""
    values = [v for s in symbols if (v := _get_return_col(row, s)) is not None]
    return float(np.min(values)) if values else 0.0


def signal_nasdaq_only(row: pd.Series) -> float:
    """Nasdaq (QQQ) intraday return alone."""
    return _get_return_col(row, "QQQ") or 0.0


def signal_sp500_only(row: pd.Series) -> float:
    """S&P 500 (SPY) intraday return alone."""
    return _get_return_col(row, "SPY") or 0.0


def signal_weighted_us_basket(
    row: pd.Series,
    *,
    weights: dict[str, float] | None = None,
) -> float:
    """Weighted combination of US index ETF returns.

    Default weights tilt toward tech-sensitive Nasdaq for Asia exposure.
    """
    if weights is None:
        weights = {"QQQ": 0.50, "SPY": 0.30, "DIA": 0.20}
    total_weight = 0.0
    total_value = 0.0
    for symbol, weight in weights.items():
        val = _get_return_col(row, symbol)
        if val is not None:
            total_value += weight * val
            total_weight += weight
    if total_weight == 0:
        return 0.0
    return total_value / total_weight


def signal_fx_adjusted_basket(
    row: pd.Series,
    *,
    proxy_symbol: str = "",
    fx_weight: float = 0.3,
) -> float:
    """Mean US index return, adjusted downward when FX moves against the trade.

    A weakening USD (positive FX return for most pairs quoted as
    foreign/USD) generally *helps* foreign-market returns denominated
    in USD, so the FX adjustment adds to the score when FX return is
    positive.
    """
    base = signal_mean_us_indices(row)
    # Look for the proxy-specific FX feature, fall back to any FX column.
    fx_val = None
    for col in row.index:
        if "fx_return" in col.lower():
            val = row[col]
            if pd.notna(val):
                fx_val = float(val)
                break
    if fx_val is None:
        return base
    return base + fx_weight * fx_val


def signal_volatility_adjusted_basket(row: pd.Series) -> float:
    """Mean US index return scaled inversely by VIX change.

    If VIX rose intraday (fear increased), the signal is dampened.
    If VIX fell, the signal is amplified.
    """
    base = signal_mean_us_indices(row)
    vix_change = None
    for col in row.index:
        if "vix" in col.lower() and "change" in col.lower():
            val = row[col]
            if pd.notna(val):
                vix_change = float(val)
                break
    if vix_change is None:
        return base
    # Dampening factor: if VIX rose 5%, multiply signal by ~0.95.
    dampening = 1.0 / (1.0 + max(vix_change, 0.0))
    return base * dampening


def signal_sector_led_basket(
    row: pd.Series,
    *,
    sector_symbols: tuple[str, ...] = (
        "XLK", "XLF", "XLE", "XLI", "XLV", "XLY", "XLP", "XLC", "XLU", "XLRE", "XLB",
    ),
    top_n: int = 3,
) -> float:
    """Average return of the top-N performing sector ETFs.

    The intuition is that *which* sectors are leading matters: a broad
    tech-led rally is more predictive for Asia than a utilities-only move.
    """
    vals: list[float] = []
    for symbol in sector_symbols:
        val = _get_return_col(row, symbol)
        if val is not None:
            vals.append(val)
    if not vals:
        return signal_mean_us_indices(row)
    vals.sort(reverse=True)
    return float(np.mean(vals[:top_n]))


def signal_prior_b_adjusted_basket(
    row: pd.Series,
    *,
    prior_weight: float = 0.25,
) -> float:
    """Mean US index return with a small continuation adjustment from prior B."""
    base = signal_mean_us_indices(row)
    prior = row.get("prior_b_return")
    if pd.isna(prior):
        return base
    return base + prior_weight * float(prior)


def signal_controlled_linear_features(row: pd.Series) -> float:
    """Score produced by the calibrated walk-forward feature model."""
    value = row.get("controlled_linear_score", 0.0)
    if pd.isna(value):
        return 0.0
    return float(value)


# ---------------------------------------------------------------------------
# Signal registry
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SignalSpec:
    name: str
    fn: Callable[[pd.Series], float]
    description: str


SIGNAL_REGISTRY: list[SignalSpec] = [
    SignalSpec("mean_us_indices", signal_mean_us_indices, "mean(QQQ, SPY, DIA)"),
    SignalSpec("min_us_indices", signal_min_us_indices, "min(QQQ, SPY, DIA)"),
    SignalSpec("nasdaq_only", signal_nasdaq_only, "QQQ intraday return"),
    SignalSpec("sp500_only", signal_sp500_only, "SPY intraday return"),
    SignalSpec("weighted_us_basket", signal_weighted_us_basket, "weighted US index basket (QQQ-heavy)"),
    SignalSpec("fx_adjusted_basket", signal_fx_adjusted_basket, "mean US + FX adjustment"),
    SignalSpec("volatility_adjusted_basket", signal_volatility_adjusted_basket, "mean US / VIX dampened"),
    SignalSpec("sector_led_basket", signal_sector_led_basket, "top-3 sector ETF average"),
    SignalSpec("prior_b_adjusted_basket", signal_prior_b_adjusted_basket, "mean US + prior foreign session"),
    SignalSpec("controlled_linear_features", signal_controlled_linear_features, "walk-forward selected linear feature model"),
]


def score_events(
    features: pd.DataFrame,
    signal_name: str,
) -> pd.Series:
    """Apply a named signal function to every row of a features frame.

    Returns a Series of scores aligned to the features index.
    """
    spec = _lookup_signal(signal_name)
    return features.apply(spec.fn, axis=1).rename("score")


def score_events_all_signals(features: pd.DataFrame) -> pd.DataFrame:
    """Score every row with every registered signal.

    Returns a DataFrame with one column per signal family, suitable
    for feeding into PBO / White's Reality Check.
    """
    result: dict[str, pd.Series] = {}
    for spec in SIGNAL_REGISTRY:
        result[spec.name] = features.apply(spec.fn, axis=1)
    return pd.DataFrame(result, index=features.index)


def _lookup_signal(name: str) -> SignalSpec:
    for spec in SIGNAL_REGISTRY:
        if spec.name == name:
            return spec
    valid = [s.name for s in SIGNAL_REGISTRY]
    raise ValueError(f"unknown signal '{name}', valid signals: {valid}")
