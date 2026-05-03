from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

try:
    from scripts.scan_signed_couplings import (
        WindowResult,
        apply_clean_overnight_filter,
        build_pair_frame,
        ensure_daily_prices_for_symbols,
        signed_hac,
        window_dict,
    )
except ModuleNotFoundError:
    from scan_signed_couplings import (  # type: ignore[no-redef]
        WindowResult,
        apply_clean_overnight_filter,
        build_pair_frame,
        ensure_daily_prices_for_symbols,
        signed_hac,
        window_dict,
    )
from time_lag_strategy.pipeline import ForeignMarket, load_universe
from time_lag_strategy.pipeline.cause_universe import load_cause_symbols
from time_lag_strategy.pipeline.settings_loader import load_settings
from time_lag_strategy.storage.duckdb_store import MarketDataStore


@dataclass(frozen=True)
class BinSpec:
    name: str
    start: object | None
    end: object


@dataclass(frozen=True)
class InteractionResult:
    delta: float
    p_value: float
    direction: str
    sample_count: int
    focus_sample_count: int
    rest_sample_count: int


@dataclass(frozen=True)
class DetectThenTestResult:
    detect: WindowResult
    test: WindowResult
    confirmed: bool


@dataclass(frozen=True)
class TimeBinnedTargetAnalysis:
    bins: list[dict[str, object]]
    focus: dict[str, object] | None
    interaction: InteractionResult
    detect_then_test: DetectThenTestResult


@dataclass(frozen=True)
class TimeBinnedPairAnalysis:
    market: str
    foreign_symbol: str
    proxy_symbol: str
    cause: str
    sample_count: int
    sample_start: object
    sample_end: object
    foreign: TimeBinnedTargetAnalysis
    proxy: TimeBinnedTargetAnalysis
    focus_agreement: bool
    detect_then_test_agreement: bool
    regime_score: float
    alignment_risk: bool


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Test time-binned signed coupling regimes, including 2019-2022."
    )
    parser.add_argument("--universe", default="config/universe.asia-core.toml")
    parser.add_argument("--settings", default="config/settings.daily-research.toml")
    parser.add_argument("--focus-start", default="2019-01-01")
    parser.add_argument("--focus-end", default="2022-12-31")
    parser.add_argument("--output", default="docs/time_binned_coupling_report.md")
    parser.add_argument(
        "--cause-symbols",
        help="Optional grouped TOML file of A-side cause symbols to scan instead of US index causes.",
    )
    parser.add_argument(
        "--fetch-missing-causes",
        action="store_true",
        help="Download missing daily rows for cause symbols into daily_prices before scanning.",
    )
    parser.add_argument(
        "--include-weekend-gaps",
        action="store_true",
        help="Include Friday/weekend and holiday-gap labels instead of clean overnight labels only.",
    )
    args = parser.parse_args()

    universe = load_universe(args.universe)
    settings = load_settings(args.settings)
    daily_path = Path(settings.storage.parquet_dir) / "daily_prices.parquet"
    if not daily_path.exists():
        raise SystemExit(f"daily price cache not found: {daily_path}")

    focus_start = pd.Timestamp(args.focus_start).date()
    focus_end = pd.Timestamp(args.focus_end).date()
    cause_symbols = (
        load_cause_symbols(args.cause_symbols)
        if args.cause_symbols
        else None
    )
    if args.fetch_missing_causes and cause_symbols:
        store = MarketDataStore(settings.storage.database_path, settings.storage.parquet_dir)
        daily_prices = store.read_table("daily_prices")
        daily_prices = ensure_daily_prices_for_symbols(
            daily_prices=daily_prices,
            symbols=cause_symbols,
            period=settings.data.daily_history_period,
            store=store,
        )
    else:
        daily_prices = pd.read_parquet(daily_path)
    analyses = scan_universe(
        daily_prices=daily_prices,
        markets=universe.markets,
        us_symbols=universe.us_feature_symbols,
        cause_symbols=cause_symbols,
        focus_start=focus_start,
        focus_end=focus_end,
        clean_overnight=not args.include_weekend_gaps,
    )
    markdown = render_markdown(
        universe_path=args.universe,
        settings_path=args.settings,
        daily_path=str(daily_path),
        focus_start=focus_start,
        focus_end=focus_end,
        analyses=analyses,
        clean_overnight=not args.include_weekend_gaps,
        cause_symbols_path=args.cause_symbols,
    )
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(output_path),
                "candidate_count": len(analyses),
                "focus_agreements": sum(item.focus_agreement for item in analyses),
                "detect_then_test_agreements": sum(
                    item.detect_then_test_agreement for item in analyses
                ),
                "top_regime_scores": [
                    {
                        "market": item.market,
                        "proxy": item.proxy_symbol,
                        "cause": item.cause,
                        "score": item.regime_score,
                    }
                    for item in sorted(
                        analyses,
                        key=lambda result: result.regime_score,
                        reverse=True,
                    )[:10]
                ],
            },
            indent=2,
            default=str,
        )
    )


