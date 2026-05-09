"""Top-level orchestrator for the lag strategy pipeline.

Provides two modes:
    research  — full historical scan: collect → features → coupling scan →
                signal scoring → threshold optimization → validation → report
    run       — daily 15:50 ET logic: collect today → score → decide → alert
"""

from __future__ import annotations

import json
import os
from datetime import datetime
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from time_lag_strategy.alerts.telegram import (
    PaperAlert,
    format_paper_alert,
    send_telegram_message,
)
from time_lag_strategy.data.events import build_daily_event_tables, build_event_tables
from time_lag_strategy.data.eodhd_provider import (
    EODHDPriceRequest,
    EODHDProvider,
    eodhd_prices_to_foreign_sessions,
)
from time_lag_strategy.data.gurufocus_provider import (
    GuruFocusPriceRequest,
    GuruFocusProvider,
    daily_prices_to_foreign_sessions,
)
from time_lag_strategy.data.polygon_provider import PolygonBarsRequest, PolygonProvider
from time_lag_strategy.data.yfinance_provider import (
    YFinanceDailyRequest,
    YFinanceProvider,
    YFinanceRequest,
)
from time_lag_strategy.pipeline import Universe, load_universe
from time_lag_strategy.pipeline.execution_plan import (
    CouplingStatus,
    ExecutionPlan,
    format_execution_plan,
    format_no_trade_summary,
)
from time_lag_strategy.pipeline.monitor import (
    ActiveTrade,
    CouplingArtifact,
    SignalCandidate,
    TradeDecision,
    evaluate_viability,
    load_active_trade,
    persist_active_trade,
    persist_coupling_artifacts,
    persist_trade_decisions,
)
from time_lag_strategy.pipeline.calibration import (
    build_signal_performance_matrix,
    optimize_threshold_walk_forward,
    run_validation_suite,
    score_feature_model,
    select_feature_model_walk_forward,
    select_signal_family_walk_forward,
)
from time_lag_strategy.pipeline.scanner import CouplingReport, scan_couplings
from time_lag_strategy.pipeline.settings_loader import Settings, load_settings
from time_lag_strategy.pipeline.strategy_builder import (
    build_strategy_events,
    predict_expected_return_today,
)
from time_lag_strategy.storage.duckdb_store import MarketDataStore
from time_lag_strategy.strategy.backtest import (
    backtest_threshold_strategy,
    tune_threshold_grid,
)
from time_lag_strategy.strategy.costs import run_cost_stress
from time_lag_strategy.strategy.signals import score_events, score_events_all_signals
from time_lag_strategy.strategy.sizing import (
    PositionCaps,
    PositionSize,
    uncertainty_adjusted_kelly,
)
from time_lag_strategy.validation.diagnostics import deflated_sharpe_ratio


# ---------------------------------------------------------------------------
# Research pipeline
# ---------------------------------------------------------------------------


