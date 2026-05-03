import numpy as np
import pandas as pd

from time_lag_strategy.model.volatility import fit_arx_garch


def test_fit_arx_garch_returns_positive_variance_and_exogenous_mean_effect():
    rng = np.random.default_rng(13)
    n = 260
    x = rng.normal(size=n)
    shocks = rng.normal(size=n)
    variance = np.empty(n)
    y = np.empty(n)
    variance[0] = 0.2
    y[0] = shocks[0] * variance[0] ** 0.5
    for i in range(1, n):
        variance[i] = 0.05 + 0.2 * y[i - 1] ** 2 + 0.7 * variance[i - 1]
        y[i] = 0.35 * x[i] + shocks[i] * variance[i] ** 0.5

    result = fit_arx_garch(pd.Series(y), exog=pd.DataFrame({"a_t": x}))

    assert result.converged
    assert result.omega > 0
    assert result.alpha >= 0
    assert result.beta >= 0
    assert np.all(result.conditional_variance > 0)
    assert result.mean_coefficients["a_t"] > 0.1