def default_bins() -> list[BinSpec]:
    return [
        BinSpec("pre-2013", None, pd.Timestamp("2012-12-31").date()),
        BinSpec("2013-2015", pd.Timestamp("2013-01-01").date(), pd.Timestamp("2015-12-31").date()),
        BinSpec("2016-2018", pd.Timestamp("2016-01-01").date(), pd.Timestamp("2018-12-31").date()),
        BinSpec("2019-2022", pd.Timestamp("2019-01-01").date(), pd.Timestamp("2022-12-31").date()),
        BinSpec("2023-2026", pd.Timestamp("2023-01-01").date(), pd.Timestamp("2026-12-31").date()),
    ]


def slice_bin(frame: pd.DataFrame, bin_spec: BinSpec) -> pd.DataFrame:
    dates = pd.to_datetime(frame["event_date"]).dt.date
    mask = dates <= bin_spec.end
    if bin_spec.start is not None:
        mask &= dates >= bin_spec.start
    return frame[mask].copy()


def analyze_bin(frame: pd.DataFrame, *, target_col: str, bin_spec: BinSpec) -> dict[str, object]:
    chunk = slice_bin(frame, bin_spec)
    evidence = signed_hac(chunk["cause_return"], chunk[target_col])
    result = window_dict(evidence)
    result["bin"] = bin_spec.name
    result["start"] = chunk["event_date"].min() if not chunk.empty else bin_spec.start
    result["end"] = chunk["event_date"].max() if not chunk.empty else bin_spec.end
    return result


def focus_vs_rest_interaction(
    frame: pd.DataFrame,
    *,
    target_col: str,
    focus_start: object,
    focus_end: object,
) -> InteractionResult:
    clean = frame[["event_date", "cause_return", target_col]].replace(
        [np.inf, -np.inf],
        np.nan,
    ).dropna()
    if len(clean) < 20:
        return InteractionResult(0.0, 1.0, "none", len(clean), 0, len(clean))
    event_dates = pd.to_datetime(clean["event_date"]).dt.date
    in_focus = ((event_dates >= focus_start) & (event_dates <= focus_end)).astype(float)
    focus_count = int(in_focus.sum())
    rest_count = int(len(clean) - focus_count)
    if focus_count < 8 or rest_count < 8:
        return InteractionResult(0.0, 1.0, "none", len(clean), focus_count, rest_count)

    cause = clean["cause_return"].astype(float)
    design = pd.DataFrame(
        {
            "const": 1.0,
            "cause": cause,
            "focus": in_focus,
            "cause_x_focus": cause * in_focus,
        }
    )
    fitted = sm.OLS(clean[target_col].astype(float), design).fit(
        cov_type="HAC",
        cov_kwds={"maxlags": 1},
    )
    delta = float(fitted.params["cause_x_focus"])
    p_value = float(fitted.pvalues["cause_x_focus"])
    direction = "none"
    if p_value <= 0.05:
        direction = "positive" if delta > 0 else "negative" if delta < 0 else "none"
    return InteractionResult(
        delta=delta,
        p_value=p_value,
        direction=direction,
        sample_count=len(clean),
        focus_sample_count=focus_count,
        rest_sample_count=rest_count,
    )


def detect_then_test(
    frame: pd.DataFrame,
    *,
    target_col: str,
    detect_start: object,
    detect_end: object,
    test_start: object,
    test_end: object,
) -> DetectThenTestResult:
    detect_frame = slice_bin(frame, BinSpec("detect", detect_start, detect_end))
    test_frame = slice_bin(frame, BinSpec("test", test_start, test_end))
    detect = signed_hac(detect_frame["cause_return"], detect_frame[target_col])
    test = signed_hac(test_frame["cause_return"], test_frame[target_col])
    confirmed = detect.direction != "none" and detect.direction == test.direction
    return DetectThenTestResult(detect=detect, test=test, confirmed=confirmed)


