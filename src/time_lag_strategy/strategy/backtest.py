from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from multiprocessing import get_context

import pandas as pd


@dataclass(frozen=True)
class BacktestResult:
    trades: pd.DataFrame
    equity_curve: pd.DataFrame


def backtest_threshold_strategy(
    events: pd.DataFrame,
    *,
    entry_threshold: float,
    exit_threshold: float,
    base_cost_bps: float = 0.0,
    max_holding_events: int | None = None,
    drawdown_stop_pct: float | None = None,
) -> BacktestResult:
    required = {
        "event_date",
        "proxy_symbol",
        "score",
        "expected_net_return",
        "realized_t_plus_1_return",
        "liquidity_ok",
        "model_health_ok",
    }
    missing = required - set(events.columns)
    if missing:
        raise ValueError(f"strategy events missing columns: {sorted(missing)}")

    rows = events.sort_values(["proxy_symbol", "event_date"]).reset_index(drop=True)
    trade_rows: list[dict[str, object]] = []
    equity_rows: list[dict[str, object]] = []
    cost = base_cost_bps / 10_000

    for proxy_symbol, proxy_events in rows.groupby("proxy_symbol", sort=False):
        long = False
        entry_date = None
        returns: list[float] = []
        cumulative = 1.0

        for row in proxy_events.itertuples(index=False):
            holding_exceeded = (
                max_holding_events is not None
                and long
                and len(returns) >= max_holding_events
            )
            drawdown_hit = False
            if drawdown_stop_pct is not None and long and returns:
                peak = max(1.0, 1.0 + max(_running_cumulative(returns)))
                current = 1.0 + _compound(returns)
                drawdown = 1.0 - current / peak
                drawdown_hit = drawdown >= drawdown_stop_pct
            exit_now = (
                long
                and (
                    row.score < exit_threshold
                    or row.expected_net_return <= 0
                    or not bool(row.liquidity_ok)
                    or not bool(row.model_health_ok)
                    or holding_exceeded
                    or drawdown_hit
                )
            )
            if exit_now:
                trade_rows.append(
                    {
                        "proxy_symbol": proxy_symbol,
                        "entry_date": entry_date,
                        "exit_date": row.event_date,
                        "holding_events": len(returns),
                        "net_return": _compound(returns) - cost,
                        "status": "closed",
                    }
                )
                long = False
                entry_date = None
                returns = []

            enter_now = (
                not long
                and row.score >= entry_threshold
                and row.expected_net_return > 0
                and bool(row.liquidity_ok)
                and bool(row.model_health_ok)
            )
            if enter_now:
                long = True
                entry_date = row.event_date
                returns = []

            event_net_return = 0.0
            if long:
                event_net_return = float(row.realized_t_plus_1_return) - cost
                returns.append(event_net_return)
                cumulative *= 1.0 + event_net_return

            equity_rows.append(
                {
                    "event_date": row.event_date,
                    "proxy_symbol": proxy_symbol,
                    "position": int(long),
                    "event_net_return": event_net_return,
                    "cumulative_return": cumulative - 1.0,
                }
            )

        if long:
            trade_rows.append(
                {
                    "proxy_symbol": proxy_symbol,
                    "entry_date": entry_date,
                    "exit_date": None,
                    "holding_events": len(returns),
                    "net_return": _compound(returns),
                    "status": "open",
                }
            )

    return BacktestResult(
        trades=pd.DataFrame(trade_rows),
        equity_curve=pd.DataFrame(equity_rows),
    )


def tune_threshold_grid(
    events: pd.DataFrame,
    *,
    entry_thresholds: list[float],
    exit_thresholds: list[float],
    base_cost_bps: float = 0.0,
    processes: int | None = None,
) -> pd.DataFrame:
    jobs = [
        (events, entry, exit_, base_cost_bps)
        for entry, exit_ in product(entry_thresholds, exit_thresholds)
        if exit_ <= entry
    ]
    if not jobs:
        raise ValueError("threshold grid must contain at least one exit <= entry pair")

    if processes == 1:
        rows = [_score_threshold_job(job) for job in jobs]
    else:
        worker_count = processes if processes is not None else None
        with get_context("spawn").Pool(worker_count) as pool:
            rows = pool.map(_score_threshold_job, jobs)
    return pd.DataFrame(rows).sort_values(
        ["net_return", "trade_count"], ascending=[False, False]
    ).reset_index(drop=True)


def _compound(returns: list[float]) -> float:
    value = 1.0
    for item in returns:
        value *= 1.0 + item
    return value - 1.0


def _running_cumulative(returns: list[float]) -> list[float]:
    """Return cumulative return at each point in the return sequence."""
    result: list[float] = []
    value = 1.0
    for item in returns:
        value *= 1.0 + item
        result.append(value - 1.0)
    return result


def _score_threshold_job(job) -> dict[str, float]:
    events, entry, exit_, base_cost_bps = job
    result = backtest_threshold_strategy(
        events,
        entry_threshold=entry,
        exit_threshold=exit_,
        base_cost_bps=base_cost_bps,
    )
    net_return = float(result.trades["net_return"].sum()) if not result.trades.empty else 0.0
    return {
        "entry_threshold": float(entry),
        "exit_threshold": float(exit_),
        "net_return": net_return,
        "trade_count": int(len(result.trades)),
    }
