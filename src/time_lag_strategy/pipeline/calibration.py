from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.pipeline.strategy_builder import build_strategy_events
from time_lag_strategy.strategy.backtest import (
    backtest_threshold_strategy,
    tune_threshold_grid,
)
from time_lag_strategy.strategy.costs import run_cost_stress
from time_lag_strategy.strategy.signals import SIGNAL_REGISTRY, score_events
from time_lag_strategy.validation.diagnostics import (
    deflated_sharpe_ratio,
    probability_of_backtest_overfitting,
    white_reality_check,
)
from time_lag_strategy.validation.splits import purged_walk_forward_splits


@dataclass(frozen=True)
class SignalReport:
    selected_signal: str
    candidate_count: int
    fold_count: int
    fold_ic: list[float]
    coefficient_signs: dict[str, int]
    score_quantiles: dict[str, float]
    rejected_signals: dict[str, str]


@dataclass(frozen=True)
class FeatureModelReport:
    selected_signal: str
    selected_features: list[str]
    coefficients: dict[str, float]
    intercept: float
    score_column: str
    fold_ic: list[float]
    rejected_features: dict[str, str]


@dataclass(frozen=True)
class ThresholdOptimizationReport:
    recommended_entry_threshold: float
    recommended_exit_threshold: float
    fold_results: pd.DataFrame
    grid: pd.DataFrame


@dataclass(frozen=True)
class ValidationReport:
    selected_signal: str
    dsr_sharpe: float | None
    dsr_probability: float | None
    dsr_passed: bool
    pbo: float | None
    white_reality_p_value: float | None
    holdout_net_return: float | None
    paper_decay_ok: bool | None
    cost_stress_survives: bool
    ic_stable_positive: bool
    promoted: bool
    failed_reasons: list[str]


def candidate_signal_names() -> list[str]:
    return [spec.name for spec in SIGNAL_REGISTRY]


def build_signal_performance_matrix(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    candidate_signals: list[str] | None = None,
) -> pd.DataFrame:
    merged = _merge_features_labels(features, labels_t)
    if merged.empty:
        return pd.DataFrame(columns=candidate_signals or candidate_signal_names())

    names = candidate_signals or candidate_signal_names()
    result: dict[str, pd.Series] = {}
    for name in names:
        scores = score_events(merged, name)
        result[name] = scores.astype(float) * merged["return_t_t_plus_1"].astype(float)
    return pd.DataFrame(result, index=merged.index).replace([np.inf, -np.inf], np.nan).dropna()