def scan_universe(
    *,
    daily_prices: pd.DataFrame,
    markets: list[ForeignMarket],
    us_symbols: list[str],
    focus_start: object,
    focus_end: object,
    cause_symbols: list[str] | None = None,
    clean_overnight: bool = True,
) -> list[TimeBinnedPairAnalysis]:
    causes = cause_symbols if cause_symbols is not None else ["us_basket", *us_symbols]
    analyses: list[TimeBinnedPairAnalysis] = []
    for market in markets:
        for proxy_symbol in market.proxies:
            for cause in causes:
                frame = build_pair_frame(
                    daily_prices,
                    cause_symbol=cause,
                    foreign_symbol=market.foreign_symbol,
                    proxy_symbol=proxy_symbol,
                    us_symbols=us_symbols,
                )
                if clean_overnight:
                    frame = apply_clean_overnight_filter(frame)
                if frame.empty:
                    continue
                analyses.append(
                    analyze_pair_bins(
                        frame=frame,
                        market=market,
                        proxy_symbol=proxy_symbol,
                        cause=cause,
                        focus_start=focus_start,
                        focus_end=focus_end,
                    )
                )
    return analyses


def analyze_pair_bins(
    *,
    frame: pd.DataFrame,
    market: ForeignMarket,
    proxy_symbol: str,
    cause: str,
    focus_start: object,
    focus_end: object,
) -> TimeBinnedPairAnalysis:
    foreign = analyze_target_bins(
        frame=frame,
        target_col="foreign_return_t_plus_1",
        focus_start=focus_start,
        focus_end=focus_end,
    )
    proxy = analyze_target_bins(
        frame=frame,
        target_col="proxy_return_t_plus_1",
        focus_start=focus_start,
        focus_end=focus_end,
    )
    focus_agreement = _directions_agree(
        _analysis_direction(foreign.focus),
        _analysis_direction(proxy.focus),
    )
    detect_then_test_agreement = (
        foreign.detect_then_test.confirmed
        and proxy.detect_then_test.confirmed
        and foreign.detect_then_test.detect.direction == proxy.detect_then_test.detect.direction
    )
    return TimeBinnedPairAnalysis(
        market=market.name,
        foreign_symbol=market.foreign_symbol,
        proxy_symbol=proxy_symbol,
        cause=cause,
        sample_count=len(frame),
        sample_start=frame["event_date"].min(),
        sample_end=frame["event_date"].max(),
        foreign=foreign,
        proxy=proxy,
        focus_agreement=focus_agreement,
        detect_then_test_agreement=detect_then_test_agreement,
        regime_score=_regime_score(foreign, proxy, focus_agreement, detect_then_test_agreement),
        alignment_risk=market.name.lower() == "india",
    )


def analyze_target_bins(
    *,
    frame: pd.DataFrame,
    target_col: str,
    focus_start: object,
    focus_end: object,
) -> TimeBinnedTargetAnalysis:
    bins = [analyze_bin(frame, target_col=target_col, bin_spec=item) for item in default_bins()]
    focus = next((item for item in bins if item["bin"] == "2019-2022"), None)
    interaction = focus_vs_rest_interaction(
        frame,
        target_col=target_col,
        focus_start=focus_start,
        focus_end=focus_end,
    )
    detection = detect_then_test(
        frame,
        target_col=target_col,
        detect_start=pd.Timestamp("2019-01-01").date(),
        detect_end=pd.Timestamp("2021-12-31").date(),
        test_start=pd.Timestamp("2022-01-01").date(),
        test_end=pd.Timestamp("2022-12-31").date(),
    )
    return TimeBinnedTargetAnalysis(
        bins=bins,
        focus=focus,
        interaction=interaction,
        detect_then_test=detection,
    )


