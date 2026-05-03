from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CouplingEvidence:
    a_to_b_p_value: float
    a_to_t_p_value: float
    dtw_p_value: float
    volatility_model_passed: bool
    descriptive_correlation: float | None = None
    descriptive_beta: float | None = None


@dataclass(frozen=True)
class StrategyDiagnostics:
    dsr_probability: float
    pbo: float
    white_reality_p_value: float
    holdout_net_return: float
    cost_stress_survives: bool
    live_ic_positive: bool


@dataclass(frozen=True)
class PromotionDecision:
    promoted: bool
    failed_reasons: list[str]


def evaluate_promotion(
    *,
    coupling: CouplingEvidence,
    diagnostics: StrategyDiagnostics,
    alpha: float = 0.05,
    min_dsr_probability: float = 0.95,
    max_pbo: float = 0.20,
) -> PromotionDecision:
    reasons: list[str] = []
    if coupling.a_to_b_p_value > alpha:
        reasons.append("A_t -> B_t+1 lead-lag evidence failed")
    if coupling.a_to_t_p_value > alpha:
        reasons.append("A_t -> T_t+1 tradability evidence failed")
    if coupling.dtw_p_value > alpha:
        reasons.append("DTW lead-lag permutation evidence failed")
    if not coupling.volatility_model_passed:
        reasons.append("ARCH/GARCH volatility gate failed")
    if diagnostics.dsr_probability < min_dsr_probability:
        reasons.append("Deflated Sharpe probability below threshold")
    if diagnostics.pbo > max_pbo:
        reasons.append("Probability of Backtest Overfitting too high")
    if diagnostics.white_reality_p_value > alpha:
        reasons.append("White Reality Check did not reject luck")
    if diagnostics.holdout_net_return <= 0:
        reasons.append("Final holdout net return is not positive")
    if not diagnostics.cost_stress_survives:
        reasons.append("Cost stress did not survive")
    if not diagnostics.live_ic_positive:
        reasons.append("Live information coefficient is not positive")
    return PromotionDecision(promoted=not reasons, failed_reasons=reasons)