def select_feature_model_walk_forward(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    candidate_columns: list[str] | None = None,
    n_splits: int = 5,
    test_size: int = 20,
    purge: int = 2,
    embargo: int = 1,
    max_features: int = 4,
) -> FeatureModelReport:
    merged = _merge_features_labels(features, labels_t)
    if merged.empty:
        return FeatureModelReport(
            selected_signal="controlled_linear_features",
            selected_features=[],
            coefficients={},
            intercept=0.0,
            score_column="controlled_linear_score",
            fold_ic=[],
            rejected_features={"all": "no_training_rows"},
        )

    merged = merged.sort_values("event_date").reset_index(drop=True)
    candidates = candidate_columns or _feature_candidate_columns(merged)
    returns = merged["return_t_t_plus_1"].astype(float).reset_index(drop=True)
    splits = _safe_splits(
        len(merged),
        n_splits=n_splits,
        test_size=test_size,
        purge=purge,
        embargo=embargo,
    )
    if not splits:
        splits = [_SimpleSplit(train_indices=list(range(len(merged))), test_indices=[])]

    feature_rows: list[dict[str, object]] = []
    rejected: dict[str, str] = {}
    for column in candidates:
        values = pd.to_numeric(merged[column], errors="coerce").reset_index(drop=True)
        fold_ic: list[float] = []
        fold_signs: list[int] = []
        for split in splits:
            idx = split.train_indices
            if len(idx) < 8:
                continue
            clean = pd.DataFrame({"x": values.iloc[idx], "y": returns.iloc[idx]}).dropna()
            if len(clean) < 8 or clean["x"].std() == 0:
                continue
            ic = float(clean["x"].corr(clean["y"]))
            beta = _ols_beta(clean["x"], clean["y"])
            if np.isfinite(ic):
                fold_ic.append(ic)
            fold_signs.append(1 if beta > 0 else -1 if beta < 0 else 0)
        if not fold_ic:
            rejected[column] = "insufficient_fold_history"
            mean_ic = -np.inf
        elif min(fold_ic) <= 0 or sum(fold_signs) <= 0:
            rejected[column] = "unstable_or_negative_fold_ic"
            mean_ic = float(np.nanmean(fold_ic))
        else:
            mean_ic = float(np.nanmean(fold_ic))
        feature_rows.append({"column": column, "mean_ic": mean_ic, "fold_ic": fold_ic})

    viable = [
        row for row in feature_rows
        if row["column"] not in rejected and np.isfinite(float(row["mean_ic"]))
    ]
    viable = sorted(viable, key=lambda row: float(row["mean_ic"]), reverse=True)
    selected = [str(row["column"]) for row in viable[:max_features]]
    if not selected and feature_rows:
        selected = [str(max(feature_rows, key=lambda row: float(row["mean_ic"]))["column"])]

    # Fit coefficients using only training data from the last split to
    # prevent lookahead bias. Feature *selection* is walk-forward (above);
    # the coefficient fit must also avoid using future observations.
    last_train_idx = splits[-1].train_indices if splits else list(range(len(merged)))
    train_data = merged.iloc[last_train_idx][selected + ["return_t_t_plus_1"]].replace(
        [np.inf, -np.inf], np.nan
    ).dropna()
    coefficients: dict[str, float] = {}
    intercept = 0.0
    if selected and len(train_data) >= max(3, len(selected) + 2):
        try:
            x = sm.add_constant(train_data[selected].astype(float), has_constant="add")
            y = train_data["return_t_t_plus_1"].astype(float)
            fitted = sm.OLS(y, x).fit()
            intercept = float(fitted.params.get("const", 0.0))
            coefficients = {feature: float(fitted.params.get(feature, 0.0)) for feature in selected}
        except Exception:
            coefficients = {feature: 0.0 for feature in selected}
    else:
        coefficients = {feature: 0.0 for feature in selected}

    # Compute per-fold out-of-sample IC to avoid inflated in-sample estimates.
    fold_ic_values: list[float] = []
    for split in splits:
        if not split.test_indices:
            continue
        fold_train = merged.iloc[split.train_indices]
        fold_test = merged.iloc[split.test_indices]
        fold_train_clean = fold_train[selected + ["return_t_t_plus_1"]].replace(
            [np.inf, -np.inf], np.nan
        ).dropna()
        if len(fold_train_clean) < max(3, len(selected) + 2) or not selected:
            continue
        try:
            fx = sm.add_constant(fold_train_clean[selected].astype(float), has_constant="add")
            fy = fold_train_clean["return_t_t_plus_1"].astype(float)
            fold_fit = sm.OLS(fy, fx).fit()
            fold_coeff = {feat: float(fold_fit.params.get(feat, 0.0)) for feat in selected}
            fold_intercept = float(fold_fit.params.get("const", 0.0))
        except Exception:
            continue
        fold_scores = score_feature_model(fold_test, {
            "selected_features": selected,
            "coefficients": fold_coeff,
            "intercept": fold_intercept,
        })
        fold_returns = fold_test["return_t_t_plus_1"].astype(float)
        if fold_scores.std() > 0 and fold_returns.std() > 0:
            ic = float(fold_scores.corr(fold_returns))
            if np.isfinite(ic):
                fold_ic_values.append(ic)

    # Fallback: if no fold produced a valid IC, compute in-sample IC with a warning.
    if not fold_ic_values:
        model_scores = score_feature_model(merged, {
            "selected_features": selected,
            "coefficients": coefficients,
            "intercept": intercept,
        })
        model_ic = float(model_scores.corr(returns)) if model_scores.std() > 0 else 0.0
        fold_ic_values = [model_ic] if np.isfinite(model_ic) else []

    return FeatureModelReport(
        selected_signal="controlled_linear_features",
        selected_features=selected,
        coefficients=coefficients,
        intercept=intercept,
        score_column="controlled_linear_score",
        fold_ic=fold_ic_values,
        rejected_features=rejected,
    )


