from __future__ import annotations

import pandas as pd

from time_lag_strategy.strategy.backtest import backtest_threshold_strategy


def run_cost_stress(
    events: pd.DataFrame,
    *,
    entry_threshold: float,
    exit_threshold: float,
    stress_bps: list[float],
    min_net_return: float = 0.0,
) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    previous = None
    for bps in stress_bps:
        result = backtest_threshold_strategy(
            events,
            entry_threshold=entry_threshold,
            exit_threshold=exit_threshold,
            base_cost_bps=bps,
        )
        net_return = float(result.trades["net_return"].sum()) if not result.trades.empty else 0.0
        if previous is not None and net_return > previous + 1e-10:
            raise ValueError("cost stress net returns must be monotonic non-increasing")
        previous = net_return
        rows.append(
            {
                "stress_bps": float(bps),
                "net_return": net_return,
                "trade_count": int(len(result.trades)),
                "survives": bool(net_return > min_net_return),
            }
        )
    return pd.DataFrame(rows)
