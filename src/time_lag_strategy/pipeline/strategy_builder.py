"""Strategy builder — bridge between features/labels and the backtest engine.

Takes event features + labels, scores them with a signal family, computes
expected net return via expanding-window OLS (no lookahead), and produces
the strategy events DataFrame that the backtest engine consumes.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.strategy.signals import score_events


def build_strategy_events(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    signal_name: str,
    cost_bps: float = 10.0,
    min_train_window: int = 20,
    liquidity_col: str | None = None,
) -> pd.DataFrame:
    """Assemble the strategy events DataFrame required by the backtest engine.

    For each event row, this function:
    1. Computes the signal ``score`` using the named signal family.
    2. Merges realized T_t+1 returns from labels.
    3. Computes ``expected_net_return`` via expanding-window OLS prediction
       of realized return from the signal score, minus cost.  This avoids
       lookahead bias.
    4. Sets ``liquidity_ok`` and ``model_health_ok`` columns.

    Parameters
    ----------
    features : DataFrame
        Event features from ``build_event_tables()``.
    labels_t : DataFrame
        Proxy (T) labels with ``event_date``, ``proxy_symbol``, ``return_t_t_plus_1``.
    signal_name : str
        Name of the signal family to use (from SIGNAL_REGISTRY).
    cost_bps : float
        Base cost in basis points.
    min_train_window : int
        Minimum number of observations before the expanding-window model
        starts producing predictions.
    liquidity_col : str or None
        Column in features to use for liquidity filter.  If None, all events
        are assumed liquid.
    """
    if features.empty or labels_t.empty:
        return pd.DataFrame(columns=[
            "event_date", "proxy_symbol", "score", "expected_net_return",
            "realized_t_plus_1_return", "liquidity_ok", "model_health_ok",
        ])

    # Score features
    scores = score_events(features, signal_name)

    # Merge features + scores + labels
    scored = features.copy()
    scored["score"] = scores.values

    merged = scored.merge(
        labels_t[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
        on=["event_date", "proxy_symbol"],
        how="inner",
    )

    if merged.empty:
        return pd.DataFrame(columns=[
            "event_date", "proxy_symbol", "score", "expected_net_return",
            "realized_t_plus_1_return", "liquidity_ok", "model_health_ok",
        ])

    # Compute expected net return per proxy using expanding-window OLS
    result_rows: list[pd.DataFrame] = []
    for proxy_symbol, group in merged.groupby("proxy_symbol", sort=False):
        group = group.sort_values("event_date").reset_index(drop=True)
        expected = _expanding_window_expected_return(
            scores=group["score"],
            realized=group["return_t_t_plus_1"],
            cost_bps=cost_bps,
            min_train=min_train_window,
        )
        group["expected_net_return"] = expected
        result_rows.append(group)

    if not result_rows:
        return pd.DataFrame()

    out = pd.concat(result_rows, ignore_index=True)

    # Liquidity and model health flags
    if liquidity_col and liquidity_col in out.columns:
        out["liquidity_ok"] = out[liquidity_col].astype(bool)
    else:
        out["liquidity_ok"] = True
    out["model_health_ok"] = True

    out = out.rename(columns={"return_t_t_plus_1": "realized_t_plus_1_return"})

    return out[[
        "event_date", "proxy_symbol", "score", "expected_net_return",
        "realized_t_plus_1_return", "liquidity_ok", "model_health_ok",
    ]].dropna(subset=["expected_net_return"]).reset_index(drop=True)


def predict_expected_return_today(
    *,
    historical_scores: pd.Series,
    historical_returns: pd.Series,
    today_score: float,
    cost_bps: float = 10.0,
) -> float:
    """Predict expected net return for today using all available history.

    Used by the daily runner to compute expected return for a live event.
    """
    cost = cost_bps / 10_000
    clean_scores = historical_scores.dropna()
    clean_returns = historical_returns.reindex(clean_scores.index).dropna()
    common = clean_scores.index.intersection(clean_returns.index)
    if len(common) < 10:
        raise ValueError("not enough historical score/return pairs")

    x = sm.add_constant(clean_scores.loc[common].astype(float), has_constant="add")
    y = clean_returns.loc[common].astype(float)
    fit = sm.OLS(y, x).fit()
    predicted = float(fit.predict(np.array([[1.0, today_score]]))[0])
    return predicted - cost


def _expanding_window_expected_return(
    scores: pd.Series,
    realized: pd.Series,
    cost_bps: float,
    min_train: int,
) -> pd.Series:
    """Expanding-window OLS prediction of return from score, minus costs.

    For indices < min_train, expected_net_return is NaN (dropped later).
    This prevents lookahead bias: each prediction uses only past data.
    """
    n = len(scores)
    expected = pd.Series(np.nan, index=scores.index, dtype=float)
    cost = cost_bps / 10_000

    for i in range(min_train, n):
        train_x = sm.add_constant(scores.iloc[:i].astype(float), has_constant="add")
        train_y = realized.iloc[:i].astype(float)
        try:
            fit = sm.OLS(train_y, train_x).fit()
            test_x = np.array([[1.0, float(scores.iloc[i])]])
            predicted = float(fit.predict(test_x)[0])
            expected.iloc[i] = predicted - cost
        except Exception:
            continue

    return expected