def research_pipeline(
    universe_path: str | Path,
    settings_path: str | Path,
    *,
    skip_collect: bool = False,
) -> dict:
    """Run the full research pipeline end-to-end.

    Returns a result dict with coupling report, optimization results,
    validation scores, and promoted pairs.
    """
    universe = load_universe(universe_path)
    settings = load_settings(settings_path)
    store = MarketDataStore(
        Path(settings.storage.database_path),
        Path(settings.storage.parquet_dir),
    )

    print("\n" + "=" * 60)
    print("  RESEARCH PIPELINE")
    print("=" * 60)

    # ---- Step 1: Collect historical bars ----
    if not skip_collect:
        print("\n[1/6] Collecting historical research data...")
        _collect_research_data(universe, settings, store)
    else:
        print("\n[1/6] Skipping collection (--skip-collect)")

    # ---- Step 2: Build event tables ----
    print("\n[2/6] Building event tables...")
    features, labels_b, labels_t = _build_research_events(universe, settings, store)
    features = _add_us_basket_feature(features, universe)
    if features.empty:
        print("  ⚠ No event features produced. Check bar data.")
        return {"error": "no features"}
    print(f"  {len(features)} feature rows, {len(labels_t)} T labels")

    # ---- Step 3: Scan coupling ----
    print("\n[3/6] Scanning coupling for all universe pairs...")
    us_signal_col = (
        "us_basket_intraday_return_to_event"
        if "us_basket_intraday_return_to_event" in features.columns
        else f"{universe.us_feature_symbols[0]}_intraday_return_to_event"
    )
    coupling_report = scan_couplings(
        features,
        labels_t,
        us_signal_col=us_signal_col,
        proxy_symbols=universe.all_proxy_symbols,
        foreign_market_by_proxy=universe.foreign_market_by_proxy,
        labels_b=labels_b if not labels_b.empty else None,
        alpha=settings.validation.fdr_alpha,
    )
    print(coupling_report.summary())
    persist_coupling_artifacts(
        store,
        [
            CouplingArtifact(
                proxy_symbol=pair.proxy_symbol,
                market=pair.market,
                promoted=pair.coupled,
                granger_p=pair.bh_granger_p,
                ardl_p=pair.bh_ardl_p,
                dtw_p=pair.bh_dtw_p,
                sample_count=_coupling_sample_count(
                    features,
                    labels_t,
                    pair.proxy_symbol,
                ),
                as_of=datetime.now().date().isoformat(),
            )
            for pair in coupling_report.pairs
        ],
    )

    # ---- Step 4: Score all signal families ----
    print("\n[4/6] Scoring all signal families...")
    all_scores = score_events_all_signals(features)
    print(f"  {len(all_scores.columns)} signal families scored")

    # ---- Step 5: Build strategy events & optimize thresholds ----
    print("\n[5/6] Building strategy events and optimizing thresholds...")
    optimization_results: dict[str, dict] = {}
    signal_results: dict[str, dict] = {}
    feature_model_results: dict[str, dict] = {}
    strategy_feature_frames: dict[str, pd.DataFrame] = {}
    for proxy_symbol in universe.all_proxy_symbols:
        proxy_features = features[features["proxy_symbol"] == proxy_symbol]
        proxy_labels = labels_t[labels_t["proxy_symbol"] == proxy_symbol]
        if proxy_features.empty or proxy_labels.empty:
            continue

        baseline_signal_report = select_signal_family_walk_forward(
            proxy_features,
            proxy_labels,
            n_splits=settings.validation.walk_forward_splits,
            test_size=settings.validation.test_size,
            purge=settings.validation.purge,
            embargo=settings.validation.embargo,
        )
        feature_model = select_feature_model_walk_forward(
            proxy_features,
            proxy_labels,
            n_splits=settings.validation.walk_forward_splits,
            test_size=settings.validation.test_size,
            purge=settings.validation.purge,
            embargo=settings.validation.embargo,
        )
        proxy_features = proxy_features.copy()
        proxy_features[feature_model.score_column] = score_feature_model(
            proxy_features,
            feature_model,
        ).values
        strategy_feature_frames[proxy_symbol] = proxy_features
        selected_signal = feature_model.selected_signal
        feature_model_results[proxy_symbol] = {
            "selected_signal": feature_model.selected_signal,
            "selected_features": feature_model.selected_features,
            "coefficients": feature_model.coefficients,
            "intercept": feature_model.intercept,
            "score_column": feature_model.score_column,
            "fold_ic": feature_model.fold_ic,
            "rejected_features": feature_model.rejected_features,
        }
        signal_results[proxy_symbol] = {
            "selected_signal": selected_signal,
            "candidate_count": len(feature_model.selected_features),
            "fold_count": len(feature_model.fold_ic),
            "fold_ic": feature_model.fold_ic,
            "coefficient_signs": {
                feature: 1 if coeff > 0 else -1 if coeff < 0 else 0
                for feature, coeff in feature_model.coefficients.items()
            },
            "score_quantiles": score_feature_model(proxy_features, feature_model)
            .quantile([0.1, 0.5, 0.9])
            .rename(index={0.1: "q10", 0.5: "q50", 0.9: "q90"})
            .to_dict(),
            "rejected_signals": baseline_signal_report.rejected_signals,
            "baseline_selected_signal": baseline_signal_report.selected_signal,
        }

        strategy_events = build_strategy_events(
            proxy_features,
            proxy_labels,
            signal_name=selected_signal,
            cost_bps=settings.costs.base_cost_bps,
        )
        if strategy_events.empty or len(strategy_events) < 5:
            continue

        # Threshold grid search
        entry_candidates = [0.001, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02]
        exit_candidates = [0.0, 0.001, 0.003, 0.005]
        try:
            threshold_report = optimize_threshold_walk_forward(
                strategy_events,
                entry_thresholds=entry_candidates,
                exit_thresholds=exit_candidates,
                n_splits=settings.validation.walk_forward_splits,
                test_size=settings.validation.test_size,
                purge=settings.validation.purge,
                embargo=settings.validation.embargo,
                base_cost_bps=settings.costs.base_cost_bps,
                min_trade_count=3,
            )
            grid = threshold_report.grid
            if not grid.empty:
                optimization_results[proxy_symbol] = {
                    "best_entry_threshold": threshold_report.recommended_entry_threshold,
                    "best_exit_threshold": threshold_report.recommended_exit_threshold,
                    "net_return": float(grid.iloc[0]["net_return"]),
                    "trade_count": int(grid.iloc[0]["trade_count"]),
                    "threshold_source": "purged_walk_forward",
                    "fold_results": threshold_report.fold_results.to_dict("records"),
                }
                print(f"  {proxy_symbol}: signal={selected_signal}, "
                      f"entry={threshold_report.recommended_entry_threshold:.4f}, "
                      f"exit={threshold_report.recommended_exit_threshold:.4f}, "
                      f"net_return={grid.iloc[0]['net_return']:.4f}, "
                      f"trades={int(grid.iloc[0]['trade_count'])}")
        except Exception as exc:
            print(f"  {proxy_symbol}: optimization failed — {exc}")

    # ---- Step 6: Validation ----
    print("\n[6/6] Running validation diagnostics...")
    validation_results: dict[str, dict] = {}
    promotion_results: dict[str, dict] = {}
    for proxy_symbol, opt in optimization_results.items():
        proxy_features = strategy_feature_frames.get(
            proxy_symbol,
            features[features["proxy_symbol"] == proxy_symbol],
        )
        proxy_labels = labels_t[labels_t["proxy_symbol"] == proxy_symbol]
        selected_signal = signal_results.get(proxy_symbol, {}).get(
            "selected_signal", settings.strategy.signal_name
        )
        strategy_events = build_strategy_events(
            proxy_features, proxy_labels,
            signal_name=selected_signal,
            cost_bps=settings.costs.base_cost_bps,
        )
        if strategy_events.empty:
            continue

        bt = backtest_threshold_strategy(
            strategy_events,
            entry_threshold=opt["best_entry_threshold"],
            exit_threshold=opt["best_exit_threshold"],
            base_cost_bps=settings.costs.base_cost_bps,
        )
        if bt.equity_curve.empty:
            continue

        returns = bt.equity_curve["event_net_return"]
        try:
            dsr = deflated_sharpe_ratio(returns, trials=len(all_scores.columns))
        except Exception:
            dsr = None

        # Cost stress
        stress = pd.DataFrame()
        try:
            stress = run_cost_stress(
                strategy_events,
                entry_threshold=opt["best_entry_threshold"],
                exit_threshold=opt["best_exit_threshold"],
                stress_bps=[0] + settings.costs.stress_bps,
            )
            cost_survives = bool(stress.iloc[-1]["survives"])
        except Exception:
            cost_survives = False

        try:
            strategy_returns = build_signal_performance_matrix(proxy_features, proxy_labels)
            holdout_returns = None
            fold_results = opt.get("fold_results", [])
            if fold_results:
                holdout_returns = pd.Series(
                    [row.get("test_net_return", 0.0) for row in fold_results],
                    dtype=float,
                )
            validation_report = run_validation_suite(
                selected_signal=selected_signal,
                selected_returns=returns,
                strategy_returns=strategy_returns,
                cost_stress=stress,
                fold_ic=signal_results.get(proxy_symbol, {}).get("fold_ic", []),
                trials=max(1, len(strategy_returns.columns)),
                white_reality_bootstrap=250,
                random_state=42,
                holdout_returns=holdout_returns,
            )
        except Exception as exc:
            validation_report = None
            print(f"  {proxy_symbol}: validation suite failed — {exc}")

        validation_results[proxy_symbol] = {
            "dsr_sharpe": float(dsr.sharpe_ratio) if dsr else None,
            "dsr_probability": float(dsr.probability) if dsr else None,
            "dsr_passed": bool(dsr.passed) if dsr else False,
            "cost_stress_survives": cost_survives,
            "pbo": validation_report.pbo if validation_report else None,
            "white_reality_p_value": (
                validation_report.white_reality_p_value if validation_report else None
            ),
            "ic_stable_positive": (
                validation_report.ic_stable_positive if validation_report else False
            ),
            "promoted": validation_report.promoted if validation_report else False,
            "failed_reasons": (
                validation_report.failed_reasons
                if validation_report
                else ["validation_suite_failed"]
            ),
        }
        coupling_info = next(
            (pair for pair in coupling_report.pairs if pair.proxy_symbol == proxy_symbol),
            None,
        )
        coupling_promoted = bool(coupling_info and coupling_info.coupled)
        final_promoted = bool(coupling_promoted and validation_results[proxy_symbol]["promoted"])
        failed_reasons = list(validation_results[proxy_symbol]["failed_reasons"])
        if not coupling_promoted:
            failed_reasons.append("coupling_not_promoted")
        promotion_results[proxy_symbol] = {
            "promoted": final_promoted,
            "failed_reasons": failed_reasons if not final_promoted else [],
            "self_check": (
                "historical validation and coupling passed"
                if final_promoted
                else "promotion blocked by calibration gates"
            ),
        }
        if dsr:
            print(f"  {proxy_symbol}: SR={dsr.sharpe_ratio:.2f}, "
                  f"DSR_p={dsr.probability:.3f} "
                  f"{'✅' if dsr.passed else '❌'}, "
                  f"cost_stress={'✅' if cost_survives else '❌'}")

    if promotion_results:
        final_artifacts: list[CouplingArtifact] = []
        for pair in coupling_report.pairs:
            promoted = bool(
                promotion_results.get(pair.proxy_symbol, {}).get("promoted", False)
            )
            final_artifacts.append(
                CouplingArtifact(
                    proxy_symbol=pair.proxy_symbol,
                    market=pair.market,
                    promoted=promoted,
                    granger_p=pair.bh_granger_p,
                    ardl_p=pair.bh_ardl_p,
                    dtw_p=pair.bh_dtw_p,
                    sample_count=pair.sample_count,
                    as_of=datetime.now().date().isoformat(),
                )
            )
        persist_coupling_artifacts(store, final_artifacts)

    # ---- Persist research artifacts ----
    artifacts_dir = Path(settings.storage.parquet_dir).parent / "research"
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    research_output = {
        "timestamp": datetime.now().isoformat(),
        "universe": str(universe_path),
        "signal_name": settings.strategy.signal_name,
        "research_price_mode": _research_price_mode(settings),
        "daily_history_period": (
            settings.data.daily_history_period
            if _research_price_mode(settings) == "daily"
            else None
        ),
        "price_approximation": (
            "daily_close_as_event_time_proxy"
            if _research_price_mode(settings) == "daily"
            else "intraday_event_time"
        ),
        "coupling": {
            p.proxy_symbol: {
                "market": p.market,
                "coupled": p.coupled,
                "sample_count": p.sample_count,
            "a_to_t_beta": p.a_to_t_beta,
            "a_to_t_ic": p.a_to_t_ic,
            "a_to_t_stable_positive": p.a_to_t_stable_positive,
            "a_to_b_beta": p.a_to_b_beta,
            "a_to_b_ic": p.a_to_b_ic,
            "a_to_b_stable_positive": p.a_to_b_stable_positive,
            "cause_column": p.cause_column,
            "granger_p": p.bh_granger_p,
            "ardl_p": p.bh_ardl_p,
            "dtw_p": p.bh_dtw_p,
            "rejection_reasons": p.rejection_reasons,
        }
        for p in coupling_report.pairs
    },
    "signal": signal_results,
    "feature_model": feature_model_results,
        "optimization": optimization_results,
        "validation": validation_results,
        "promotion": promotion_results,
    }

    output_path = artifacts_dir / "research_results.json"
    output_path.write_text(json.dumps(research_output, indent=2, default=str))
    print(f"\n  Research artifacts saved to {output_path}")

    print("\n" + "=" * 60)
    print("  RESEARCH COMPLETE")
    print("=" * 60)

    return research_output