def render_markdown(
    *,
    universe_path: str,
    settings_path: str,
    daily_path: str,
    focus_start: object,
    focus_end: object,
    analyses: list[TimeBinnedPairAnalysis],
    clean_overnight: bool,
    cause_symbols_path: str | None = None,
) -> str:
    ranked = sorted(analyses, key=lambda item: item.regime_score, reverse=True)
    lines = [
        "# Time-Binned Coupling Report",
        "",
        "Question: was 2019-2022 a real signed coupling regime, and could it have been detected without hindsight?",
        "",
        f"- Universe: `{universe_path}`",
        f"- Settings: `{settings_path}`",
        f"- Daily data: `{daily_path}`",
        f"- Focus period: {focus_start} to {focus_end}",
        f"- Clean overnight filter: {'on' if clean_overnight else 'off'}",
        f"- Cause symbols: `{cause_symbols_path}`" if cause_symbols_path else "- Cause symbols: broad US index causes",
        f"- Candidate analyses: {len(analyses)}",
        "",
        "## Bottom Line",
        "",
        f"- 2019-2022 foreign/proxy signed agreements: {sum(item.focus_agreement for item in analyses)}",
        f"- 2019-2021 detect then 2022 confirm agreements: {sum(item.detect_then_test_agreement for item in analyses)}",
        "- A high score is research priority only; current promotion still needs recent signed foreign/proxy agreement.",
        "",
        "## 2019-2022 Ranked Candidates",
        "",
        "| Rank | Market | Proxy | Cause | Score | Foreign 2019-2022 | Proxy 2019-2022 | Foreign Interaction | Proxy Interaction | Detect/Test | Risk |",
        "|---:|---|---|---|---:|---|---|---|---|---|---|",
    ]
    for index, item in enumerate(ranked, start=1):
        lines.append(
            "| "
            + " | ".join(
                [
                    str(index),
                    item.market,
                    item.proxy_symbol,
                    item.cause,
                    f"{item.regime_score:.2f}",
                    _format_bin(item.foreign.focus),
                    _format_bin(item.proxy.focus),
                    _format_interaction(item.foreign.interaction),
                    _format_interaction(item.proxy.interaction),
                    _format_detect_pair(item),
                    "alignment" if item.alignment_risk else "",
                ]
            )
            + " |"
        )

    lines.extend(["", "## Bin Details", ""])
    for market in sorted({item.market for item in analyses}):
        lines.extend(
            [
                f"### {market}",
                "",
                "| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |",
                "|---|---|---|---|---|---|---|---|",
            ]
        )
        for item in [candidate for candidate in ranked if candidate.market == market]:
            lines.append(_target_bins_row(item, "foreign", item.foreign))
            lines.append(_target_bins_row(item, "proxy", item.proxy))
        lines.append("")

    lines.extend(
        [
            "## Detector Update",
            "",
            "- Treat 2019-2022 as a calibration example for regime detection, not as proof of a live edge.",
            "- Use fixed-bin and interaction tests to label historical regimes.",
            "- Promote only when the current rolling bin has signed `A -> B` and `A -> T` agreement.",
            "- Penalize candidates whose foreign index and tradable proxy disagree, even if one side is strong.",
            "- Apply multiple-testing correction before promoting any binned candidate.",
        ]
    )
    return "\n".join(lines)


def _directions_agree(left: str, right: str) -> bool:
    return left != "none" and left == right


def _analysis_direction(result: dict[str, object] | None) -> str:
    if not result:
        return "none"
    return str(result["direction"])


def _regime_score(
    foreign: TimeBinnedTargetAnalysis,
    proxy: TimeBinnedTargetAnalysis,
    focus_agreement: bool,
    detect_then_test_agreement: bool,
) -> float:
    score = 0.0
    if focus_agreement:
        score += 4.0
    if detect_then_test_agreement:
        score += 3.0
    score += _target_score(foreign)
    score += _target_score(proxy)
    return score


def _target_score(analysis: TimeBinnedTargetAnalysis) -> float:
    score = 0.0
    focus_direction = _analysis_direction(analysis.focus)
    if focus_direction != "none":
        score += 1.0
    if analysis.interaction.direction != "none":
        score += 0.75
    if analysis.detect_then_test.confirmed:
        score += 0.75
    return score


def _format_bin(result: dict[str, object] | None) -> str:
    if not result:
        return "none"
    return (
        f"{result['direction']} "
        f"(b={float(result['beta']):.4f}, ic={float(result['ic']):.3f}, "
        f"p={float(result['p_value']):.3g}, n={result['sample_count']})"
    )


def _format_interaction(result: InteractionResult) -> str:
    return (
        f"{result.direction} "
        f"(delta={result.delta:.4f}, p={result.p_value:.3g}, "
        f"focus n={result.focus_sample_count})"
    )


def _format_detect_pair(item: TimeBinnedPairAnalysis) -> str:
    foreign = item.foreign.detect_then_test
    proxy = item.proxy.detect_then_test
    return (
        f"F {foreign.detect.direction}->{foreign.test.direction}; "
        f"P {proxy.detect.direction}->{proxy.test.direction}; "
        f"agree={item.detect_then_test_agreement}"
    )


def _target_bins_row(
    item: TimeBinnedPairAnalysis,
    target: str,
    analysis: TimeBinnedTargetAnalysis,
) -> str:
    by_name = {str(result["bin"]): result for result in analysis.bins}
    return (
        "| "
        + " | ".join(
            [
                item.proxy_symbol,
                item.cause,
                target,
                _format_short_bin(by_name.get("pre-2013")),
                _format_short_bin(by_name.get("2013-2015")),
                _format_short_bin(by_name.get("2016-2018")),
                _format_short_bin(by_name.get("2019-2022")),
                _format_short_bin(by_name.get("2023-2026")),
            ]
        )
        + " |"
    )


def _format_short_bin(result: dict[str, object] | None) -> str:
    if not result or int(result["sample_count"]) < 8:
        return "none"
    return (
        f"{result['direction']} "
        f"(b={float(result['beta']):.3f}, p={float(result['p_value']):.3g})"
    )


if __name__ == "__main__":
    main()
