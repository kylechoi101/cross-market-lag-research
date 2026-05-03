from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.optimize import minimize


@dataclass(frozen=True)
class GARCHResult:
    converged: bool
    omega: float
    alpha: float
    beta: float
    mean_coefficients: dict[str, float]
    conditional_variance: np.ndarray
    log_likelihood: float
    aic: float


def fit_arx_garch(
    y: pd.Series | np.ndarray,
    *,
    exog: pd.DataFrame | None = None,
) -> GARCHResult:
    """Fit an ARX mean with a GARCH(1,1) residual variance model.

    The implementation is intentionally dependency-light and deterministic for
    local research runs. It estimates the conditional variance by Gaussian
    quasi-maximum likelihood.
    """

    y_series = pd.Series(y, name="y").astype(float)
    if exog is None:
        data = pd.DataFrame({"y": y_series})
        x = pd.DataFrame(index=data.index)
    else:
        x = exog.reset_index(drop=True).astype(float)
        data = pd.concat([y_series.reset_index(drop=True), x], axis=1).dropna()
        x = data.drop(columns=["y"])
    y_clean = data["y"]
    mean_design = sm.add_constant(x, has_constant="add")
    mean_fit = sm.OLS(y_clean, mean_design).fit()
    residuals = np.asarray(mean_fit.resid, dtype=float)
    variance = float(np.var(residuals))
    if variance <= 0:
        variance = 1e-8

    def negative_log_likelihood(params: np.ndarray) -> float:
        omega, alpha, beta = params
        if omega <= 0 or alpha < 0 or beta < 0 or alpha + beta >= 0.999:
            return 1e12
        h = _conditional_variance(residuals, omega, alpha, beta, variance)
        return float(0.5 * np.sum(np.log(2 * np.pi) + np.log(h) + residuals**2 / h))

    initial = np.array([variance * 0.05, 0.1, 0.85])
    bounds = [(1e-10, variance * 10 + 1e-8), (1e-8, 0.998), (1e-8, 0.998)]
    result = minimize(
        negative_log_likelihood,
        initial,
        method="L-BFGS-B",
        bounds=bounds,
        options={"maxiter": 1000},
    )
    omega, alpha, beta = result.x
    if alpha + beta >= 0.999:
        scale = 0.998 / (alpha + beta)
        alpha *= scale
        beta *= scale
    conditional = _conditional_variance(residuals, omega, alpha, beta, variance)
    log_likelihood = -negative_log_likelihood(np.array([omega, alpha, beta]))
    k_params = 3 + len(mean_fit.params)
    return GARCHResult(
        converged=bool(result.success),
        omega=float(omega),
        alpha=float(alpha),
        beta=float(beta),
        mean_coefficients={k: float(v) for k, v in mean_fit.params.items()},
        conditional_variance=conditional,
        log_likelihood=float(log_likelihood),
        aic=float(2 * k_params - 2 * log_likelihood),
    )


def _conditional_variance(
    residuals: np.ndarray,
    omega: float,
    alpha: float,
    beta: float,
    initial_variance: float,
) -> np.ndarray:
    h = np.empty_like(residuals, dtype=float)
    h[0] = max(initial_variance, 1e-10)
    for i in range(1, len(residuals)):
        h[i] = omega + alpha * residuals[i - 1] ** 2 + beta * h[i - 1]
        h[i] = max(h[i], 1e-10)
    return h
