from __future__ import annotations

import numpy as np
import pandas as pd


METRIC_SPECS = {
    "close_return": {
        "column": "close_return",
        "two_sided": True,
        "description": "two-sided close-to-close return shock",
    },
    "intraday_range": {
        "column": "intraday_range",
        "two_sided": False,
        "description": "one-sided high-low range expansion",
    },
    "volume": {
        "column": "log_volume",
        "two_sided": False,
        "description": "one-sided volume expansion",
    },
}


def scan_daily_anomalies(
    daily_prices: pd.DataFrame,
    *,
    lookback: int = 252,
    min_history: int = 120,
    z_threshold: float = 4.0,
    empirical_p_threshold: float = 0.01,
) -> pd.DataFrame:
    """Scan daily OHLCV rows for robust return, range, and volume anomalies.

    Baselines use only prior rows for the same symbol. Return shocks are
    two-sided; range and volume shocks are one-sided high-tail tests.
    """
    prices = _prepare_daily_prices(daily_prices)
    rows: list[dict[str, object]] = []

    for symbol, group in prices.groupby("symbol", sort=True):
        group = group.sort_values("session_date").reset_index(drop=True)
        for idx in range(lookback, len(group)):
            obs = group.loc[idx]
            for metric, spec in METRIC_SPECS.items():
                hist = _clean_history(
                    group.loc[idx - lookback : idx - 1, str(spec["column"])]
                )
                if len(hist) < min_history:
                    continue
                value = obs[str(spec["column"])]
                if pd.isna(value):
                    continue

                stats = _robust_test(hist, float(value), bool(spec["two_sided"]))
                if stats is None:
                    continue
                baseline, robust_z, empirical_p = stats

                display_value = float(obs["volume"]) if metric == "volume" else float(value)
                display_baseline = (
                    float(np.expm1(baseline)) if metric == "volume" else baseline
                )
                flag = _is_flagged(
                    metric=metric,
                    robust_z=robust_z,
                    empirical_p=empirical_p,
                    z_threshold=z_threshold,
                    empirical_p_threshold=empirical_p_threshold,
                )
                rows.append(
                    {
                        "symbol": symbol,
                        "date": obs["session_date"].date().isoformat(),
                        "metric": metric,
                        "test": spec["description"],
                        "value": display_value,
                        "baseline": display_baseline,
                        "robust_z": robust_z,
                        "abs_robust_z": abs(robust_z),
                        "empirical_p": empirical_p,
                        "lookback_n": len(hist),
                        "close": float(obs["close"]),
                        "volume_ratio": (
                            display_value / display_baseline
                            if metric == "volume" and display_baseline
                            else np.nan
                        ),
                        "flag": flag,
                    }
                )

    return pd.DataFrame(rows)


def _prepare_daily_prices(daily_prices: pd.DataFrame) -> pd.DataFrame:
    required = {"session_date", "symbol", "open", "high", "low", "close", "volume"}
    missing = required - set(daily_prices.columns)
    if missing:
        raise ValueError(f"daily price frame missing columns: {sorted(missing)}")

    prices = daily_prices.copy()
    prices["session_date"] = pd.to_datetime(prices["session_date"])
    numeric_cols = ["open", "high", "low", "close", "volume"]
    for column in numeric_cols:
        prices[column] = pd.to_numeric(prices[column], errors="coerce")
    prices = prices.sort_values(["symbol", "session_date"]).reset_index(drop=True)
    prices["close_return"] = prices.groupby("symbol")["close"].pct_change()
    prices["intraday_range"] = prices["high"] / prices["low"] - 1.0
    prices["log_volume"] = np.log1p(prices["volume"].clip(lower=0))
    return prices


def _clean_history(values: pd.Series) -> pd.Series:
    return values.replace([np.inf, -np.inf], np.nan).dropna().astype(float)


def _robust_test(
    history: pd.Series,
    value: float,
    two_sided: bool,
) -> tuple[float, float, float] | None:
    median = float(history.median())
    mad = float((history - median).abs().median())
    scale = 1.4826 * mad if mad else float(history.std(ddof=1))
    if scale == 0 or pd.isna(scale):
        return None

    robust_z = float((value - median) / scale)
    if two_sided:
        distance = abs(value - median)
        empirical_p = float(((history - median).abs() >= distance).sum() + 1) / float(
            len(history) + 1
        )
    else:
        empirical_p = float((history >= value).sum() + 1) / float(len(history) + 1)
    return median, robust_z, empirical_p


def _is_flagged(
    *,
    metric: str,
    robust_z: float,
    empirical_p: float,
    z_threshold: float,
    empirical_p_threshold: float,
) -> bool:
    if empirical_p > empirical_p_threshold:
        return False
    if metric == "close_return":
        return abs(robust_z) >= z_threshold
    return robust_z >= z_threshold