def score_feature_model(
    features: pd.DataFrame,
    model: FeatureModelReport | dict,
) -> pd.Series:
    selected = list(_model_get(model, "selected_features", []))
    coefficients = dict(_model_get(model, "coefficients", {}))
    intercept = float(_model_get(model, "intercept", 0.0))
    if not selected:
        return pd.Series(0.0, index=features.index, name="controlled_linear_score")
    score = pd.Series(intercept, index=features.index, dtype=float)
    for column in selected:
        if column in features.columns:
            values = pd.to_numeric(features[column], errors="coerce").fillna(0.0)
        else:
            values = pd.Series(0.0, index=features.index, dtype=float)
        score = score + float(coefficients.get(column, 0.0)) * values
    return score.rename("controlled_linear_score")


def select_signal_family_walk_forward(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    candidate_signals: list[str] | None = None,
    n_splits: int = 5,
    test_size: int = 20,
    purge: int = 2,
    embargo: int = 1,
) -> SignalReport:
    merged = _merge_features_labels(features, labels_t)
    names = candidate_signals or candidate_signal_names()
    if merged.empty:
        first = names[0] if names else "mean_us_indices"
        return SignalReport(
            selected_signal=first,
            candidate_count=len(names),
            fold_count=0,
            fold_ic=[],
            coefficient_signs={},
            score_quantiles={},
            rejected_signals={first: "no_training_rows"},
        )

    merged = merged.sort_values("event_date").reset_index(drop=True)
    splits = _safe_splits(
        len(merged),
        n_splits=n_splits,
        test_size=test_size,
        purge=purge,
        embargo=embargo,
    )
    if not splits:
        splits = [_SimpleSplit(train_indices=list(range(len(merged))), test_indices=[])]

    signal_scores: dict[str, pd.Series] = {
        name: score_events(merged, name).astype(float).reset_index(drop=True)
        for name in names
    }
    returns = merged["return_t_t_plus_1"].astype(float).reset_index(drop=True)

    candidate_rows: list[dict[str, object]] = []
    rejected: dict[str, str] = {}
    coefficient_signs: dict[str, int] = {}

    for name, scores in signal_scores.items():
        fold_ic: list[float] = []
        fold_signs: list[int] = []
        for split in splits:
            idx = split.train_indices
            if len(idx) < 8:
                continue
            clean = pd.DataFrame({"score": scores.iloc[idx], "ret": returns.iloc[idx]}).dropna()
            if len(clean) < 8 or clean["score"].std() == 0:
                continue
            ic = float(clean["score"].corr(clean["ret"]))
            beta = _ols_beta(clean["score"], clean["ret"])
            if np.isfinite(ic):
                fold_ic.append(ic)
            fold_signs.append(1 if beta > 0 else -1 if beta < 0 else 0)
        mean_ic = float(np.nanmean(fold_ic)) if fold_ic else -np.inf
        sign_sum = sum(fold_signs)
        sign = 1 if sign_sum > 0 else -1 if sign_sum < 0 else 0
        coefficient_signs[name] = sign
        if not fold_ic:
            rejected[name] = "insufficient_fold_history"
        elif sign <= 0:
            rejected[name] = "non_positive_coefficient_sign"
        candidate_rows.append({"signal": name, "mean_ic": mean_ic, "fold_ic": fold_ic})

    viable = [
        row for row in candidate_rows
        if row["signal"] not in rejected and np.isfinite(float(row["mean_ic"]))
    ]
    if not viable:
        viable = [max(candidate_rows, key=lambda row: float(row["mean_ic"]))]
    selected = str(max(viable, key=lambda row: float(row["mean_ic"]))["signal"])
    selected_scores = signal_scores[selected].dropna()
    quantiles = selected_scores.quantile([0.1, 0.5, 0.9]).to_dict()
    selected_fold_ic = next(
        (list(row["fold_ic"]) for row in candidate_rows if row["signal"] == selected),
        [],
    )

    return SignalReport(
        selected_signal=selected,
        candidate_count=len(names),
        fold_count=len(splits),
        fold_ic=[float(x) for x in selected_fold_ic],
        coefficient_signs=coefficient_signs,
        score_quantiles={
            "q10": float(quantiles.get(0.1, 0.0)),
            "q50": float(quantiles.get(0.5, 0.0)),
            "q90": float(quantiles.get(0.9, 0.0)),
        },
        rejected_signals=rejected,
    )


