"""Coupling scanner — iterate all universe pairs and test for lead-lag coupling.

Runs Granger, ARDL, DTW, and volatility tests for each (A, T) pair,
applies BH correction across all tests, and reports which pairs are coupled.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.model.leadlag import (
    benjamini_hochberg,
    dtw_lead_lag_test,
    run_ardl,
    run_granger,
)
from time_lag_strategy.model.volatility import fit_arx_garch


@dataclass(frozen=True)
class PairCouplingResult:
    proxy_symbol: str
    market: str
    cause_column: str
    sample_count: int
    # Core signed coupling evidence
    a_to_t_p_value: float
    a_to_t_beta: float
    a_to_t_ic: float
    a_to_t_stable_positive: bool
    a_to_b_p_value: float
    a_to_b_beta: float
    a_to_b_ic: float
    a_to_b_stable_positive: bool
    # A → T coupling (tradability)
    granger_p_value: float
    granger_lag: int
    ardl_cause_p_value: float
    ardl_cause_coeff: float
    dtw_p_value: float
    # A → B coupling (economic) — may be NaN if no B labels
    granger_b_p_value: float
    # Volatility
    volatility_converged: bool
    # After BH correction
    bh_granger_p: float
    bh_ardl_p: float
    bh_dtw_p: float
    bh_a_to_t_p: float
    bh_a_to_b_p: float
    # Verdict
    coupled: bool
    stability_note: str
    rejection_reasons: list[str]


@dataclass(frozen=True)
class CouplingReport:
    pairs: list[PairCouplingResult]
    raw_p_values: list[float]
    bh_rejected: list[bool]

    @property
    def coupled_proxies(self) -> list[str]:
        return [p.proxy_symbol for p in self.pairs if p.coupled]

    def summary(self) -> str:
        lines = ["=== Coupling Scan Results ==="]
        for p in self.pairs:
            status = "✅ COUPLED" if p.coupled else "❌ NOT COUPLED"
            lines.append(
                f"  {p.proxy_symbol} ({p.market}): {status}  "
                f"[Granger p={p.bh_granger_p:.4f}, "
                f"ARDL p={p.bh_ardl_p:.4f}, "
                f"DTW p={p.bh_dtw_p:.4f}]"
            )
        lines.append(f"\nCoupled: {self.coupled_proxies or 'none'}")
        return "\n".join(lines)


def scan_couplings(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    us_signal_col: str,
    proxy_symbols: list[str],
    foreign_market_by_proxy: dict[str, str],
    labels_b: pd.DataFrame | None = None,
    alpha: float = 0.05,
    maxlag: int = 5,
    dtw_permutations: int = 500,
    min_samples: int = 30,
) -> CouplingReport:
    """Run coupling tests for every proxy in the universe.

    Parameters
    ----------
    features : DataFrame
        Event-level features with at least ``us_signal_col`` and ``proxy_symbol``.
    labels_t : DataFrame
        Proxy (T) labels with ``event_date``, ``proxy_symbol``, ``return_t_t_plus_1``.
    us_signal_col : str
        Name of the feature column representing the US signal (e.g.
        ``"QQQ_intraday_return_to_event"``).
    proxy_symbols : list[str]
        Proxy symbols to scan.
    foreign_market_by_proxy : dict[str, str]
        Map proxy → market name.
    labels_b : DataFrame or None
        Foreign (B) labels with ``event_date``, ``proxy_symbol``, ``return_b_t_plus_1``.
    alpha : float
        Significance level for BH correction.
    maxlag : int
        Max lag for Granger and ARDL.
    dtw_permutations : int
        Number of DTW permutation samples.
    """
    pair_results: list[PairCouplingResult] = []
    all_p_values: list[float] = []
    core_p_values: list[float] = []

    for proxy_symbol in proxy_symbols:
        market = foreign_market_by_proxy.get(proxy_symbol, "Unknown")

        # Merge features + T labels for this proxy
        proxy_features = features[features["proxy_symbol"] == proxy_symbol].copy()
        proxy_t = labels_t[labels_t["proxy_symbol"] == proxy_symbol].copy()

        if proxy_features.empty or proxy_t.empty:
            pair_results.append(_empty_result(proxy_symbol, market))
            all_p_values.extend([1.0, 1.0, 1.0])
            core_p_values.extend([1.0, 1.0])
            continue

        merged = proxy_features.merge(
            proxy_t[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
            on=["event_date", "proxy_symbol"],
            how="inner",
        )

        if len(merged) < min_samples or us_signal_col not in merged.columns:
            pair_results.append(_empty_result(proxy_symbol, market))
            all_p_values.extend([1.0, 1.0, 1.0])
            core_p_values.extend([1.0, 1.0])
            continue

        cause = merged[us_signal_col].astype(float)
        target = merged["return_t_t_plus_1"].astype(float)
        analysis = pd.DataFrame({"cause": cause.values, "target": target.values}).dropna()

        if len(analysis) < min_samples:
            pair_results.append(_empty_result(proxy_symbol, market))
            all_p_values.extend([1.0, 1.0, 1.0])
            core_p_values.extend([1.0, 1.0])
            continue

        a_to_t = _signed_hac_evidence(analysis["cause"], analysis["target"])

        # --- Granger ---
        try:
            granger = run_granger(
                analysis, cause_col="cause", target_col="target", maxlag=maxlag
            )
            granger_p = granger.best_p_value
            granger_lag = granger.best_lag
        except Exception:
            granger_p, granger_lag = 1.0, 0

        # --- ARDL ---
        try:
            ardl = run_ardl(
                analysis, cause_col="cause", target_col="target",
                target_lags=1, cause_lags=(1,),
            )
            ardl_p = ardl.p_values.get("cause_lag_1", 1.0)
            ardl_coeff = ardl.coefficients.get("cause_lag_1", 0.0)
        except Exception:
            ardl_p, ardl_coeff = 1.0, 0.0

        # --- DTW ---
        try:
            dtw = dtw_lead_lag_test(
                analysis["cause"].values, analysis["target"].values,
                lead=1, n_permutations=dtw_permutations, random_state=42,
            )
            dtw_p = dtw.p_value
        except Exception:
            dtw_p = 1.0

        # --- Volatility ---
        try:
            vol = fit_arx_garch(
                analysis["target"],
                exog=pd.DataFrame({"cause": analysis["cause"].values}),
            )
            vol_converged = vol.converged
        except Exception:
            vol_converged = False

        # --- A → B (if available) ---
        granger_b_p = np.nan
        a_to_b = _empty_signed_evidence()
        if labels_b is not None:
            proxy_b = labels_b[labels_b["proxy_symbol"] == proxy_symbol]
            if not proxy_b.empty:
                merged_b = proxy_features.merge(
                    proxy_b[["event_date", "proxy_symbol", "return_b_t_plus_1"]],
                    on=["event_date", "proxy_symbol"],
                    how="inner",
                )
                if len(merged_b) >= min_samples and us_signal_col in merged_b.columns:
                    b_analysis = pd.DataFrame({
                        "cause": merged_b[us_signal_col].astype(float).values,
                        "target": merged_b["return_b_t_plus_1"].astype(float).values,
                    }).dropna()
                    if len(b_analysis) >= min_samples:
                        a_to_b = _signed_hac_evidence(
                            b_analysis["cause"], b_analysis["target"]
                        )
                        try:
                            granger_b = run_granger(
                                b_analysis, cause_col="cause", target_col="target", maxlag=maxlag
                            )
                            granger_b_p = granger_b.best_p_value
                        except Exception:
                            pass

        all_p_values.extend([granger_p, ardl_p, dtw_p])
        core_p_values.extend([a_to_t["p_value"], a_to_b["p_value"]])
        pair_results.append(PairCouplingResult(
            proxy_symbol=proxy_symbol,
            market=market,
            cause_column=us_signal_col,
            sample_count=len(analysis),
            a_to_t_p_value=a_to_t["p_value"],
            a_to_t_beta=a_to_t["beta"],
            a_to_t_ic=a_to_t["ic"],
            a_to_t_stable_positive=bool(a_to_t["stable_positive"]),
            a_to_b_p_value=a_to_b["p_value"],
            a_to_b_beta=a_to_b["beta"],
            a_to_b_ic=a_to_b["ic"],
            a_to_b_stable_positive=bool(a_to_b["stable_positive"]),
            granger_p_value=granger_p,
            granger_lag=granger_lag,
            ardl_cause_p_value=ardl_p,
            ardl_cause_coeff=ardl_coeff,
            dtw_p_value=dtw_p,
            granger_b_p_value=granger_b_p,
            volatility_converged=vol_converged,
            bh_granger_p=granger_p,  # placeholder, updated below
            bh_ardl_p=ardl_p,
            bh_dtw_p=dtw_p,
            bh_a_to_t_p=a_to_t["p_value"],
            bh_a_to_b_p=a_to_b["p_value"],
            coupled=False,  # placeholder
            stability_note="pending",
            rejection_reasons=[],
        ))

    # --- BH correction across all p-values ---
    if not all_p_values:
        return CouplingReport(pairs=[], raw_p_values=[], bh_rejected=[])

    bh = benjamini_hochberg(all_p_values, alpha=alpha)
    core_bh = benjamini_hochberg(core_p_values, alpha=alpha)

    # Re-assign BH-adjusted p-values and coupling verdict
    corrected_pairs: list[PairCouplingResult] = []
    for i, pair in enumerate(pair_results):
        base_idx = i * 3
        if base_idx + 2 >= len(bh.adjusted_p_values):
            corrected_pairs.append(pair)
            continue

        bh_granger = bh.adjusted_p_values[base_idx]
        bh_ardl = bh.adjusted_p_values[base_idx + 1]
        bh_dtw = bh.adjusted_p_values[base_idx + 2]
        core_idx = i * 2
        bh_a_to_t = core_bh.adjusted_p_values[core_idx] if core_idx < len(core_bh.adjusted_p_values) else 1.0
        bh_a_to_b = core_bh.adjusted_p_values[core_idx + 1] if core_idx + 1 < len(core_bh.adjusted_p_values) else 1.0

        reasons = _rejection_reasons(
            pair,
            alpha=alpha,
            bh_a_to_t=bh_a_to_t,
            bh_a_to_b=bh_a_to_b,
            bh_granger=bh_granger,
            bh_ardl=bh_ardl,
            bh_dtw=bh_dtw,
            min_samples=min_samples,
            labels_b_required=labels_b is not None,
        )
        stability_note = "stable_positive" if not reasons else "rejected"

        coupled = (
            not reasons
            and pair.volatility_converged
        )

        corrected_pairs.append(PairCouplingResult(
            proxy_symbol=pair.proxy_symbol,
            market=pair.market,
            cause_column=pair.cause_column,
            sample_count=pair.sample_count,
            a_to_t_p_value=pair.a_to_t_p_value,
            a_to_t_beta=pair.a_to_t_beta,
            a_to_t_ic=pair.a_to_t_ic,
            a_to_t_stable_positive=pair.a_to_t_stable_positive,
            a_to_b_p_value=pair.a_to_b_p_value,
            a_to_b_beta=pair.a_to_b_beta,
            a_to_b_ic=pair.a_to_b_ic,
            a_to_b_stable_positive=pair.a_to_b_stable_positive,
            granger_p_value=pair.granger_p_value,
            granger_lag=pair.granger_lag,
            ardl_cause_p_value=pair.ardl_cause_p_value,
            ardl_cause_coeff=pair.ardl_cause_coeff,
            dtw_p_value=pair.dtw_p_value,
            granger_b_p_value=pair.granger_b_p_value,
            volatility_converged=pair.volatility_converged,
            bh_granger_p=bh_granger,
            bh_ardl_p=bh_ardl,
            bh_dtw_p=bh_dtw,
            bh_a_to_t_p=bh_a_to_t,
            bh_a_to_b_p=bh_a_to_b,
            coupled=coupled,
            stability_note=stability_note,
            rejection_reasons=reasons,
        ))

    return CouplingReport(
        pairs=corrected_pairs,
        raw_p_values=all_p_values,
        bh_rejected=bh.rejected,
    )


def _empty_result(proxy: str, market: str) -> PairCouplingResult:
    return PairCouplingResult(
        proxy_symbol=proxy,
        market=market,
        cause_column="",
        sample_count=0,
        a_to_t_p_value=1.0,
        a_to_t_beta=0.0,
        a_to_t_ic=0.0,
        a_to_t_stable_positive=False,
        a_to_b_p_value=1.0,
        a_to_b_beta=0.0,
        a_to_b_ic=0.0,
        a_to_b_stable_positive=False,
        granger_p_value=1.0,
        granger_lag=0,
        ardl_cause_p_value=1.0,
        ardl_cause_coeff=0.0,
        dtw_p_value=1.0,
        granger_b_p_value=np.nan,
        volatility_converged=False,
        bh_granger_p=1.0,
        bh_ardl_p=1.0,
        bh_dtw_p=1.0,
        bh_a_to_t_p=1.0,
        bh_a_to_b_p=1.0,
        coupled=False,
        stability_note="insufficient_data",
        rejection_reasons=["insufficient_data"],
    )


def _signed_hac_evidence(cause: pd.Series, target: pd.Series) -> dict[str, float]:
    clean = pd.DataFrame({"cause": cause, "target": target}).replace(
        [np.inf, -np.inf], np.nan
    ).dropna()
    if len(clean) < 8 or clean["cause"].std() == 0 or clean["target"].std() == 0:
        return _empty_signed_evidence()
    try:
        fitted = sm.OLS(
            clean["target"].astype(float),
            sm.add_constant(clean["cause"].astype(float)),
        ).fit(cov_type="HAC", cov_kwds={"maxlags": 1})
        beta = float(fitted.params["cause"])
        p_value = float(fitted.pvalues["cause"])
    except Exception:
        beta, p_value = 0.0, 1.0
    ic = float(clean["cause"].corr(clean["target"]))
    if not np.isfinite(ic):
        ic = 0.0
    stable_positive = _is_stable_positive(clean)
    return {"beta": beta, "p_value": p_value, "ic": ic, "stable_positive": stable_positive}


def _empty_signed_evidence() -> dict[str, float]:
    return {"beta": 0.0, "p_value": 1.0, "ic": 0.0, "stable_positive": False}


def _is_stable_positive(clean: pd.DataFrame) -> bool:
    if len(clean) < 16:
        return False
    ordered = clean.reset_index(drop=True)
    midpoint = len(ordered) // 2
    halves = [ordered.iloc[:midpoint], ordered.iloc[midpoint:]]
    for half in halves:
        if len(half) < 8 or half["cause"].std() == 0 or half["target"].std() == 0:
            return False
        beta = _quick_beta(half["cause"], half["target"])
        ic = float(half["cause"].corr(half["target"]))
        if not np.isfinite(ic) or beta <= 0 or ic <= 0:
            return False
    return True


def _quick_beta(cause: pd.Series, target: pd.Series) -> float:
    try:
        fitted = sm.OLS(
            target.astype(float),
            sm.add_constant(cause.astype(float)),
        ).fit()
        return float(fitted.params["cause"])
    except Exception:
        return 0.0


def _rejection_reasons(
    pair: PairCouplingResult,
    *,
    alpha: float,
    bh_a_to_t: float,
    bh_a_to_b: float,
    bh_granger: float,
    bh_ardl: float,
    bh_dtw: float,
    min_samples: int,
    labels_b_required: bool,
) -> list[str]:
    reasons: list[str] = []
    if pair.sample_count < min_samples:
        reasons.append("sample_count_below_minimum")
    if bh_a_to_t > alpha:
        reasons.append("a_to_t_hac_not_significant")
    if pair.a_to_t_beta <= 0 or pair.a_to_t_ic <= 0:
        reasons.append("a_to_t_sign_not_positive")
    if not pair.a_to_t_stable_positive:
        reasons.append("a_to_t_sign_unstable")
    if labels_b_required:
        if bh_a_to_b > alpha:
            reasons.append("a_to_b_hac_not_significant")
        if pair.a_to_b_beta <= 0 or pair.a_to_b_ic <= 0:
            reasons.append("a_to_b_sign_not_positive")
        if not pair.a_to_b_stable_positive:
            reasons.append("a_to_b_sign_unstable")
    if bh_granger > alpha:
        reasons.append("granger_not_significant")
    if bh_ardl > alpha:
        reasons.append("ardl_not_significant")
    if pair.ardl_cause_coeff <= 0:
        reasons.append("ardl_sign_not_positive")
    if bh_dtw > alpha:
        reasons.append("dtw_not_significant")
    if not pair.volatility_converged:
        reasons.append("volatility_model_not_converged")
    return reasons
