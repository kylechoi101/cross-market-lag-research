from __future__ import annotations

from dataclasses import dataclass
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.api import VAR
from statsmodels.tsa.stattools import adfuller, grangercausalitytests


@dataclass(frozen=True)
class StationarityResult:
    column: str
    adf_statistic: float
    p_value: float
    stationary: bool


@dataclass(frozen=True)
class VARLagSelection:
    selected_lag: int
    criterion: str
    aic: int | None
    bic: int | None
    hqic: int | None


@dataclass(frozen=True)
class GrangerResult:
    cause_col: str
    target_col: str
    best_lag: int
    best_p_value: float
    lag_p_values: dict[int, float]


@dataclass(frozen=True)
class ARDLResult:
    target_col: str
    coefficients: dict[str, float]
    p_values: dict[str, float]
    r_squared: float


@dataclass(frozen=True)
class DTWResult:
    lead: int
    observed_distance: float
    null_mean_distance: float
    p_value: float


@dataclass(frozen=True)
class BHResult:
    adjusted_p_values: list[float]
    rejected: list[bool]


def check_stationarity(frame: pd.DataFrame, alpha: float = 0.05) -> list[StationarityResult]:
    results: list[StationarityResult] = []
    for column in frame.columns:
        series = pd.to_numeric(frame[column], errors="coerce").dropna()
        if len(series) < 10:
            results.append(StationarityResult(column, np.nan, np.nan, False))
            continue
        stat, p_value, *_ = adfuller(series)
        results.append(StationarityResult(column, float(stat), float(p_value), p_value < alpha))
    return results


def select_var_lag_order(
    frame: pd.DataFrame,
    *,
    maxlags: int = 5,
    criterion: str = "bic",
) -> VARLagSelection:
    clean = _numeric_frame(frame)
    selected = VAR(clean).select_order(maxlags=maxlags)
    selected_lag = getattr(selected, criterion)
    if selected_lag is None or int(selected_lag) < 1:
        selected_lag = getattr(selected, "aic", 1) or 1
    selected_lag = max(1, int(selected_lag))
    return VARLagSelection(
        selected_lag=selected_lag,
        criterion=criterion,
        aic=_optional_int(selected.aic),
        bic=_optional_int(selected.bic),
        hqic=_optional_int(selected.hqic),
    )


def run_granger(
    frame: pd.DataFrame,
    *,
    cause_col: str,
    target_col: str,
    maxlag: int = 5,
) -> GrangerResult:
    clean = _numeric_frame(frame[[target_col, cause_col]])
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore",
            category=FutureWarning,
            message="verbose is deprecated*",
        )
        raw = grangercausalitytests(
            clean[[target_col, cause_col]], maxlag=maxlag, verbose=False
        )
    lag_p_values: dict[int, float] = {}
    for lag, result in raw.items():
        lag_p_values[int(lag)] = float(result[0]["ssr_ftest"][1])
    best_lag = min(lag_p_values, key=lag_p_values.get)
    return GrangerResult(
        cause_col=cause_col,
        target_col=target_col,
        best_lag=best_lag,
        best_p_value=lag_p_values[best_lag],
        lag_p_values=lag_p_values,
    )


def run_ardl(
    frame: pd.DataFrame,
    *,
    cause_col: str,
    target_col: str,
    target_lags: int = 1,
    cause_lags: tuple[int, ...] = (1,),
) -> ARDLResult:
    clean = _numeric_frame(frame[[target_col, cause_col]])
    design = pd.DataFrame(index=clean.index)
    for lag in range(1, target_lags + 1):
        design[f"{target_col}_lag_{lag}"] = clean[target_col].shift(lag)
    for lag in cause_lags:
        design[f"{cause_col}_lag_{lag}"] = clean[cause_col].shift(lag)
    y = clean[target_col]
    model_data = pd.concat([y.rename(target_col), design], axis=1).dropna()
    fitted = sm.OLS(
        model_data[target_col],
        sm.add_constant(model_data.drop(columns=[target_col])),
    ).fit(cov_type="HAC", cov_kwds={"maxlags": max(1, target_lags)})
    return ARDLResult(
        target_col=target_col,
        coefficients={k: float(v) for k, v in fitted.params.items()},
        p_values={k: float(v) for k, v in fitted.pvalues.items()},
        r_squared=float(fitted.rsquared),
    )


def dtw_lead_lag_test(
    cause: pd.Series | np.ndarray,
    target: pd.Series | np.ndarray,
    *,
    lead: int = 1,
    n_permutations: int = 500,
    random_state: int | None = None,
) -> DTWResult:
    cause_arr = np.asarray(cause, dtype=float)
    target_arr = np.asarray(target, dtype=float)
    if lead < 0:
        raise ValueError("lead must be non-negative")
    if lead:
        aligned_cause = cause_arr[:-lead]
        aligned_target = target_arr[lead:]
    else:
        aligned_cause = cause_arr
        aligned_target = target_arr
    aligned_cause = _zscore(aligned_cause)
    aligned_target = _zscore(aligned_target)
    observed = dtw_distance(aligned_cause, aligned_target)

    rng = np.random.default_rng(random_state)
    null_distances = np.empty(n_permutations)
    for i in range(n_permutations):
        permuted = rng.permutation(aligned_target)
        null_distances[i] = dtw_distance(aligned_cause, permuted)
    p_value = float((np.sum(null_distances <= observed) + 1) / (n_permutations + 1))
    return DTWResult(
        lead=lead,
        observed_distance=float(observed),
        null_mean_distance=float(null_distances.mean()),
        p_value=p_value,
    )


def dtw_distance(x: np.ndarray, y: np.ndarray) -> float:
    n = len(x)
    m = len(y)
    if n == 0 or m == 0:
        raise ValueError("DTW sequences must be non-empty")
    prev = np.full(m + 1, np.inf)
    curr = np.full(m + 1, np.inf)
    prev[0] = 0.0
    for i in range(1, n + 1):
        curr[0] = np.inf
        for j in range(1, m + 1):
            cost = abs(x[i - 1] - y[j - 1])
            curr[j] = cost + min(curr[j - 1], prev[j], prev[j - 1])
        prev, curr = curr, prev
    return float(prev[m])


def benjamini_hochberg(p_values: list[float], alpha: float = 0.05) -> BHResult:
    p = np.asarray(p_values, dtype=float)
    n = len(p)
    order = np.argsort(p)
    ordered = p[order]
    adjusted_ordered = np.empty(n)
    running_min = 1.0
    for i in range(n - 1, -1, -1):
        rank = i + 1
        running_min = min(running_min, ordered[i] * n / rank)
        adjusted_ordered[i] = running_min
    adjusted = np.empty(n)
    adjusted[order] = np.minimum(adjusted_ordered, 1.0)
    return BHResult(
        adjusted_p_values=[float(x) for x in adjusted],
        rejected=[bool(x <= alpha) for x in adjusted],
    )


def _numeric_frame(frame: pd.DataFrame) -> pd.DataFrame:
    clean = frame.apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan)
    clean = clean.dropna()
    if len(clean) < 8:
        raise ValueError("not enough observations for lead-lag model")
    return clean


def _zscore(values: np.ndarray) -> np.ndarray:
    mean = values.mean()
    std = values.std()
    if std == 0:
        return values - mean
    return (values - mean) / std


def _optional_int(value) -> int | None:
    if value is None or pd.isna(value):
        return None
    return int(value)