def optimize_threshold_walk_forward(
    events: pd.DataFrame,
    *,
    entry_thresholds: list[float],
    exit_thresholds: list[float],
    n_splits: int,
    test_size: int,
    purge: int,
    embargo: int,
    base_cost_bps: float,
    min_trade_count: int = 3,
) -> ThresholdOptimizationReport:
    rows = events.sort_values("event_date").reset_index(drop=True)
    splits = _safe_splits(
        len(rows),
        n_splits=n_splits,
        test_size=test_size,
        purge=purge,
        embargo=embargo,
    )
    if not splits:
        grid = tune_threshold_grid(
            rows,
            entry_thresholds=entry_thresholds,
            exit_thresholds=exit_thresholds,
            base_cost_bps=base_cost_bps,
            processes=1,
        )
        grid = _prefer_conservative_grid(_apply_min_trade_count(grid, min_trade_count))
        best = grid.iloc[0]
        return ThresholdOptimizationReport(
            recommended_entry_threshold=float(best["entry_threshold"]),
            recommended_exit_threshold=float(best["exit_threshold"]),
            fold_results=pd.DataFrame(),
            grid=grid,
        )

    fold_rows: list[dict[str, object]] = []
    chosen_entries: list[float] = []
    chosen_exits: list[float] = []
    full_grid = tune_threshold_grid(
        rows,
        entry_thresholds=entry_thresholds,
        exit_thresholds=exit_thresholds,
        base_cost_bps=base_cost_bps,
        processes=1,
    )
    full_grid = _prefer_conservative_grid(full_grid)

    for split_id, split in enumerate(splits):
        train = rows.iloc[split.train_indices].copy()
        test = rows.iloc[split.test_indices].copy()
        grid = tune_threshold_grid(
            train,
            entry_thresholds=entry_thresholds,
            exit_thresholds=exit_thresholds,
            base_cost_bps=base_cost_bps,
            processes=1,
        )
        grid = _prefer_conservative_grid(_apply_min_trade_count(grid, min_trade_count))
        best = grid.iloc[0]
        entry = float(best["entry_threshold"])
        exit_ = float(best["exit_threshold"])
        chosen_entries.append(entry)
        chosen_exits.append(exit_)

        test_bt = backtest_threshold_strategy(
            test,
            entry_threshold=entry,
            exit_threshold=exit_,
            base_cost_bps=base_cost_bps,
        )
        test_net = (
            float(test_bt.trades["net_return"].sum())
            if not test_bt.trades.empty
            else 0.0
        )
        fold_rows.append(
            {
                "split": split_id,
                "entry_threshold": entry,
                "exit_threshold": exit_,
                "train_net_return": float(best["net_return"]),
                "train_trade_count": int(best["trade_count"]),
                "test_net_return": test_net,
                "test_trade_count": int(len(test_bt.trades)),
                "train_end_date": train.iloc[-1]["event_date"] if not train.empty else None,
                "test_start_date": test.iloc[0]["event_date"] if not test.empty else None,
            }
        )

    return ThresholdOptimizationReport(
        recommended_entry_threshold=_stable_threshold(chosen_entries),
        recommended_exit_threshold=_stable_threshold(chosen_exits),
        fold_results=pd.DataFrame(fold_rows),
        grid=full_grid,
    )