# ---------------------------------------------------------------------------
# Daily pipeline
# ---------------------------------------------------------------------------


def daily_pipeline(
    universe_path: str | Path,
    settings_path: str | Path,
    *,
    skip_collect: bool = False,
) -> list[str]:
    """Run the daily 15:50 ET pipeline.

    Collects today's bars, scores each proxy, and produces execution plan
    alerts for any triggered signals.

    Returns a list of alert messages sent (or formatted in dry-run mode).
    """
    universe = load_universe(universe_path)
    settings = load_settings(settings_path)
    store = MarketDataStore(
        Path(settings.storage.database_path),
        Path(settings.storage.parquet_dir),
    )

    now = datetime.now().strftime("%Y-%m-%d %H:%M ET")

    print("\n" + "=" * 60)
    print(f"  DAILY PIPELINE — {now}")
    print("=" * 60)

    # ---- Load research artifacts ----
    research_path = Path(settings.storage.parquet_dir).parent / "research" / "research_results.json"
    if not research_path.exists():
        print("  ⚠ No research artifacts found. Run 'lag-pipeline research' first.")
        return []
    research = json.loads(research_path.read_text())
    coupling_data = research.get("coupling", {})
    optimization_data = research.get("optimization", {})
    signal_data = research.get("signal", {})
    feature_model_data = research.get("feature_model", {})
    validation_data = research.get("validation", {})
    promotion_data = research.get("promotion", {})

    # ---- Step 1: Collect today's bars ----
    if not skip_collect:
        print("\n[1/4] Collecting today's bars...")
        _collect_live(universe, settings, store)
    else:
        print("\n[1/4] Skipping collection (--skip-collect)")

    # ---- Step 2: Build today's features ----
    print("\n[2/4] Building today's event features...")
    features, _, labels_t = _build_events(universe, settings, store)
    features = _add_us_basket_feature(features, universe)
    if features.empty:
        print("  ⚠ No features for today. Market may be closed.")
        return []
    print(f"  {len(features)} feature rows")

    # ---- Step 3: Score and decide ----
    print("\n[3/4] Scoring signals and checking thresholds...")
    alerts_sent: list[str] = []
    decisions_to_persist: list[TradeDecision] = []

    for proxy_symbol in universe.all_proxy_symbols:
        proxy_rows = features[features["proxy_symbol"] == proxy_symbol].copy()
        if proxy_rows.empty:
            continue

        selected_signal = signal_data.get(proxy_symbol, {}).get(
            "selected_signal", settings.strategy.signal_name
        )
        if selected_signal == "controlled_linear_features":
            proxy_rows = _apply_feature_model_score(
                proxy_rows,
                feature_model_data.get(proxy_symbol, {}),
            )
        proxy_rows["score"] = score_events(proxy_rows, selected_signal).values

        # Use the most recent event row (today)
        today_row = proxy_rows.iloc[-1]
        today_score = float(today_row["score"])
        market_name = universe.foreign_market_by_proxy.get(proxy_symbol, "Unknown")
        data_freshness = _feature_freshness_summary(today_row)

        # Get thresholds from research
        opt = optimization_data.get(proxy_symbol, {})
        entry_threshold = opt.get(
            "best_entry_threshold", settings.strategy.entry_threshold
        )
        exit_threshold = opt.get(
            "best_exit_threshold", settings.strategy.exit_threshold
        )
        threshold_source = opt.get("threshold_source", "settings")

        freshness_ok, data_freshness, freshness_reason = _feature_freshness_check(
            today_row,
            max_age_minutes=settings.data.max_live_bar_age_minutes,
        )
        if not freshness_ok:
            msg = format_no_trade_summary(
                timestamp=now,
                proxy_symbol=proxy_symbol,
                market=market_name,
                signal_name=selected_signal,
                score=today_score,
                entry_threshold=entry_threshold,
                reason=f"stale_data: {freshness_reason}",
            )
            alerts_sent.append(msg)
            print(f"  {proxy_symbol}: NO TRADE (stale data: {freshness_reason})")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="stale_data",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=0.0,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status="unknown",
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_data.get(proxy_symbol, {}),
                        validation=validation_data.get(proxy_symbol, {}),
                        promotion=promotion_data.get(proxy_symbol, {}),
                        self_check=f"freshness gate failed: {freshness_reason}",
                    ),
                )
            )
            continue

        # Check coupling
        coupling_info = coupling_data.get(proxy_symbol, {})
        is_coupled = coupling_info.get("coupled", False)
        promotion_info = promotion_data.get(proxy_symbol, {})
        validation_info = validation_data.get(proxy_symbol, {})
        validation_promoted = bool(
            promotion_info.get(
                "promoted",
                validation_info.get("promoted", is_coupled),
            )
        )

        # ---- Decision ----
        if today_score < entry_threshold:
            msg = format_no_trade_summary(
                timestamp=now,
                proxy_symbol=proxy_symbol,
                market=market_name,
                signal_name=selected_signal,
                score=today_score,
                entry_threshold=entry_threshold,
                reason=f"Score {today_score:+.4f} below entry threshold {entry_threshold:+.4f}",
            )
            alerts_sent.append(msg)
            print(f"  {proxy_symbol}: NO TRADE (score={today_score:+.4f} < {entry_threshold:+.4f})")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="score_below_threshold",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=0.0,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="score below calibrated threshold",
                    ),
                )
            )
            continue

        if not is_coupled:
            msg = format_no_trade_summary(
                timestamp=now,
                proxy_symbol=proxy_symbol,
                market=market_name,
                signal_name=selected_signal,
                score=today_score,
                entry_threshold=entry_threshold,
                reason="Coupling not confirmed in research scan",
            )
            alerts_sent.append(msg)
            print(f"  {proxy_symbol}: NO TRADE (not coupled)")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="coupling_not_promoted",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=0.0,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="coupling scan did not promote this proxy",
                    ),
                )
            )
            continue

        if not validation_promoted:
            reasons = promotion_info.get(
                "failed_reasons",
                validation_info.get("failed_reasons", ["validation_not_promoted"]),
            )
            reason_text = ", ".join(str(item) for item in reasons) or "validation_not_promoted"
            msg = format_no_trade_summary(
                timestamp=now,
                proxy_symbol=proxy_symbol,
                market=market_name,
                signal_name=selected_signal,
                score=today_score,
                entry_threshold=entry_threshold,
                reason=f"Validation/promotion gates not passed: {reason_text}",
            )
            alerts_sent.append(msg)
            print(f"  {proxy_symbol}: NO TRADE (validation not promoted)")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="validation_not_promoted",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=0.0,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status="not_promoted",
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="validation or paper decay gate blocked trade",
                    ),
                )
            )
            continue

        # ---- Build execution plan ----
        print(f"  {proxy_symbol}: SIGNAL TRIGGERED (score={today_score:+.4f})")

        # Estimate expected return
        # Load historical strategy events for prediction
        try:
            hist_features = store.read_table("features_a_t")
            hist_labels = store.read_table("labels_t_t_plus_1")
            hist_features = _add_us_basket_feature(hist_features, universe)
            proxy_hist_f = hist_features[hist_features["proxy_symbol"] == proxy_symbol]
            if selected_signal == "controlled_linear_features":
                proxy_hist_f = _apply_feature_model_score(
                    proxy_hist_f,
                    feature_model_data.get(proxy_symbol, {}),
                )
            proxy_hist_l = hist_labels[hist_labels["proxy_symbol"] == proxy_symbol]
            hist_scores = score_events(proxy_hist_f, selected_signal)
            merged_hist = proxy_hist_f.copy()
            merged_hist["score"] = hist_scores.values
            merged_hist = merged_hist.merge(
                proxy_hist_l[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
                on=["event_date", "proxy_symbol"],
                how="inner",
            )
            expected_net = predict_expected_return_today(
                historical_scores=merged_hist["score"],
                historical_returns=merged_hist["return_t_t_plus_1"],
                today_score=today_score,
                cost_bps=settings.costs.base_cost_bps,
            )
        except Exception as exc:
            print(f"  {proxy_symbol}: NO TRADE (expected return unavailable: {exc})")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="expected_return_unavailable",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=0.0,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check=f"expected return unavailable: {exc}",
                    ),
                )
            )
            continue
        cost_bps = settings.costs.base_cost_bps
        expected_gross = expected_net + cost_bps / 10_000

        if expected_net <= 0:
            print(f"  {proxy_symbol}: NO TRADE (expected_net={expected_net:+.4f} ≤ 0)")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="expected_net_return_non_positive",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=expected_net,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="expected net return non-positive",
                    ),
                )
            )
            continue

        # Get entry price estimate from proxy bars
        entry_price = _get_latest_proxy_price(store, proxy_symbol)
        if entry_price <= 0:
            print(f"  {proxy_symbol}: NO TRADE (could not determine entry price)")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="entry_price_missing",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=expected_net,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="entry price unavailable",
                    ),
                )
            )
            continue

        # Position sizing — compute Kelly inputs from historical data
        leveraged = proxy_symbol in universe.leveraged_proxies
        hist_returns = merged_hist["return_t_t_plus_1"].astype(float).dropna()
        sigma2 = max(float(hist_returns.var()), 0.0001)
        # Standard error of the expected return estimate from OLS
        se_mu = max(float(hist_returns.std() / (len(hist_returns) ** 0.5)), 1e-6)
        caps = PositionCaps(
            account_equity=settings.sizing.account_equity,
            max_account_risk_fraction=settings.sizing.max_account_risk_fraction,
            max_etf_notional_fraction=settings.sizing.max_etf_notional_fraction,
            leveraged_etf_fraction_multiplier=settings.sizing.leveraged_etf_fraction_multiplier,
        )
        position = uncertainty_adjusted_kelly(
            mu_hat=expected_gross,
            se_mu=se_mu,
            sigma2=sigma2,
            price=entry_price,
            caps=caps,
            k_fraction=settings.sizing.k_fraction,
            z_score=settings.sizing.z_score,
            leveraged=leveraged,
        )

        if position.shares == 0:
            print(f"  {proxy_symbol}: NO TRADE (Kelly sizing = 0 shares)")
            decisions_to_persist.append(
                _trade_decision(
                    proxy_symbol=proxy_symbol,
                    market=market_name,
                    action="NO_TRADE",
                    reason="position_size_zero",
                    score=today_score,
                    entry_threshold=entry_threshold,
                    expected_net_return=expected_net,
                    shares=0,
                    as_of=today_row["event_date"],
                    data_freshness=data_freshness,
                    threshold_source=threshold_source,
                    validation_status=_validation_status(validation_promoted),
                    evidence_json=_decision_evidence(
                        selected_signal=selected_signal,
                        coupling=coupling_info,
                        validation=validation_info,
                        promotion=promotion_info,
                        self_check="position size rounded to zero",
                    ),
                )
            )
            continue

        active_trade = load_active_trade(store, proxy_symbol)
        decision = evaluate_viability(
            SignalCandidate(
                proxy_symbol=proxy_symbol,
                market=market_name,
                signal_name=selected_signal,
                score=today_score,
                entry_threshold=entry_threshold,
                expected_net_return=expected_net,
                liquidity_ok=True,
                model_health_ok=True,
                shares=position.shares,
                as_of=pd.Timestamp(today_row["event_date"]).date(),
            ),
            coupling=CouplingArtifact(
                proxy_symbol=proxy_symbol,
                market=market_name,
                promoted=is_coupled,
                granger_p=coupling_info.get("granger_p", 1.0),
                ardl_p=coupling_info.get("ardl_p", 1.0),
                dtw_p=coupling_info.get("dtw_p", 1.0),
                sample_count=0,
                as_of=str(today_row["event_date"]),
            ),
            active_trade=active_trade,
        )
        decisions_to_persist.append(decision)
        if decision.action != "BUY":
            print(f"  {proxy_symbol}: NO TRADE ({decision.reason})")
            continue

        # Build execution plan
        stop_price = round(entry_price * (1 - settings.strategy.stop_loss_pct), 2)
        plan = ExecutionPlan(
            timestamp=now,
            action="BUY",
            proxy_symbol=proxy_symbol,
            market=market_name,
            signal_name=selected_signal,
            score=today_score,
            entry_threshold=entry_threshold,
            exit_threshold=exit_threshold,
            coupling=CouplingStatus(
                granger_p=coupling_info.get("granger_p", 1.0),
                ardl_p=coupling_info.get("ardl_p", 1.0),
                dtw_p=coupling_info.get("dtw_p", 1.0),
                volatility_ok=True,
                promoted=is_coupled,
            ),
            position=position,
            entry_price=entry_price,
            stop_price=stop_price,
            target_description="Next session close",
            max_hold_events=settings.strategy.max_holding_events,
            expected_gross_return=expected_gross,
            expected_net_return=expected_net,
            cost_estimate_bps=cost_bps,
            account_equity=settings.sizing.account_equity,
        )

        plan_text = format_execution_plan(plan)
        print(plan_text)

        # ---- Step 4: Send alert ----
        token = os.environ.get(settings.alerts.token_env, "")
        chat_id = os.environ.get(settings.alerts.chat_id_env, "")
        result = send_telegram_message(
            token=token,
            chat_id=chat_id,
            text=plan_text,
            dry_run=settings.alerts.dry_run,
        )
        if result.dry_run:
            print("  📝 Alert formatted (dry run mode)")
        else:
            print(f"  📨 Alert sent: {'✅' if result.sent else '❌'}")
        if result.dry_run or result.sent:
            persist_active_trade(
                store,
                ActiveTrade(
                    proxy_symbol=proxy_symbol,
                    entry_date=str(today_row["event_date"]),
                    action="BUY",
                    entry_price=entry_price,
                    shares=position.shares,
                ),
            )
        alerts_sent.append(plan_text)

    if not alerts_sent:
        print("\n  No trades triggered today.")
    if decisions_to_persist:
        persist_trade_decisions(store, decisions_to_persist)

    print("\n" + "=" * 60)
    print("  DAILY PIPELINE COMPLETE")
    print("=" * 60)

    return alerts_sent


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _collect_research_data(
    universe: Universe,
    settings: Settings,
    store: MarketDataStore,
) -> None:
    if _research_price_mode(settings) == "daily":
        _collect_daily_research_prices(universe, settings, store)
    else:
        _collect_bars(universe, settings, store)


