from __future__ import annotations

import argparse

import pandas as pd

from time_lag_strategy.model.leadlag import dtw_lead_lag_test, run_ardl, run_granger
from time_lag_strategy.model.volatility import fit_arx_garch


def main() -> None:
    parser = argparse.ArgumentParser(prog="lag-model")
    sub = parser.add_subparsers(dest="command", required=True)

    leadlag = sub.add_parser("run-leadlag")
    leadlag.add_argument("--csv", required=True)
    leadlag.add_argument("--cause", required=True)
    leadlag.add_argument("--target", required=True)
    leadlag.add_argument("--maxlag", type=int, default=5)

    volatility = sub.add_parser("run-volatility")
    volatility.add_argument("--csv", required=True)
    volatility.add_argument("--target", required=True)
    volatility.add_argument("--exog", nargs="*", default=[])

    anomalies_viz = sub.add_parser("visualize-anomalies")
    anomalies_viz.add_argument("--csv", required=True)
    anomalies_viz.add_argument("--symbol", required=True)
    anomalies_viz.add_argument("--output", required=True)

    volatility_viz = sub.add_parser("visualize-volatility")
    volatility_viz.add_argument("--csv", required=True)
    volatility_viz.add_argument("--target", required=True)
    volatility_viz.add_argument("--exog", nargs="*", default=[])
    volatility_viz.add_argument("--output", required=True)

    args = parser.parse_args()
    frame = pd.read_csv(args.csv)

    if args.command == "run-leadlag":
        granger = run_granger(
            frame, cause_col=args.cause, target_col=args.target, maxlag=args.maxlag
        )
        ardl = run_ardl(frame, cause_col=args.cause, target_col=args.target)
        dtw = dtw_lead_lag_test(frame[args.cause], frame[args.target], lead=1)
        print(
            {
                "granger_best_lag": granger.best_lag,
                "granger_best_p": granger.best_p_value,
                "ardl_p_values": ardl.p_values,
                "dtw_p": dtw.p_value,
            }
        )
    elif args.command == "run-volatility":
        exog = frame[args.exog] if args.exog else None
        result = fit_arx_garch(frame[args.target], exog=exog)
        print(
            {
                "converged": result.converged,
                "omega": result.omega,
                "alpha": result.alpha,
                "beta": result.beta,
                "aic": result.aic,
            }
        )
    elif args.command == "visualize-anomalies":
        from time_lag_strategy.analysis.anomalies import scan_daily_anomalies
        from time_lag_strategy.analysis.visualization import plot_anomalies
        
        anomalies_df = scan_daily_anomalies(frame)
        plot_anomalies(frame, anomalies_df, args.symbol, args.output)
        print(f"Saved anomaly plot to {args.output}")
    elif args.command == "visualize-volatility":
        import statsmodels.api as sm
        import numpy as np
        from time_lag_strategy.analysis.visualization import plot_volatility

        exog = frame[args.exog] if args.exog else None
        y_clean = frame[args.target].astype(float)
        if exog is not None and not exog.empty:
            x = sm.add_constant(exog, has_constant="add")
            mean_fit = sm.OLS(y_clean, x).fit()
            residuals = np.asarray(mean_fit.resid, dtype=float)
        else:
            residuals = y_clean.values - y_clean.mean()
        
        result = fit_arx_garch(frame[args.target], exog=exog)
        plot_volatility(residuals, result.conditional_variance, args.output)
        print(f"Saved volatility plot to {args.output}")