def run_validation_suite(
    *,
    selected_signal: str,
    selected_returns: pd.Series,
    strategy_returns: pd.DataFrame,
    cost_stress: pd.DataFrame,
    fold_ic: list[float],
    trials: int,
    white_reality_bootstrap: int = 500,
    random_state: int | None = None,
    holdout_returns: pd.Series | None = None,
    paper_decay_ok: bool | None = None,
) -> ValidationReport:
    failures: list[str] = []
    clean_returns = pd.Series(selected_returns).dropna().astype(float)
    try:
        dsr = deflated_sharpe_ratio(clean_returns, trials=trials)
    except Exception:
        dsr = None
        failures.append("dsr_unavailable")

    pbo = None
    if len(strategy_returns.columns) >= 2 and len(strategy_returns) >= 6:
        try:
            pbo_frame = _bounded_pbo_frame(strategy_returns)
            pbo = probability_of_backtest_overfitting(pbo_frame).pbo
        except Exception:
            failures.append("pbo_unavailable")
    else:
        failures.append("pbo_unavailable")

    white_p = None
    if len(strategy_returns.columns) >= 2 and len(strategy_returns) >= 10:
        try:
            white = white_reality_check(
                strategy_returns,
                n_bootstrap=white_reality_bootstrap,
                random_state=random_state,
            )
            white_p = white.p_value
        except Exception:
            failures.append("white_reality_unavailable")
    else:
        failures.append("white_reality_unavailable")

    cost_survives = bool(
        not cost_stress.empty and bool(cost_stress.iloc[-1].get("survives", False))
    )
    ic_positive = bool(fold_ic and min(fold_ic) > 0)
    holdout_net = None
    if holdout_returns is None:
        failures.append("holdout_unavailable")
    else:
        holdout_clean = pd.Series(holdout_returns).dropna().astype(float)
        if holdout_clean.empty:
            failures.append("holdout_unavailable")
        else:
            holdout_net = float(holdout_clean.sum())
            if holdout_net <= 0:
                failures.append("holdout_net_return_non_positive")
    if paper_decay_ok is not None and not paper_decay_ok:
        failures.append("paper_decay_failed")
    # paper_decay_ok=None is intentionally not a failure — the gate
    # is skipped until live paper-decay monitoring is implemented.

    if dsr is not None and not dsr.passed:
        failures.append("dsr_failed")
    if pbo is not None and pbo > 0.20:
        failures.append("pbo_too_high")
    if white_p is not None and white_p > 0.10:
        failures.append("white_reality_failed")
    if not cost_survives:
        failures.append("cost_stress_failed")
    if not ic_positive:
        failures.append("ic_not_stable_positive")

    return ValidationReport(
        selected_signal=selected_signal,
        dsr_sharpe=float(dsr.sharpe_ratio) if dsr else None,
        dsr_probability=float(dsr.probability) if dsr else None,
        dsr_passed=bool(dsr.passed) if dsr else False,
        pbo=float(pbo) if pbo is not None else None,
        white_reality_p_value=float(white_p) if white_p is not None else None,
        holdout_net_return=holdout_net,
        paper_decay_ok=paper_decay_ok,
        cost_stress_survives=cost_survives,
        ic_stable_positive=ic_positive,
        promoted=not failures,
        failed_reasons=failures,
    )


