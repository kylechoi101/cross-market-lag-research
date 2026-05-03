import numpy as np
import pandas as pd

from time_lag_strategy.validation.diagnostics import (
    deflated_sharpe_ratio,
    probability_of_backtest_overfitting,
    white_reality_check,
)
from time_lag_strategy.validation.promotion import (
    CouplingEvidence,
    StrategyDiagnostics,
    evaluate_promotion,
)
from time_lag_strategy.strategy.costs import run_cost_stress


def test_deflated_sharpe_distinguishes_stable_edge_from_noise():
    rng = np.random.default_rng(21)
    stable = pd.Series(rng.normal(loc=0.003, scale=0.005, size=260))
    noise = pd.Series(rng.normal(loc=0.0, scale=0.02, size=260))

    stable_result = deflated_sharpe_ratio(stable, trials=20)
    noise_result = deflated_sharpe_ratio(noise, trials=20)

    assert stable_result.sharpe_ratio > noise_result.sharpe_ratio
    assert stable_result.probability > 0.95
    assert noise_result.probability < 0.95


def test_pbo_flags_strategy_selection_that_collapses_out_of_sample():
    robust = [0.03, 0.031, 0.029, 0.032, 0.03, 0.031]
    bait = [0.09, 0.08, 0.07, -0.04, -0.03, -0.05]
    weak = [0.01, 0.011, 0.009, 0.012, 0.01, 0.011]
    matrix = pd.DataFrame({"robust": robust, "bait": bait, "weak": weak})

    result = probability_of_backtest_overfitting(matrix, train_fraction=0.5)

    assert result.pbo > 0.0
    assert result.pbo < 1.0
    assert "bait" in result.overfit_strategy_counts


def test_white_reality_check_bootstrap_rejects_luck_for_best_model():
    rng = np.random.default_rng(22)
    returns = pd.DataFrame(
        {
            "edge": rng.normal(loc=0.004, scale=0.006, size=180),
            "flat": rng.normal(loc=0.0, scale=0.006, size=180),
            "bad": rng.normal(loc=-0.001, scale=0.006, size=180),
        }
    )

    result = white_reality_check(returns, n_bootstrap=250, random_state=5)

    assert result.best_model == "edge"
    assert result.best_mean_return > 0
    assert result.p_value < 0.10


def test_cost_stress_reports_monotonic_net_returns_and_survival():
    events = pd.DataFrame(
        {
            "event_date": pd.date_range("2026-01-05", periods=4, freq="B").date,
            "proxy_symbol": ["EWY"] * 4,
            "score": [0.8, 0.8, 0.8, 0.3],
            "expected_net_return": [0.01, 0.01, 0.01, -0.01],
            "realized_t_plus_1_return": [0.015, 0.012, 0.01, 0.0],
            "liquidity_ok": [True] * 4,
            "model_health_ok": [True] * 4,
        }
    )

    stress = run_cost_stress(
        events,
        entry_threshold=0.5,
        exit_threshold=0.5,
        stress_bps=[0, 25, 100],
        min_net_return=0.0,
    )

    assert stress["net_return"].is_monotonic_decreasing
    assert stress.iloc[0]["survives"]
    assert not stress.iloc[-1]["survives"]


def test_promotion_gate_requires_a_to_b_and_a_to_t_plus_validation_not_correlation():
    decision = evaluate_promotion(
        coupling=CouplingEvidence(
            a_to_b_p_value=0.01,
            a_to_t_p_value=0.02,
            dtw_p_value=0.03,
            volatility_model_passed=True,
            descriptive_correlation=0.8,
            descriptive_beta=1.2,
        ),
        diagnostics=StrategyDiagnostics(
            dsr_probability=0.97,
            pbo=0.12,
            white_reality_p_value=0.04,
            holdout_net_return=0.03,
            cost_stress_survives=True,
            live_ic_positive=True,
        ),
    )
    correlation_only = evaluate_promotion(
        coupling=CouplingEvidence(
            a_to_b_p_value=0.40,
            a_to_t_p_value=0.60,
            dtw_p_value=0.50,
            volatility_model_passed=False,
            descriptive_correlation=0.95,
            descriptive_beta=2.0,
        ),
        diagnostics=StrategyDiagnostics(
            dsr_probability=0.99,
            pbo=0.01,
            white_reality_p_value=0.01,
            holdout_net_return=0.05,
            cost_stress_survives=True,
            live_ic_positive=True,
        ),
    )

    assert decision.promoted
    assert not correlation_only.promoted
    assert "A_t -> B_t+1" in correlation_only.failed_reasons[0]
