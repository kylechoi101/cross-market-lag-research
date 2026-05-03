from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PositionCaps:
    account_equity: float
    max_account_risk_fraction: float
    max_etf_notional_fraction: float
    leveraged_etf_fraction_multiplier: float = 1.0


@dataclass(frozen=True)
class PositionSize:
    target_fraction: float
    target_notional: float
    shares: int
    mu_conservative: float
    raw_kelly_fraction: float


def uncertainty_adjusted_kelly(
    *,
    mu_hat: float,
    se_mu: float,
    sigma2: float,
    price: float,
    caps: PositionCaps,
    k_fraction: float = 0.2,
    z_score: float = 1.0,
    leveraged: bool = False,
) -> PositionSize:
    mu_conservative = mu_hat - z_score * se_mu
    if mu_conservative <= 0 or sigma2 <= 0 or price <= 0:
        return PositionSize(0.0, 0.0, 0, mu_conservative, 0.0)

    raw = mu_conservative / sigma2
    target_fraction = max(0.0, k_fraction * raw)
    notional_cap = min(
        caps.max_account_risk_fraction,
        caps.max_etf_notional_fraction,
    )
    if leveraged:
        notional_cap *= caps.leveraged_etf_fraction_multiplier
    target_fraction = min(target_fraction, notional_cap)
    target_notional = caps.account_equity * target_fraction
    shares = int(target_notional // price)
    return PositionSize(
        target_fraction=target_fraction,
        target_notional=target_notional,
        shares=shares,
        mu_conservative=mu_conservative,
        raw_kelly_fraction=raw,
    )
