from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.data.events import build_daily_event_tables
from time_lag_strategy.pipeline import load_universe
from time_lag_strategy.pipeline.calibration import (
    build_signal_performance_matrix,
    optimize_threshold_walk_forward,
    run_validation_suite,
    score_feature_model,
    select_feature_model_walk_forward,
)
from time_lag_strategy.pipeline.orchestrator import _add_us_basket_feature
from time_lag_strategy.pipeline.settings_loader import load_settings
from time_lag_strategy.strategy.backtest import backtest_threshold_strategy
from time_lag_strategy.strategy.costs import run_cost_stress
from time_lag_strategy.validation.diagnostics import deflated_sharpe_ratio


ENTRY_CANDIDATES = [0.001, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02]
EXIT_CANDIDATES = [0.0, 0.001, 0.003, 0.005]


@dataclass(frozen=True)
class Evidence:
    beta: float
    p_value: float
    ic: float
    sample_count: int

    @property
    def positive_significant(self) -> bool:
        return (
            self.sample_count >= 30
            and self.beta > 0
            and self.ic > 0
            and self.p_value <= 0.05
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze daily OHLCV Korea lead-lag edge and decay point."
    )
    parser.add_argument("--universe", default="config/universe.korea-anchor.toml")
    parser.add_argument("--settings", default="config/settings.daily-research.toml")
    parser.add_argument("--window", type=int, default=504)
    parser.add_argument("--step", type=int, default=21)
    parser.add_argument("--output", default="docs/daily_edge_assessment.md")
    args = parser.parse_args()

    universe = load_universe(args.universe)
    settings = load_settings(args.settings)
    daily_path = Path(settings.storage.parquet_dir) / "daily_prices.parquet"
    if not daily_path.exists():
        raise SystemExit(
            f"{daily_path} not found; run daily research collection before analysis"
        )

    daily_prices = pd.read_parquet(daily_path)
    tables = build_daily_event_tables(
        daily_prices=daily_prices,
        us_symbols=universe.us_feature_symbols,
        proxy_symbols=universe.all_proxy_symbols,
        foreign_market_by_proxy=universe.foreign_market_by_proxy,
        foreign_symbol_by_market={
            market.name: market.foreign_symbol
            for market in universe.markets
            if market.foreign_symbol
        },
        event_time=universe.host.event_time,
        us_timezone=universe.host.timezone,
        vix_symbols=universe.host.volatility_symbols or None,
        sector_symbols=universe.host.sector_symbols or None,
        fx_symbol_by_proxy=universe.fx_symbol_by_proxy or None,
    )
    features = _add_us_basket_feature(tables.features_a_t, universe)
    labels_t = tables.labels_t_t_plus_1
    labels_b = tables.labels_b_t_plus_1
    cause_col = (
        "us_basket_intraday_return_to_event"
        if "us_basket_intraday_return_to_event" in features.columns
        else f"{universe.us_feature_symbols[0]}_intraday_return_to_event"
    )

    results = []
    for proxy_symbol in universe.all_proxy_symbols:
        result = analyze_proxy(
            proxy_symbol=proxy_symbol,
            features=features,
            labels_t=labels_t,
            labels_b=labels_b,
            cause_col=cause_col,
            settings=settings,
            window=args.window,
            step=args.step,
        )
        results.append(result)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_markdown(
            results=results,
            universe_path=args.universe,
            settings_path=args.settings,
            daily_path=str(daily_path),
            window=args.window,
            step=args.step,
        ),
        encoding="utf-8",
    )
    print(json.dumps(results, indent=2, default=str))
    print(f"\nWrote {output_path}")


