from __future__ import annotations

import argparse
import json

import pandas as pd

from time_lag_strategy.alerts.telegram import PaperAlert, format_paper_alert, send_telegram_message
from time_lag_strategy.strategy.costs import run_cost_stress
from time_lag_strategy.strategy.backtest import (
    backtest_threshold_strategy,
    tune_threshold_grid,
)
from time_lag_strategy.validation.promotion import (
    CouplingEvidence,
    StrategyDiagnostics,
    evaluate_promotion,
)


def main() -> None:
    parser = argparse.ArgumentParser(prog="lag-strategy")
    sub = parser.add_subparsers(dest="command", required=True)

    backtest = sub.add_parser("backtest")
    backtest.add_argument("--csv", required=True)
    backtest.add_argument("--entry-threshold", type=float, required=True)
    backtest.add_argument("--exit-threshold", type=float, required=True)
    backtest.add_argument("--base-cost-bps", type=float, default=0.0)

    tune = sub.add_parser("tune-thresholds")
    tune.add_argument("--csv", required=True)
    tune.add_argument("--entry-thresholds", nargs="+", type=float, required=True)
    tune.add_argument("--exit-thresholds", nargs="+", type=float, required=True)
    tune.add_argument("--base-cost-bps", type=float, default=0.0)
    tune.add_argument("--processes", type=int, default=None)

    stress = sub.add_parser("cost-stress")
    stress.add_argument("--csv", required=True)
    stress.add_argument("--entry-threshold", type=float, required=True)
    stress.add_argument("--exit-threshold", type=float, required=True)
    stress.add_argument("--stress-bps", nargs="+", type=float, required=True)
    stress.add_argument("--min-net-return", type=float, default=0.0)

    promote = sub.add_parser("promotion-check")
    promote.add_argument("--a-to-b-p", type=float, required=True)
    promote.add_argument("--a-to-t-p", type=float, required=True)
    promote.add_argument("--dtw-p", type=float, required=True)
    promote.add_argument("--volatility-passed", action="store_true")
    promote.add_argument("--dsr-probability", type=float, required=True)
    promote.add_argument("--pbo", type=float, required=True)
    promote.add_argument("--white-reality-p", type=float, required=True)
    promote.add_argument("--holdout-net-return", type=float, required=True)
    promote.add_argument("--cost-stress-survives", action="store_true")
    promote.add_argument("--live-ic-positive", action="store_true")

    alert = sub.add_parser("paper-alert")
    alert.add_argument("--token", default="")
    alert.add_argument("--chat-id", default="")
    alert.add_argument("--send", action="store_true")
    alert.add_argument("--symbol", required=True)
    alert.add_argument("--action", default="BUY")
    alert.add_argument("--score", type=float, required=True)
    alert.add_argument("--expected-net-return", type=float, required=True)
    alert.add_argument("--confidence", type=float, required=True)
    alert.add_argument("--target-fraction", type=float, required=True)
    alert.add_argument("--target-notional", type=float, required=True)
    alert.add_argument("--shares", type=int, required=True)
    alert.add_argument("--liquidity-status", default="UNKNOWN")
    alert.add_argument("--reason", default="paper signal")

    sizing_viz = sub.add_parser("visualize-sizing")
    sizing_viz.add_argument("--price", type=float, required=True)
    sizing_viz.add_argument("--sigma2", type=float, required=True)
    sizing_viz.add_argument("--se-mu", type=float, required=True)
    sizing_viz.add_argument("--output", required=True)

    args = parser.parse_args()
    if args.command == "backtest":
        frame = pd.read_csv(args.csv)
        result = backtest_threshold_strategy(
            frame,
            entry_threshold=args.entry_threshold,
            exit_threshold=args.exit_threshold,
            base_cost_bps=args.base_cost_bps,
        )
        print(result.trades.to_string(index=False))
    elif args.command == "tune-thresholds":
        frame = pd.read_csv(args.csv)
        result = tune_threshold_grid(
            frame,
            entry_thresholds=args.entry_thresholds,
            exit_thresholds=args.exit_thresholds,
            base_cost_bps=args.base_cost_bps,
            processes=args.processes,
        )
        print(result.to_string(index=False))
    elif args.command == "cost-stress":
        frame = pd.read_csv(args.csv)
        result = run_cost_stress(
            frame,
            entry_threshold=args.entry_threshold,
            exit_threshold=args.exit_threshold,
            stress_bps=args.stress_bps,
            min_net_return=args.min_net_return,
        )
        print(result.to_string(index=False))
    elif args.command == "promotion-check":
        decision = evaluate_promotion(
            coupling=CouplingEvidence(
                a_to_b_p_value=args.a_to_b_p,
                a_to_t_p_value=args.a_to_t_p,
                dtw_p_value=args.dtw_p,
                volatility_model_passed=args.volatility_passed,
            ),
            diagnostics=StrategyDiagnostics(
                dsr_probability=args.dsr_probability,
                pbo=args.pbo,
                white_reality_p_value=args.white_reality_p,
                holdout_net_return=args.holdout_net_return,
                cost_stress_survives=args.cost_stress_survives,
                live_ic_positive=args.live_ic_positive,
            ),
        )
        print(
            json.dumps(
                {
                    "promoted": decision.promoted,
                    "failed_reasons": decision.failed_reasons,
                },
                indent=2,
            )
        )
    elif args.command == "paper-alert":
        payload = PaperAlert(
            action=args.action,
            proxy_symbol=args.symbol,
            score=args.score,
            expected_net_return=args.expected_net_return,
            confidence=args.confidence,
            liquidity_status=args.liquidity_status,
            target_fraction=args.target_fraction,
            target_notional=args.target_notional,
            shares=args.shares,
            reason=args.reason,
        )
        text = format_paper_alert(payload)
        result = send_telegram_message(
            token=args.token,
            chat_id=args.chat_id,
            text=text,
            dry_run=not args.send,
        )
        print(result.text)
    elif args.command == "visualize-sizing":
        from time_lag_strategy.analysis.visualization import plot_kelly_curve
        from time_lag_strategy.strategy.sizing import PositionCaps
        import numpy as np

        caps = PositionCaps(
            account_equity=100000.0,
            max_account_risk_fraction=0.1,
            max_etf_notional_fraction=0.2,
            leveraged_etf_fraction_multiplier=0.5
        )
        mu_range = np.linspace(-0.01, 0.05, 100)
        plot_kelly_curve(
            mu_hat_range=mu_range,
            se_mu=args.se_mu,
            sigma2=args.sigma2,
            price=args.price,
            caps=caps,
            k_fraction=0.2,
            z_score=1.0,
            leveraged=True,
            output_path=args.output
        )
        print(f"Saved sizing curve to {args.output}")
