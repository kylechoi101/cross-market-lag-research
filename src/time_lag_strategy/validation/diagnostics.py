from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew


@dataclass(frozen=True)
class DSRResult:
    sharpe_ratio: float
    benchmark_sharpe: float
    probability: float
    passed: bool


@dataclass(frozen=True)
class PBOResult:
    pbo: float
    logits: list[float]
    overfit_strategy_counts: dict[str, int]


@dataclass(frozen=True)
class WhiteRealityCheckResult:
    best_model: str
    best_mean_return: float
    p_value: float
    bootstrap_max_means: list[float]


def deflated_sharpe_ratio(
    returns: pd.Series | np.ndarray,
    *,
    periods_per_year: int = 252,
    trials: int = 1,
    min_probability: float = 0.95,
) -> DSRResult:
    clean = _clean_array(returns)
    if len(clean) < 3:
        raise ValueError("at least 3 returns are required")
    mean = clean.mean()
    std = clean.std(ddof=1)
    if std == 0:
        sharpe = np.inf if mean > 0 else 0.0
    else:
        sharpe = mean / std * np.sqrt(periods_per_year)

    sr_per_period = sharpe / np.sqrt(periods_per_year)
    skewness = float(skew(clean, bias=False))
    kurt = float(kurtosis(clean, fisher=False, bias=False))
    benchmark = _expected_max_sharpe_per_period(len(clean), max(1, trials))
    denominator = np.sqrt(
        max(1e-12, 1.0 - skewness * sr_per_period + ((kurt - 1.0) / 4.0) * sr_per_period**2)
    )
    statistic = (sr_per_period - benchmark) * np.sqrt(len(clean) - 1) / denominator
    probability = float(norm.cdf(statistic))
    return DSRResult(
        sharpe_ratio=float(sharpe),
        benchmark_sharpe=float(benchmark * np.sqrt(periods_per_year)),
        probability=probability,
        passed=probability >= min_probability,
    )


def probability_of_backtest_overfitting(
    performance_matrix: pd.DataFrame,
    *,
    train_fraction: float = 0.5,
) -> PBOResult:
    if not 0 < train_fraction < 1:
        raise ValueError("train_fraction must be between 0 and 1")
    clean = performance_matrix.apply(pd.to_numeric, errors="coerce").dropna()
    n_slices = len(clean)
    train_size = int(round(n_slices * train_fraction))
    if train_size <= 0 or train_size >= n_slices:
        raise ValueError("train_fraction creates an invalid split")

    logits: list[float] = []
    overfit_counts: dict[str, int] = {}
    indices = range(n_slices)
    for train_idx_tuple in combinations(indices, train_size):
        train_idx = set(train_idx_tuple)
        test_idx = [idx for idx in indices if idx not in train_idx]
        train = clean.iloc[list(train_idx)]
        test = clean.iloc[test_idx]
        best_strategy = train.mean().idxmax()
        test_ranks = test.mean().rank(method="average")
        percentile = float(test_ranks[best_strategy] / len(test_ranks))
        percentile = min(max(percentile, 1e-6), 1 - 1e-6)
        logit = float(np.log(percentile / (1 - percentile)))
        logits.append(logit)
        if logit < 0:
            overfit_counts[best_strategy] = overfit_counts.get(best_strategy, 0) + 1

    pbo = float(np.mean(np.array(logits) < 0))
    return PBOResult(pbo=pbo, logits=logits, overfit_strategy_counts=overfit_counts)


def white_reality_check(
    strategy_returns: pd.DataFrame,
    *,
    n_bootstrap: int = 1000,
    random_state: int | None = None,
) -> WhiteRealityCheckResult:
    clean = strategy_returns.apply(pd.to_numeric, errors="coerce").dropna()
    if clean.empty:
        raise ValueError("strategy_returns must not be empty")
    observed_means = clean.mean()
    best_model = str(observed_means.idxmax())
    best_mean = float(observed_means[best_model])
    centered = clean - observed_means

    rng = np.random.default_rng(random_state)
    bootstrap_max = np.empty(n_bootstrap)
    values = centered.to_numpy()
    n_obs = len(centered)
    for i in range(n_bootstrap):
        sample_idx = rng.integers(0, n_obs, size=n_obs)
        bootstrap_max[i] = values[sample_idx].mean(axis=0).max()
    p_value = float((np.sum(bootstrap_max >= best_mean) + 1) / (n_bootstrap + 1))
    return WhiteRealityCheckResult(
        best_model=best_model,
        best_mean_return=best_mean,
        p_value=p_value,
        bootstrap_max_means=[float(x) for x in bootstrap_max],
    )


def _clean_array(values: pd.Series | np.ndarray) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    arr = arr[np.isfinite(arr)]
    if arr.size == 0:
        raise ValueError("returns must contain at least one finite value")
    return arr


def _expected_max_sharpe_per_period(n_obs: int, trials: int) -> float:
    if trials <= 1:
        return 0.0
    # Expected max of independent standard-normal trials, scaled to per-period SR.
    quantile = (trials - 0.375) / (trials + 0.25)
    return float(norm.ppf(quantile) / np.sqrt(n_obs - 1))