def analyze_proxy(
    *,
    proxy_symbol: str,
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    labels_b: pd.DataFrame,
    cause_col: str,
    settings,
    window: int,
    step: int,
) -> dict:
    proxy_features = features[features["proxy_symbol"] == proxy_symbol].copy()
    proxy_labels_t = labels_t[labels_t["proxy_symbol"] == proxy_symbol].copy()
    proxy_labels_b = labels_b[labels_b["proxy_symbol"] == proxy_symbol].copy()
    merged_t = proxy_features.merge(
        proxy_labels_t[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
        on=["event_date", "proxy_symbol"],
        how="inner",
    ).sort_values("event_date")
    merged_b = proxy_features.merge(
        proxy_labels_b[["event_date", "proxy_symbol", "return_b_t_plus_1"]],
        on=["event_date", "proxy_symbol"],
        how="inner",
    ).sort_values("event_date")

    full_t = signed_hac(
        merged_t[cause_col],
        merged_t["return_t_t_plus_1"],
    )
    full_b = signed_hac(
        merged_b[cause_col],
        merged_b["return_b_t_plus_1"],
    )

    feature_model = select_feature_model_walk_forward(
        proxy_features,
        proxy_labels_t,
        n_splits=settings.validation.walk_forward_splits,
        test_size=settings.validation.test_size,
        purge=settings.validation.purge,
        embargo=settings.validation.embargo,
    )
    scored_features = proxy_features.copy()
    scored_features[feature_model.score_column] = score_feature_model(
        scored_features,
        feature_model,
    ).values
    strategy_events = build_strategy_events_for_analysis(
        scored_features,
        proxy_labels_t,
        selected_signal=feature_model.selected_signal,
        cost_bps=settings.costs.base_cost_bps,
    )

    strategy_summary: dict[str, object]
    if strategy_events.empty:
        strategy_summary = {
            "selected_signal": feature_model.selected_signal,
            "selected_features": feature_model.selected_features,
            "status": "no_strategy_events",
        }
        rolling = []
    else:
        threshold_report = optimize_threshold_walk_forward(
            strategy_events,
            entry_thresholds=ENTRY_CANDIDATES,
            exit_thresholds=EXIT_CANDIDATES,
            n_splits=settings.validation.walk_forward_splits,
            test_size=settings.validation.test_size,
            purge=settings.validation.purge,
            embargo=settings.validation.embargo,
            base_cost_bps=settings.costs.base_cost_bps,
            min_trade_count=3,
        )
        entry = float(threshold_report.recommended_entry_threshold)
        exit_ = float(threshold_report.recommended_exit_threshold)
        bt = backtest_threshold_strategy(
            strategy_events,
            entry_threshold=entry,
            exit_threshold=exit_,
            base_cost_bps=settings.costs.base_cost_bps,
        )
        returns = (
            bt.equity_curve["event_net_return"]
            if not bt.equity_curve.empty
            else pd.Series(dtype=float)
        )
        try:
            dsr = deflated_sharpe_ratio(returns, trials=10)
        except Exception:
            dsr = None
        try:
            stress = run_cost_stress(
                strategy_events,
                entry_threshold=entry,
                exit_threshold=exit_,
                stress_bps=[0] + settings.costs.stress_bps,
            )
            strategy_returns = build_signal_performance_matrix(
                scored_features,
                proxy_labels_t,
            )
            holdout_returns = pd.Series(
                [
                    row.get("test_net_return", 0.0)
                    for row in threshold_report.fold_results.to_dict("records")
                ],
                dtype=float,
            )
            validation = run_validation_suite(
                selected_signal=feature_model.selected_signal,
                selected_returns=returns,
                strategy_returns=strategy_returns,
                cost_stress=stress,
                fold_ic=feature_model.fold_ic,
                trials=max(1, len(strategy_returns.columns)),
                white_reality_bootstrap=250,
                random_state=42,
                holdout_returns=holdout_returns,
            )
        except Exception:
            validation = None

        strategy_summary = {
            "selected_signal": feature_model.selected_signal,
            "selected_features": feature_model.selected_features,
            "entry_threshold": entry,
            "exit_threshold": exit_,
            "net_return_sum": float(bt.trades["net_return"].sum())
            if not bt.trades.empty
            else 0.0,
            "trade_count": int(len(bt.trades)),
            "last_equity_return": float(bt.equity_curve.iloc[-1]["cumulative_return"])
            if not bt.equity_curve.empty
            else 0.0,
            "dsr_probability": float(dsr.probability) if dsr else None,
            "validation_promoted": bool(validation.promoted) if validation else False,
            "validation_failed_reasons": validation.failed_reasons
            if validation
            else ["validation_unavailable"],
        }
        rolling = rolling_analysis(
            merged_t=merged_t,
            strategy_events=strategy_events,
            cause_col=cause_col,
            entry_threshold=entry,
            exit_threshold=exit_,
            cost_bps=settings.costs.base_cost_bps,
            window=window,
            step=step,
        )

    exit_info = infer_exit_point(rolling)
    current = rolling[-1] if rolling else {}
    return {
        "proxy_symbol": proxy_symbol,
        "sample_start": merged_t["event_date"].min() if not merged_t.empty else None,
        "sample_end": merged_t["event_date"].max() if not merged_t.empty else None,
        "sample_count": int(len(merged_t)),
        "full_a_to_t": evidence_dict(full_t),
        "full_a_to_b": evidence_dict(full_b),
        "strategy": strategy_summary,
        "rolling_window_count": int(len(rolling)),
        "positive_window_count": int(sum(row["combined_ok"] for row in rolling)),
        "current_window": current,
        "exit_point": exit_info,
    }


def build_strategy_events_for_analysis(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    *,
    selected_signal: str,
    cost_bps: float,
) -> pd.DataFrame:
    from time_lag_strategy.pipeline.strategy_builder import build_strategy_events

    return build_strategy_events(
        features,
        labels_t,
        signal_name=selected_signal,
        cost_bps=cost_bps,
    )


def rolling_analysis(
    *,
    merged_t: pd.DataFrame,
    strategy_events: pd.DataFrame,
    cause_col: str,
    entry_threshold: float,
    exit_threshold: float,
    cost_bps: float,
    window: int,
    step: int,
) -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    rows = merged_t.sort_values("event_date").reset_index(drop=True)
    events = strategy_events.sort_values("event_date").reset_index(drop=True)
    if len(rows) < window:
        return out

    for start in range(0, len(rows) - window + 1, step):
        end = start + window
        chunk = rows.iloc[start:end]
        evidence = signed_hac(chunk[cause_col], chunk["return_t_t_plus_1"])
        start_date = chunk.iloc[0]["event_date"]
        end_date = chunk.iloc[-1]["event_date"]
        event_chunk = events[
            (events["event_date"] >= start_date) & (events["event_date"] <= end_date)
        ]
        bt = backtest_threshold_strategy(
            event_chunk,
            entry_threshold=entry_threshold,
            exit_threshold=exit_threshold,
            base_cost_bps=cost_bps,
        )
        net = float(bt.trades["net_return"].sum()) if not bt.trades.empty else 0.0
        trades = int(len(bt.trades))
        strategy_ok = net > 0 and trades >= 3
        edge_ok = evidence.positive_significant
        out.append(
            {
                "start": start_date,
                "end": end_date,
                "sample_count": evidence.sample_count,
                "beta": evidence.beta,
                "p_value": evidence.p_value,
                "ic": evidence.ic,
                "edge_ok": edge_ok,
                "strategy_net_return_sum": net,
                "trade_count": trades,
                "strategy_ok": strategy_ok,
                "combined_ok": bool(edge_ok and strategy_ok),
            }
        )
    return out


def infer_exit_point(rolling: list[dict[str, object]]) -> dict[str, object]:
    if not rolling:
        return {"status": "no_rolling_windows"}
    ok_indices = [i for i, row in enumerate(rolling) if row["combined_ok"]]
    if not ok_indices:
        return {"status": "never_confirmed"}
    last_ok = ok_indices[-1]
    if last_ok == len(rolling) - 1:
        return {
            "status": "still_confirmed_in_latest_window",
            "last_confirmed_window_end": rolling[last_ok]["end"],
        }
    failed = rolling[last_ok + 1]
    return {
        "status": "exited",
        "last_confirmed_window_end": rolling[last_ok]["end"],
        "first_failed_window_end_after_confirmation": failed["end"],
        "failure_edge_ok": failed["edge_ok"],
        "failure_strategy_ok": failed["strategy_ok"],
        "failure_p_value": failed["p_value"],
        "failure_ic": failed["ic"],
        "failure_strategy_net_return_sum": failed["strategy_net_return_sum"],
    }


def signed_hac(cause: pd.Series, target: pd.Series) -> Evidence:
    clean = pd.DataFrame({"cause": cause, "target": target}).replace(
        [np.inf, -np.inf], np.nan
    ).dropna()
    if len(clean) < 8 or clean["cause"].std() == 0 or clean["target"].std() == 0:
        return Evidence(beta=0.0, p_value=1.0, ic=0.0, sample_count=len(clean))
    fitted = sm.OLS(
        clean["target"].astype(float),
        sm.add_constant(clean["cause"].astype(float)),
    ).fit(cov_type="HAC", cov_kwds={"maxlags": 1})
    beta = float(fitted.params["cause"])
    p_value = float(fitted.pvalues["cause"])
    ic = float(clean["cause"].corr(clean["target"]))
    if not np.isfinite(ic):
        ic = 0.0
    return Evidence(beta=beta, p_value=p_value, ic=ic, sample_count=len(clean))


def evidence_dict(evidence: Evidence) -> dict[str, object]:
    return {
        "beta": evidence.beta,
        "p_value": evidence.p_value,
        "ic": evidence.ic,
        "sample_count": evidence.sample_count,
        "positive_significant": evidence.positive_significant,
    }


def render_markdown(
    *,
    results: list[dict],
    universe_path: str,
    settings_path: str,
    daily_path: str,
    window: int,
    step: int,
) -> str:
    any_current = any(
        result.get("current_window", {}).get("combined_ok", False)
        for result in results
    )
    any_historical = any(
        result.get("positive_window_count", 0) > 0
        for result in results
    )
    lines = [
        "# Daily OHLCV Edge Assessment",
        "",
        f"- Universe: `{universe_path}`",
        f"- Settings: `{settings_path}`",
        f"- Daily data: `{daily_path}`",
        f"- Rolling window: {window} trading days, step {step}",
        "- Exit rule: last rolling window where HAC A->T evidence is positive/significant and current-threshold strategy net return is positive with at least 3 trades.",
        "",
        "## Conclusion",
        "",
        f"- Current strategy confirmation now: {any_current}",
        f"- Any historical rolling confirmation: {any_historical}",
        "- Exit point: not applicable when no rolling window ever confirmed the edge.",
        "",
        "## Results",
        "",
    ]
    for result in results:
        strategy = result["strategy"]
        current = result["current_window"]
        exit_point = result["exit_point"]
        lines.extend(
            [
                f"### {result['proxy_symbol']}",
                "",
                f"- Sample: {result['sample_start']} to {result['sample_end']} ({result['sample_count']} rows)",
                f"- Full A->T: beta={result['full_a_to_t']['beta']:.6f}, IC={result['full_a_to_t']['ic']:.4f}, p={result['full_a_to_t']['p_value']:.4g}, positive_sig={result['full_a_to_t']['positive_significant']}",
                f"- Full A->B: beta={result['full_a_to_b']['beta']:.6f}, IC={result['full_a_to_b']['ic']:.4f}, p={result['full_a_to_b']['p_value']:.4g}, positive_sig={result['full_a_to_b']['positive_significant']}",
                f"- Strategy: signal={strategy.get('selected_signal')}, features={strategy.get('selected_features')}, entry={strategy.get('entry_threshold')}, exit={strategy.get('exit_threshold')}, trades={strategy.get('trade_count')}, net_return_sum={strategy.get('net_return_sum')}, validation_promoted={strategy.get('validation_promoted')}",
                f"- Validation failures: {strategy.get('validation_failed_reasons')}",
                f"- Positive rolling windows: {result['positive_window_count']} / {result['rolling_window_count']}",
                f"- Current window: `{json.dumps(current, default=str)}`",
                f"- Exit point: `{json.dumps(exit_point, default=str)}`",
                "",
            ]
        )
    return "\n".join(lines)


if __name__ == "__main__":
    main()
