import numpy as np
import pandas as pd

from time_lag_strategy.model.leadlag import (
    benjamini_hochberg,
    dtw_lead_lag_test,
    run_ardl,
    run_granger,
    select_var_lag_order,
)


def synthetic_lag_frame(n=180, seed=7):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=n)
    target = np.empty(n)
    target[0] = rng.normal(scale=0.2)
    for i in range(1, n):
        target[i] = 0.65 * a[i - 1] + 0.2 * target[i - 1] + rng.normal(scale=0.2)
    return pd.DataFrame({"a_t": a, "target_t_plus_1": target})


def test_granger_and_ardl_detect_synthetic_a_t_to_target_t_plus_1_lead():
    frame = synthetic_lag_frame()

    granger = run_granger(
        frame,
        cause_col="a_t",
        target_col="target_t_plus_1",
        maxlag=2,
    )
    ardl = run_ardl(
        frame,
        cause_col="a_t",
        target_col="target_t_plus_1",
        target_lags=1,
        cause_lags=(1,),
    )

    assert granger.best_p_value < 0.01
    assert granger.best_lag in {1, 2}
    assert ardl.coefficients["a_t_lag_1"] > 0.4
    assert ardl.p_values["a_t_lag_1"] < 0.01


def test_dtw_lead_lag_test_uses_permutation_null():
    frame = synthetic_lag_frame(n=80)

    result = dtw_lead_lag_test(
        frame["a_t"],
        frame["target_t_plus_1"],
        lead=1,
        n_permutations=80,
        random_state=11,
    )

    assert result.observed_distance < result.null_mean_distance
    assert 0.0 <= result.p_value <= 0.2


def test_var_lag_selection_and_bh_correction_are_deterministic():
    frame = synthetic_lag_frame()

    selected = select_var_lag_order(frame[["target_t_plus_1", "a_t"]], maxlags=4)
    corrected = benjamini_hochberg([0.001, 0.03, 0.2], alpha=0.05)

    assert 1 <= selected.selected_lag <= 4
    assert corrected.rejected == [True, True, False]
    assert corrected.adjusted_p_values[0] <= corrected.adjusted_p_values[1]