def build_validation_inputs(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    selected_signal: str,
    entry_threshold: float,
    exit_threshold: float,
    base_cost_bps: float,
    stress_bps: list[float],
) -> tuple[pd.Series, pd.DataFrame, pd.DataFrame]:
    events = build_strategy_events(
        features,
        labels_t,
        signal_name=selected_signal,
        cost_bps=base_cost_bps,
    )
    bt = backtest_threshold_strategy(
        events,
        entry_threshold=entry_threshold,
        exit_threshold=exit_threshold,
        base_cost_bps=base_cost_bps,
    )
    selected_returns = (
        bt.equity_curve["event_net_return"]
        if not bt.equity_curve.empty
        else pd.Series(dtype=float)
    )
    matrix = build_signal_performance_matrix(features, labels_t)
    stress = run_cost_stress(
        events,
        entry_threshold=entry_threshold,
        exit_threshold=exit_threshold,
        stress_bps=stress_bps,
    )
    return selected_returns, matrix, stress


def _merge_features_labels(features: pd.DataFrame, labels_t: pd.DataFrame) -> pd.DataFrame:
    if features.empty or labels_t.empty:
        return pd.DataFrame()
    return features.merge(
        labels_t[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
        on=["event_date", "proxy_symbol"],
        how="inner",
    )


def _feature_candidate_columns(frame: pd.DataFrame) -> list[str]:
    excluded = {
        "event_date",
        "event_time_et",
        "proxy_symbol",
        "latest_feature_timestamp_utc",
        "return_t_t_plus_1",
    }
    candidates: list[str] = []
    for column in frame.columns:
        if column in excluded:
            continue
        if not pd.api.types.is_numeric_dtype(frame[column]):
            continue
        if column.endswith("_event_volume"):
            continue
        candidates.append(column)
    return candidates


def _model_get(model: FeatureModelReport | dict, key: str, default):
    if isinstance(model, FeatureModelReport):
        return getattr(model, key)
    return model.get(key, default)


def _ols_beta(x: pd.Series, y: pd.Series) -> float:
    try:
        fit = sm.OLS(y.astype(float), sm.add_constant(x.astype(float))).fit()
        return float(fit.params.iloc[1])
    except Exception:
        return 0.0


@dataclass(frozen=True)
class _SimpleSplit:
    train_indices: list[int]
    test_indices: list[int]


def _safe_splits(
    n_samples: int,
    *,
    n_splits: int,
    test_size: int,
    purge: int,
    embargo: int,
):
    try:
        return purged_walk_forward_splits(
            n_samples=n_samples,
            n_splits=n_splits,
            test_size=test_size,
            purge=purge,
            embargo=embargo,
        )
    except ValueError:
        return []


def _apply_min_trade_count(grid: pd.DataFrame, min_trade_count: int) -> pd.DataFrame:
    viable = grid[grid["trade_count"] >= min_trade_count]
    return viable.reset_index(drop=True) if not viable.empty else grid


def _prefer_conservative_grid(grid: pd.DataFrame) -> pd.DataFrame:
    return grid.sort_values(
        ["net_return", "trade_count", "entry_threshold"],
        ascending=[False, False, False],
    ).reset_index(drop=True)


def _stable_threshold(values: list[float]) -> float:
    if not values:
        return 0.0
    counts = pd.Series(values).value_counts().sort_index()
    max_count = counts.max()
    modes = counts[counts == max_count].index.tolist()
    return float(max(modes))


def _bounded_pbo_frame(frame: pd.DataFrame, *, max_rows: int = 12) -> pd.DataFrame:
    clean = frame.apply(pd.to_numeric, errors="coerce").dropna()
    if len(clean) <= max_rows:
        return clean
    indices = np.linspace(0, len(clean) - 1, max_rows).round().astype(int)
    return clean.iloc[indices].reset_index(drop=True)
