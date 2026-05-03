"""Execution plan formatter — produces a human-readable trade plan.

The execution plan contains everything the trader needs to act:
entry price, stop-loss, target, sizing, coupling status, and risk summary.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from time_lag_strategy.strategy.sizing import PositionSize


@dataclass(frozen=True)
class CouplingStatus:
    granger_p: float
    ardl_p: float
    dtw_p: float
    volatility_ok: bool
    promoted: bool


@dataclass(frozen=True)
class ExecutionPlan:
    timestamp: str
    action: str
    proxy_symbol: str
    market: str
    signal_name: str
    score: float
    entry_threshold: float
    exit_threshold: float
    # Coupling
    coupling: CouplingStatus
    # Position sizing
    position: PositionSize
    entry_price: float
    stop_price: float
    target_description: str
    max_hold_events: int
    # Returns
    expected_gross_return: float
    expected_net_return: float
    cost_estimate_bps: float
    # Account
    account_equity: float


def format_execution_plan(plan: ExecutionPlan) -> str:
    """Format an execution plan as a rich text alert."""
    coupling = plan.coupling
    position = plan.position

    def _check(passed: bool) -> str:
        return "✅" if passed else "❌"

    lines = [
        "═" * 47,
        f"  EXECUTION PLAN — {plan.action} {plan.proxy_symbol} ({plan.market})",
        f"  {plan.timestamp}",
        "═" * 47,
        "",
        "  SIGNAL",
        f"  ├─ Family:     {plan.signal_name}",
        f"  ├─ Score:      {plan.score:+.4f}",
        f"  ├─ Entry ≥:    {plan.entry_threshold:+.4f}  {_check(plan.score >= plan.entry_threshold)}",
        f"  └─ Exit <:     {plan.exit_threshold:+.4f}",
        "",
        "  COUPLING STATUS",
        f"  ├─ Granger:    p={coupling.granger_p:.4f}  {_check(coupling.granger_p <= 0.05)}",
        f"  ├─ ARDL:       p={coupling.ardl_p:.4f}  {_check(coupling.ardl_p <= 0.05)}",
        f"  ├─ DTW:        p={coupling.dtw_p:.4f}  {_check(coupling.dtw_p <= 0.05)}",
        f"  ├─ Volatility: {_check(coupling.volatility_ok)}",
        f"  └─ Promoted:   {'YES' if coupling.promoted else 'NO'}",
        "",
        "  POSITION",
        f"  ├─ Account:    ${plan.account_equity:,.0f}",
        f"  ├─ Kelly frac: {position.target_fraction:.2%}",
        f"  ├─ Notional:   ${position.target_notional:,.0f}",
        f"  ├─ Shares:     {position.shares}",
        f"  └─ μ_c:        {position.mu_conservative:+.6f}",
        "",
        "  EXECUTION",
        f"  ├─ Entry:      ${plan.entry_price:.2f} (limit near 15:50-15:55 ET)",
        f"  ├─ Stop:       ${plan.stop_price:.2f} ({_stop_pct(plan):.1%} below entry)",
        f"  ├─ Target:     {plan.target_description}",
        f"  └─ Max hold:   {plan.max_hold_events} session(s)",
        "",
        "  EXPECTED EDGE",
        f"  ├─ Gross:      {plan.expected_gross_return:+.2%}",
        f"  ├─ Net:        {plan.expected_net_return:+.2%}",
        f"  └─ Cost est:   ~{plan.cost_estimate_bps:.0f} bps round-trip",
        "",
        "═" * 47,
    ]
    return "\n".join(lines)


def format_no_trade_summary(
    *,
    timestamp: str,
    proxy_symbol: str,
    market: str,
    signal_name: str,
    score: float,
    entry_threshold: float,
    reason: str,
) -> str:
    """Format a summary when no trade is triggered."""
    return "\n".join([
        "═" * 47,
        f"  NO TRADE — {proxy_symbol} ({market})",
        f"  {timestamp}",
        "═" * 47,
        f"  Signal:    {signal_name} = {score:+.4f}",
        f"  Threshold: entry ≥ {entry_threshold:+.4f}",
        f"  Reason:    {reason}",
        "═" * 47,
    ])


def _stop_pct(plan: ExecutionPlan) -> float:
    if plan.entry_price == 0:
        return 0.0
    return abs(plan.entry_price - plan.stop_price) / plan.entry_price