def _collect_daily_research_prices(
    universe: Universe,
    settings: Settings,
    store: MarketDataStore,
) -> None:
    """Download long-history daily OHLCV for research-mode event tables."""
    if settings.data.provider.lower() != "yfinance":
        raise ValueError("daily research mode currently supports provider='yfinance'")
    symbols = _daily_research_symbols(universe)
    print(f"  Downloading {len(symbols)} daily symbols: {', '.join(symbols[:8])}...")
    provider = YFinanceProvider()
    prices = provider.download_daily_prices(
        YFinanceDailyRequest(
            symbols=symbols,
            period=settings.data.daily_history_period,
            auto_adjust=True,
        )
    )
    store.upsert_table("daily_prices", prices, key_columns=["symbol", "session_date"])
    print(f"  Stored {len(prices)} daily price rows")


def _collect_bars(universe: Universe, settings: Settings, store: MarketDataStore) -> None:
    """Download historical bars for all symbols in the universe."""
    symbols = universe.all_collect_symbols
    print(f"  Downloading {len(symbols)} symbols: {', '.join(symbols[:8])}...")
    if settings.data.provider.lower() == "polygon":
        provider = PolygonProvider(api_key_env=settings.data.polygon_api_key_env)
        start_date, end_date = _history_period_dates(settings.data.history_period)
        bars = provider.download_aggregate_bars(
            PolygonBarsRequest(
                symbols=symbols,
                start_date=start_date,
                end_date=end_date,
                multiplier=_interval_minutes(settings.data.intraday_interval),
                timespan="minute",
            )
        )
    else:
        provider = YFinanceProvider()
        bars = provider.download_bars(
            YFinanceRequest(
                symbols=symbols,
                period=settings.data.history_period,
                interval=settings.data.intraday_interval,
                prepost=settings.data.prepost,
            )
        )
    store.upsert_table("bars_raw", bars, key_columns=["symbol", "timestamp"])
    print(f"  Stored {len(bars)} bar rows")
    _collect_daily_sidecar(universe, settings, store)


def _collect_live(universe: Universe, settings: Settings, store: MarketDataStore) -> None:
    """Download today's bars for all symbols."""
    symbols = universe.all_collect_symbols
    if settings.data.provider.lower() == "polygon":
        provider = PolygonProvider(api_key_env=settings.data.polygon_api_key_env)
        today = datetime.now().date().isoformat()
        bars = provider.download_aggregate_bars(
            PolygonBarsRequest(
                symbols=symbols,
                start_date=today,
                end_date=today,
                multiplier=_interval_minutes(settings.data.intraday_interval),
                timespan="minute",
            )
        )
    else:
        provider = YFinanceProvider()
        bars = provider.download_bars(
            YFinanceRequest(symbols=symbols, period="1d", interval="5m")
        )
    store.upsert_table("bars_raw", bars, key_columns=["symbol", "timestamp"])
    print(f"  Stored {len(bars)} live bar rows")


def _build_research_events(
    universe: Universe, settings: Settings, store: MarketDataStore
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if _research_price_mode(settings) == "daily":
        return _build_daily_research_events(universe, settings, store)
    return _build_events(universe, settings, store)


def _build_daily_research_events(
    universe: Universe, settings: Settings, store: MarketDataStore
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Build research event tables from cached daily OHLCV."""
    if not store.table_exists("daily_prices"):
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

    daily_prices = store.read_table("daily_prices")
    tables = build_daily_event_tables(
        daily_prices=daily_prices,
        us_symbols=universe.us_feature_symbols,
        proxy_symbols=universe.all_proxy_symbols,
        foreign_market_by_proxy=universe.foreign_market_by_proxy,
        foreign_symbol_by_market=_foreign_symbol_by_market(universe),
        event_time=universe.host.event_time,
        us_timezone=universe.host.timezone,
        vix_symbols=universe.host.volatility_symbols or None,
        sector_symbols=universe.host.sector_symbols or None,
        fx_symbol_by_proxy=universe.fx_symbol_by_proxy or None,
    )

    store.write_table("features_a_t", tables.features_a_t)
    store.write_table("labels_b_t_plus_1", tables.labels_b_t_plus_1)
    store.write_table("labels_t_t_plus_1", tables.labels_t_t_plus_1)

    return tables.features_a_t, tables.labels_b_t_plus_1, tables.labels_t_t_plus_1


def _build_events(
    universe: Universe, settings: Settings, store: MarketDataStore
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Build event tables from stored bars."""
    if not store.table_exists("bars_raw"):
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

    bars = store.read_table("bars_raw")
    us_symbols = universe.us_feature_symbols
    proxy_symbols = universe.all_proxy_symbols

    us_bars = bars[bars["symbol"].isin(us_symbols)]
    proxy_bars = bars[bars["symbol"].isin(proxy_symbols)]

    # Optional extra data
    vix_bars = bars[bars["symbol"].isin(universe.host.volatility_symbols)]
    sector_bars = bars[bars["symbol"].isin(universe.host.sector_symbols)]
    fx_symbols = list(universe.fx_symbol_by_proxy.values())
    fx_bars = bars[bars["symbol"].isin(fx_symbols)]
    foreign_sessions = (
        store.read_table("foreign_sessions")
        if store.table_exists("foreign_sessions")
        else pd.DataFrame(columns=["session_date", "market", "symbol", "open", "close"])
    )

    tables = build_event_tables(
        us_bars=us_bars,
        proxy_bars=proxy_bars,
        foreign_sessions=foreign_sessions,
        us_symbols=us_symbols,
        proxy_symbols=proxy_symbols,
        foreign_market_by_proxy=universe.foreign_market_by_proxy,
        event_time=universe.host.event_time,
        vix_bars=vix_bars if not vix_bars.empty else None,
        sector_bars=sector_bars if not sector_bars.empty else None,
        sector_symbols=universe.host.sector_symbols or None,
        fx_bars=fx_bars if not fx_bars.empty else None,
        fx_symbol_by_proxy=universe.fx_symbol_by_proxy or None,
    )

    # Persist
    if not tables.features_a_t.empty:
        store.write_table("features_a_t", tables.features_a_t)
    if not tables.labels_b_t_plus_1.empty and not tables.labels_b_t_plus_1.columns.empty:
        store.write_table("labels_b_t_plus_1", tables.labels_b_t_plus_1)
    if not tables.labels_t_t_plus_1.empty:
        store.write_table("labels_t_t_plus_1", tables.labels_t_t_plus_1)

    return tables.features_a_t, tables.labels_b_t_plus_1, tables.labels_t_t_plus_1


def _get_latest_proxy_price(store: MarketDataStore, proxy_symbol: str) -> float:
    """Get the most recent close price for a proxy from stored bars."""
    try:
        bars = store.read_table("bars_raw")
        proxy_bars = bars[bars["symbol"] == proxy_symbol].sort_values("timestamp")
        if proxy_bars.empty:
            return 0.0
        return float(proxy_bars.iloc[-1]["close"])
    except Exception:
        return 0.0


def _add_us_basket_feature(features: pd.DataFrame, universe: Universe) -> pd.DataFrame:
    if features.empty:
        return features
    columns = [
        f"{symbol}_intraday_return_to_event"
        for symbol in universe.us_feature_symbols
        if f"{symbol}_intraday_return_to_event" in features.columns
    ]
    if not columns:
        return features
    out = features.copy()
    out["us_basket_intraday_return_to_event"] = out[columns].astype(float).mean(axis=1)
    return out


def _apply_feature_model_score(features: pd.DataFrame, model: dict) -> pd.DataFrame:
    if features.empty:
        return features
    out = features.copy()
    score_column = model.get("score_column", "controlled_linear_score")
    out[score_column] = score_feature_model(out, model).values
    return out


def _trade_decision(
    *,
    proxy_symbol: str,
    market: str,
    action: str,
    reason: str,
    score: float,
    entry_threshold: float,
    expected_net_return: float,
    shares: int,
    as_of,
    data_freshness: str = "unknown",
    threshold_source: str = "settings",
    validation_status: str = "unknown",
    evidence_json: str = "{}",
) -> TradeDecision:
    return TradeDecision(
        proxy_symbol=proxy_symbol,
        market=market,
        action=action,
        reason=reason,
        score=score,
        entry_threshold=entry_threshold,
        expected_net_return=expected_net_return,
        shares=shares,
        as_of=pd.Timestamp(as_of).date().isoformat(),
        data_freshness=data_freshness,
        threshold_source=threshold_source,
        validation_status=validation_status,
        evidence_json=evidence_json,
    )


def _feature_freshness_check(
    row: pd.Series,
    *,
    max_age_minutes: float,
) -> tuple[bool, str, str]:
    timestamp = row.get("latest_feature_timestamp_utc")
    if timestamp is None or pd.isna(timestamp):
        return False, "unknown", "missing latest_feature_timestamp_utc"
    try:
        ts = pd.Timestamp(timestamp)
    except Exception:
        return False, "unknown", "invalid latest_feature_timestamp_utc"
    if ts.tzinfo is None:
        return (
            False,
            f"latest_feature_timestamp_utc={ts.isoformat()}; timezone_naive",
            "timezone_naive latest_feature_timestamp_utc",
        )
    ts_utc = ts.tz_convert("UTC")
    checked_at = pd.Timestamp.now(tz="UTC")
    age_minutes = (checked_at - ts_utc).total_seconds() / 60
    summary = (
        f"latest_feature_timestamp_utc={ts_utc.isoformat()}, "
        f"age_minutes={age_minutes:.1f}, "
        f"max_age_minutes={max_age_minutes:.1f}"
    )
    if age_minutes < -2:
        return False, summary, "feature timestamp is in the future"
    if age_minutes > max_age_minutes:
        return False, summary, "latest feature bar is stale"
    return True, summary, ""


def _feature_freshness_summary(row: pd.Series) -> str:
    timestamp = row.get("latest_feature_timestamp_utc")
    if timestamp is None or pd.isna(timestamp):
        return "unknown"
    try:
        ts = pd.Timestamp(timestamp)
    except Exception:
        return "unknown"
    return f"latest_feature_timestamp_utc={ts.isoformat()}"


def _history_period_dates(period: str) -> tuple[str, str]:
    today = datetime.now().date()
    if period.endswith("d"):
        try:
            days = int(period[:-1])
        except ValueError:
            days = 60
    else:
        days = 60
    start = today - timedelta(days=days)
    return start.isoformat(), today.isoformat()


def _interval_minutes(interval: str) -> int:
    if interval.endswith("m"):
        try:
            return max(1, int(interval[:-1]))
        except ValueError:
            return 5
    return 5


def _validation_status(promoted: bool) -> str:
    return "promoted" if promoted else "not_promoted"


def _decision_evidence(
    *,
    selected_signal: str,
    coupling: dict,
    validation: dict,
    promotion: dict,
    self_check: str,
) -> str:
    return json.dumps(
        {
            "selected_signal": selected_signal,
            "coupling": coupling,
            "validation": validation,
            "promotion": promotion,
            "self_check": self_check,
        },
        default=str,
        sort_keys=True,
    )


def _coupling_sample_count(
    features: pd.DataFrame,
    labels_t: pd.DataFrame,
    proxy_symbol: str,
) -> int:
    proxy_features = features[features["proxy_symbol"] == proxy_symbol]
    proxy_labels = labels_t[labels_t["proxy_symbol"] == proxy_symbol]
    if proxy_features.empty or proxy_labels.empty:
        return 0
    merged = proxy_features.merge(
        proxy_labels[["event_date", "proxy_symbol", "return_t_t_plus_1"]],
        on=["event_date", "proxy_symbol"],
        how="inner",
    )
    return len(merged)


def _research_price_mode(settings: Settings) -> str:
    mode = settings.data.research_price_mode.lower()
    if mode not in {"intraday", "daily"}:
        raise ValueError(
            "data.research_price_mode must be either 'intraday' or 'daily'"
        )
    return mode


def _daily_research_symbols(universe: Universe) -> list[str]:
    symbols = set(universe.all_collect_symbols)
    symbols.update(
        market.foreign_symbol
        for market in universe.markets
        if market.foreign_symbol
    )
    return sorted(symbols)


def _foreign_symbol_by_market(universe: Universe) -> dict[str, str]:
    return {
        market.name: market.foreign_symbol
        for market in universe.markets
        if market.foreign_symbol
    }


def _collect_daily_sidecar(
    universe: Universe,
    settings: Settings,
    store: MarketDataStore,
) -> None:
    """Collect daily provider data that complements intraday feature bars."""
    market_by_symbol = {
        market.foreign_symbol: market.name
        for market in universe.markets
        if market.foreign_symbol
    }
    if not market_by_symbol:
        return

    provider_name = settings.data.daily_provider.lower()
    if provider_name == "none":
        return
    try:
        if provider_name == "gurufocus":
            provider = GuruFocusProvider(api_key_env=settings.data.guru_focus_api_key_env)
            daily_prices = provider.download_daily_prices(
                GuruFocusPriceRequest(
                    symbols=list(market_by_symbol),
                    start_date=settings.data.guru_focus_start_date,
                    end_date=settings.data.guru_focus_end_date,
                )
            )
            foreign_sessions = daily_prices_to_foreign_sessions(
                daily_prices,
                market_by_symbol=market_by_symbol,
            )
        elif provider_name == "eodhd":
            provider = EODHDProvider(api_key_env=settings.data.eodhd_api_key_env)
            daily_prices = provider.download_daily_prices(
                EODHDPriceRequest(
                    symbols=list(market_by_symbol),
                    start_date=settings.data.guru_focus_start_date,
                    end_date=settings.data.guru_focus_end_date,
                )
            )
            foreign_sessions = eodhd_prices_to_foreign_sessions(
                daily_prices,
                market_by_symbol=market_by_symbol,
            )
        else:
            print(f"  Daily sidecar skipped: unsupported provider {provider_name}")
            return
    except Exception as exc:
        print(f"  {provider_name} daily sidecar skipped: {exc}")
        return

    store.upsert_table(
        "daily_prices",
        daily_prices,
        key_columns=["symbol", "session_date"],
    )
    store.upsert_table(
        "foreign_sessions",
        foreign_sessions,
        key_columns=["market", "symbol", "session_date"],
    )
    print(
        f"  Stored {len(daily_prices)} {provider_name} daily rows "
        f"and {len(foreign_sessions)} foreign sessions"
    )
