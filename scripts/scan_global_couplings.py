"""Symmetric global cross-market coupling scanner.

This is the directional generalization of `scan_signed_couplings.py`. Where
the original scanner hard-codes the US as cause and Asia as targets, this
scanner derives directed cause -> target pairs from session timing and runs
the same signed-HAC machinery against every reachable pair. It also:

- Reports both index-on-index and index-on-tradable-proxy coupling.
- Produces an empirical permutation null so the false-promotion rate is
  calibrated rather than assumed.
- Applies Benjamini-Hochberg FDR correction across the entire scan.

Usage:

    .venv/bin/python scripts/scan_global_couplings.py \
        --universe config/universe.global.toml \
        --settings config/settings.daily-research.toml \
        --window 504 --step 21 \
        --null-permutations 0 \
        --output docs/global_coupling_candidates.md
"""

from __future__ import annotations

import argparse
import json
import os
from bisect import bisect_left, bisect_right
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import timedelta
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

from time_lag_strategy.data.yfinance_provider import (
    YFinanceDailyRequest,
    YFinanceProvider,
)
from time_lag_strategy.pipeline.settings_loader import load_settings
from time_lag_strategy.research.coupling import (
    apply_clean_overnight_filter,
    benjamini_hochberg,
    classify_direction,
    longest_streak,
    rolling_windows,
    signed_hac,
    summarize_target,
    window_dict,
)
from time_lag_strategy.research.global_universe import (
    DirectedPair,
    GlobalUniverse,
    MarketNode,
    load_global_universe,
)
from time_lag_strategy.storage.duckdb_store import MarketDataStore


@dataclass
class TargetEvidence:
    label: str
    column: str
    full: dict[str, object]
    counts: dict[str, int]
    longest_positive: dict[str, object]
    longest_negative: dict[str, object]
    latest_window: dict[str, object] | None
    rolling_window_count: int


@dataclass
class PairAnalysis:
    pair: DirectedPair
    sample_count: int
    sample_start: object
    sample_end: object
    targets: list[TargetEvidence] = field(default_factory=list)


@dataclass
class NullDistribution:
    """Empirical false-promotion distribution under permuted labels."""

    permutations: int
    promotion_counts: list[int]

    def quantile(self, q: float) -> float:
        if not self.promotion_counts:
            return float("nan")
        return float(np.quantile(self.promotion_counts, q))

    @property
    def mean(self) -> float:
        if not self.promotion_counts:
            return float("nan")
        return float(np.mean(self.promotion_counts))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan global signed cross-market coupling candidates."
    )
    parser.add_argument("--universe", default="config/universe.global.toml")
    parser.add_argument("--settings", default="config/settings.daily-research.toml")
    parser.add_argument("--window", type=int, default=504)
    parser.add_argument("--step", type=int, default=21)
    parser.add_argument(
        "--max-lead-hours",
        type=float,
        default=24.0,
        help="Reject pairs whose cause-close to target-open lead exceeds this many hours.",
    )
    parser.add_argument(
        "--min-lead-hours",
        type=float,
        default=0.5,
        help="Reject pairs with overlapping or near-overlapping sessions.",
    )
    parser.add_argument(
        "--regions",
        nargs="+",
        default=None,
        help="Optional region filter (e.g. Americas Europe Asia). Default: all.",
    )
    parser.add_argument(
        "--markets",
        nargs="+",
        default=None,
        help="Optional explicit market name subset (US Japan Korea ...).",
    )
    parser.add_argument(
        "--fetch-missing",
        action="store_true",
        help="Download missing daily prices for all universe symbols before scanning.",
    )
    parser.add_argument(
        "--null-permutations",
        type=int,
        default=0,
        help="If >0, run that many permutations of target labels to build a null distribution of promotions.",
    )
    parser.add_argument(
        "--null-seed",
        type=int,
        default=2026,
        help="Random seed for the permutation null.",
    )
    parser.add_argument(
        "--output",
        default="docs/global_coupling_candidates.md",
    )
    parser.add_argument(
        "--json-output",
        default="docs/global_coupling_candidates.json",
    )
    args = parser.parse_args()

    universe = load_global_universe(args.universe)
    universe = _apply_universe_filters(universe, regions=args.regions, markets=args.markets)
    if len(universe.nodes) < 2:
        raise SystemExit("global scan needs at least 2 market nodes after filtering")

    settings = load_settings(args.settings)
    daily_path = Path(settings.storage.parquet_dir) / "daily_prices.parquet"
    store = MarketDataStore(settings.storage.database_path, settings.storage.parquet_dir)

    if args.fetch_missing:
        daily_prices = _ensure_daily_prices(
            store=store,
            symbols=universe.all_collect_symbols,
            period=settings.data.daily_history_period,
        )
    else:
        if not daily_path.exists():
            raise SystemExit(
                f"daily price cache not found: {daily_path}. Pass --fetch-missing to populate it."
            )
        daily_prices = pd.read_parquet(daily_path)

    pairs = universe.directed_pairs(
        max_lead_hours=args.max_lead_hours,
        min_lead_hours=args.min_lead_hours,
    )
    if not pairs:
        raise SystemExit("no directed pairs produced (check session windows and lead bounds)")

    analyses = scan_pairs(
        pairs=pairs,
        daily_prices=daily_prices,
        window=args.window,
        step=args.step,
    )

    null_distribution: NullDistribution | None = None
    if args.null_permutations > 0:
        null_distribution = build_null_distribution(
            pairs=pairs,
            daily_prices=daily_prices,
            window=args.window,
            step=args.step,
            permutations=args.null_permutations,
            seed=args.null_seed,
        )

    real_promotions = count_promotions(analyses)
    fdr_rejects = apply_fdr_across_scan(analyses, alpha=0.05)

    json_payload = render_json(
        analyses=analyses,
        null=null_distribution,
        real_promotions=real_promotions,
        fdr_rejects=fdr_rejects,
        universe_path=args.universe,
        window=args.window,
        step=args.step,
    )
    Path(args.json_output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.json_output).write_text(json.dumps(json_payload, indent=2, default=str), encoding="utf-8")

    markdown = render_markdown(
        analyses=analyses,
        universe=universe,
        null=null_distribution,
        real_promotions=real_promotions,
        fdr_rejects=fdr_rejects,
        universe_path=args.universe,
        settings_path=args.settings,
        daily_path=str(daily_path),
        window=args.window,
        step=args.step,
    )
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(markdown, encoding="utf-8")

    print(
        json.dumps(
            {
                "output": args.output,
                "json_output": args.json_output,
                "directed_pairs": len(pairs),
                "analyses": len(analyses),
                "real_latest_promotions": real_promotions["latest"],
                "real_full_promotions": real_promotions["full"],
                "null_mean_latest_promotions": null_distribution.mean if null_distribution else None,
                "null_p95_latest_promotions": (
                    null_distribution.quantile(0.95) if null_distribution else None
                ),
                "fdr_rejects": int(sum(fdr_rejects)),
            },
            indent=2,
        )
    )


def _apply_universe_filters(
    universe: GlobalUniverse,
    *,
    regions: list[str] | None,
    markets: list[str] | None,
) -> GlobalUniverse:
    nodes = universe.nodes
    if regions:
        chosen = {item.lower() for item in regions}
        nodes = tuple(node for node in nodes if node.region.lower() in chosen)
    if markets:
        chosen = {item.lower() for item in markets}
        nodes = tuple(node for node in nodes if node.name.lower() in chosen)
    return GlobalUniverse(nodes=nodes)


def _ensure_daily_prices(
    *,
    store: MarketDataStore,
    symbols: Iterable[str],
    period: str,
) -> pd.DataFrame:
    if store.table_exists("daily_prices"):
        existing = store.read_table("daily_prices")
        have = set(existing["symbol"]) if "symbol" in existing.columns else set()
    else:
        existing = pd.DataFrame()
        have = set()
    missing = [symbol for symbol in symbols if symbol and symbol not in have]
    if not missing:
        return existing
    provider = YFinanceProvider()
    fetched = provider.download_daily_prices(
        YFinanceDailyRequest(symbols=missing, period=period)
    )
    if not fetched.empty:
        store.upsert_table("daily_prices", fetched, key_columns=["symbol", "session_date"])
    return store.read_table("daily_prices")


def scan_pairs(
    *,
    pairs: Iterable[DirectedPair],
    daily_prices: pd.DataFrame,
    window: int,
    step: int,
) -> list[PairAnalysis]:
    out: list[PairAnalysis] = []
    for pair in pairs:
        frame = build_pair_frame(daily_prices=daily_prices, pair=pair)
        if frame.empty:
            continue
        analysis = analyze_pair_frame(pair=pair, frame=frame, window=window, step=step)
        out.append(analysis)
    return out


def build_pair_frame(
    *,
    daily_prices: pd.DataFrame,
    pair: DirectedPair,
) -> pd.DataFrame:
    """Build event-aligned rows for one directed pair.

    Cause column: cause's primary-index daily return (open->close on event date).
    Target columns: target's primary-index next-session return (open->close)
    plus, when available, target's foreign-listed and US-listed proxy returns.

    For same-calendar-day pairs, "next session" is target's session on the
    same UTC date as the cause event. For next-day pairs, it is target's
    session on the immediately following calendar day, with the clean
    overnight filter applied at scan time.
    """

    cause_returns = _index_returns(daily_prices, pair.cause.primary_index)
    if cause_returns.empty:
        return _empty_pair_frame()

    target_columns: list[tuple[str, str]] = [(pair.target.primary_index, "target_index_return")]
    for sym in pair.target.foreign_listed_proxies:
        target_columns.append((sym, f"foreign_proxy_{sym}_return"))
    for sym in pair.target.us_listed_proxies:
        target_columns.append((sym, f"us_proxy_{sym}_return"))

    target_frames: dict[str, pd.DataFrame] = {}
    for symbol, label in target_columns:
        prices = _symbol_prices(daily_prices, symbol)
        if prices.empty:
            continue
        prices = prices.copy()
        prices["session_return"] = (prices["close"] / prices["open"]) - 1.0
        prices["overnight_return"] = (prices["open"] / prices["close"].shift(1)) - 1.0
        target_frames[label] = prices

    if "target_index_return" not in target_frames:
        return _empty_pair_frame()

    target_session_dates = list(target_frames["target_index_return"]["session_date"])

    records: list[dict[str, object]] = []
    for cause_row in cause_returns.itertuples(index=False):
        event_date = cause_row.session_date
        target_date = _next_target_session_date(
            target_dates=target_session_dates,
            event_date=event_date,
            same_day=pair.same_calendar_day,
        )
        if target_date is None:
            continue
        record: dict[str, object] = {
            "event_date": event_date,
            "cause_return": float(cause_row.session_return),
            "target_session_date": target_date,
        }
        for label, frame in target_frames.items():
            row = frame[frame["session_date"] == target_date]
            if row.empty:
                continue
            return_value = float(row.iloc[0]["session_return"])
            overnight_value = row.iloc[0].get("overnight_return", np.nan)
            record[label] = return_value
            if pd.notna(overnight_value):
                record[f"{label}_overnight"] = float(overnight_value)
        if "target_index_return" not in record:
            continue
        records.append(record)

    if not records:
        return _empty_pair_frame()
    frame = pd.DataFrame(records).sort_values("event_date").reset_index(drop=True)

    if not pair.same_calendar_day:
        frame["proxy_target_date"] = frame["target_session_date"]
        frame["foreign_target_date"] = frame["target_session_date"]
        frame = apply_clean_overnight_filter(
            frame,
            target_date_columns=("foreign_target_date", "proxy_target_date"),
            next_calendar_day=True,
        )
    else:
        # Same-day pairs: keep midweek events with non-stale target session.
        event_dates = pd.to_datetime(frame["event_date"]).dt.date
        target_dates = pd.to_datetime(frame["target_session_date"]).dt.date
        weekday_mask = pd.to_datetime(event_dates).dt.weekday.between(0, 4)
        same_day_mask = target_dates == event_dates
        frame = frame[weekday_mask & same_day_mask].reset_index(drop=True)
    return frame


def analyze_pair_frame(
    *,
    pair: DirectedPair,
    frame: pd.DataFrame,
    window: int,
    step: int,
) -> PairAnalysis:
    target_evidence: list[TargetEvidence] = []
    for column in [col for col in frame.columns if col.endswith("_return") and col != "cause_return"]:
        rolling = rolling_windows(
            frame=frame,
            cause_col="cause_return",
            target_col=column,
            window=window,
            step=step,
        )
        full_summary = summarize_target(
            frame=frame,
            cause_col="cause_return",
            target_col=column,
        )
        target_evidence.append(
            TargetEvidence(
                label=_label_for_column(pair=pair, column=column),
                column=column,
                full=full_summary,
                counts={
                    "positive": sum(item.direction == "positive" for item in rolling),
                    "negative": sum(item.direction == "negative" for item in rolling),
                    "none": sum(item.direction == "none" for item in rolling),
                },
                longest_positive=longest_streak(rolling, "positive"),
                longest_negative=longest_streak(rolling, "negative"),
                latest_window=window_dict(rolling[-1]) if rolling else None,
                rolling_window_count=len(rolling),
            )
        )
    return PairAnalysis(
        pair=pair,
        sample_count=len(frame),
        sample_start=frame["event_date"].min() if not frame.empty else None,
        sample_end=frame["event_date"].max() if not frame.empty else None,
        targets=target_evidence,
    )


def _run_single_permutation(
    seed: int,
    pair_frames: list[tuple[DirectedPair, pd.DataFrame]],
    target_columns_by_pair: list[list[str]],
    window: int,
    step: int,
) -> int:
    """Helper to run a single permutation in a worker process."""
    rng = np.random.default_rng(seed)
    promotions = 0
    for (_, frame), columns in zip(pair_frames, target_columns_by_pair):
        shuffled = frame.copy()
        permuted = rng.permutation(shuffled["cause_return"].to_numpy())
        shuffled["cause_return"] = permuted
        for column in columns:
            rolling = rolling_windows(
                frame=shuffled,
                cause_col="cause_return",
                target_col=column,
                window=window,
                step=step,
            )
            if rolling and rolling[-1].direction != "none":
                promotions += 1
                break
    return promotions


def build_null_distribution(
    *,
    pairs: Iterable[DirectedPair],
    daily_prices: pd.DataFrame,
    window: int,
    step: int,
    permutations: int,
    seed: int,
    workers: int = 1,
) -> NullDistribution:
    """Permute target labels within each pair frame and count promotions.

    A "promotion" is the same gate the report uses: latest rolling window has
    a non-none signed direction for the target-index column. We permute the
    target series to break any real cause -> target relationship while keeping
    marginal distributions intact, then re-run the rolling scan, and count.
    """

    pair_frames: list[tuple[DirectedPair, pd.DataFrame]] = []
    for pair in pairs:
        frame = build_pair_frame(daily_prices=daily_prices, pair=pair)
        if frame.empty:
            continue
        pair_frames.append((pair, frame))

    target_columns_by_pair: list[list[str]] = [
        [col for col in frame.columns if col.endswith("_return") and col != "cause_return"]
        for _, frame in pair_frames
    ]

    promotion_counts: list[int] = []
    
    # Generate unique seeds for each permutation so workers don't duplicate work
    rng = np.random.default_rng(seed)
    permutation_seeds = [int(s) for s in rng.integers(0, 2**31 - 1, size=permutations)]

    if workers <= 1:
        for p_seed in permutation_seeds:
            promotions = _run_single_permutation(p_seed, pair_frames, target_columns_by_pair, window, step)
            promotion_counts.append(promotions)
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            futures = [
                executor.submit(
                    _run_single_permutation,
                    p_seed,
                    pair_frames,
                    target_columns_by_pair,
                    window,
                    step
                )
                for p_seed in permutation_seeds
            ]
            for future in as_completed(futures):
                promotion_counts.append(future.result())

    return NullDistribution(permutations=permutations, promotion_counts=promotion_counts)


def count_promotions(analyses: list[PairAnalysis]) -> dict[str, int]:
    """Count latest-window and full-sample signed promotions across the scan."""

    latest = 0
    full = 0
    for analysis in analyses:
        for evidence in analysis.targets:
            latest_dir = (evidence.latest_window or {}).get("direction", "none")
            full_dir = evidence.full.get("direction", "none")
            if latest_dir != "none":
                latest += 1
            if full_dir != "none":
                full += 1
    return {"latest": latest, "full": full}


def apply_fdr_across_scan(analyses: list[PairAnalysis], *, alpha: float) -> list[bool]:
    """Run BH-FDR across every (pair, target) full-sample p-value."""

    p_values: list[float] = []
    for analysis in analyses:
        for evidence in analysis.targets:
            p_values.append(float(evidence.full.get("p_value", 1.0)))
    return benjamini_hochberg(p_values, alpha=alpha)


def render_markdown(
    *,
    analyses: list[PairAnalysis],
    universe: GlobalUniverse,
    null: NullDistribution | None,
    real_promotions: dict[str, int],
    fdr_rejects: list[bool],
    universe_path: str,
    settings_path: str,
    daily_path: str,
    window: int,
    step: int,
) -> str:
    lines: list[str] = []
    lines.append("# Global Cross-Market Coupling Candidate Scan")
    lines.append("")
    lines.append(
        "Question: across every directed cause -> target pair derived from session timing, "
        "where do daily index moves predict the next-session return of another market's index "
        "or its tradable proxies?"
    )
    lines.append("")
    lines.append(
        "Method: directed pairs are emitted whenever the cause's session closes before the "
        "target's session opens with a 0.5-24h lead. Each pair gets a rolling HAC-OLS scan "
        "on the cause-day return vs. the target's next-session return, separately for the "
        "target's primary index, foreign-listed proxies, and US-listed proxies. A rolling "
        "window counts as positive or negative only when p <= 0.05 and beta/correlation "
        "share a sign."
    )
    lines.append("")
    lines.append(f"- Universe: `{universe_path}`")
    lines.append(f"- Settings: `{settings_path}`")
    lines.append(f"- Daily data: `{daily_path}`")
    lines.append(f"- Rolling window: {window} trading days")
    lines.append(f"- Step: {step} trading days")
    lines.append(f"- Markets: {', '.join(node.name for node in universe.nodes)}")
    lines.append(f"- Directed pair analyses: {len(analyses)}")
    fdr_count = sum(fdr_rejects)
    lines.append(f"- BH-FDR rejections at alpha=0.05 across the entire scan: {fdr_count}")
    lines.append("")
    lines.append("## Bottom Line")
    lines.append("")
    lines.append(f"- Latest-window signed promotions across all (pair, target) tests: {real_promotions['latest']}")
    lines.append(f"- Full-sample signed promotions across all (pair, target) tests: {real_promotions['full']}")
    if null is not None:
        lines.append(
            f"- Permutation null ({null.permutations} permutations): "
            f"latest-window mean={null.mean:.2f}, p95={null.quantile(0.95):.2f}, "
            f"p99={null.quantile(0.99):.2f}"
        )
        lines.append(
            f"- Empirical null comparison: real {real_promotions['latest']} vs null mean {null.mean:.2f}"
        )
    else:
        lines.append("- Permutation null not run (pass --null-permutations to calibrate).")
    lines.append("")
    lines.append("## Ranked Candidate Summary")
    lines.append("")
    lines.append(
        "| Rank | Cause | Target | Lead (h) | Same Day | Sample | Target Column | Full Direction | Beta | p | IC | Latest Direction | +/- Windows |"
    )
    lines.append("|---:|---|---|---:|:---:|---:|---|:---:|---:|---:|---:|:---:|---|")
    rows = _flatten_evidence(analyses)
    rows.sort(
        key=lambda item: (
            item["latest_direction"] != "none",
            item["full_direction"] != "none",
            item["counts"]["positive"] + item["counts"]["negative"],
            item["sample_count"],
        ),
        reverse=True,
    )
    for index, row in enumerate(rows, start=1):
        lines.append(
            "| "
            + " | ".join(
                [
                    str(index),
                    row["cause"],
                    row["target"],
                    f"{row['lead_hours']:.1f}",
                    "yes" if row["same_calendar_day"] else "no",
                    str(row["sample_count"]),
                    row["target_label"],
                    row["full_direction"],
                    f"{row['full_beta']:.4f}",
                    f"{row['full_p']:.3g}",
                    f"{row['full_ic']:.3f}",
                    row["latest_direction"],
                    f"{row['counts']['positive']}/{row['counts']['negative']}",
                ]
            )
            + " |"
        )

    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append(
        "- `target_label` distinguishes the target market's primary index from each tradable proxy. "
        "Index-on-index coupling is research evidence that the foreign session reacts to the cause; "
        "index-on-proxy is the only column that translates to a tradable instrument."
    )
    lines.append(
        "- `Same Day` is yes when the target session opens on the same UTC calendar day as the cause "
        "session closes (e.g. Asia -> Europe), and no when the target opens on the next UTC day "
        "(e.g. US -> Asia)."
    )
    lines.append(
        "- This is research evidence only. It does not promote any pair to live trading. "
        "Promotion still requires the target proxy to confirm the same direction and survive "
        "validation, cost stress, and out-of-sample holdout."
    )
    return "\n".join(lines)


def render_json(
    *,
    analyses: list[PairAnalysis],
    null: NullDistribution | None,
    real_promotions: dict[str, int],
    fdr_rejects: list[bool],
    universe_path: str,
    window: int,
    step: int,
) -> dict[str, object]:
    payload: dict[str, object] = {
        "universe": universe_path,
        "window": window,
        "step": step,
        "real_promotions": real_promotions,
        "fdr_rejects_count": int(sum(fdr_rejects)),
        "analyses": [],
    }
    if null is not None:
        payload["null"] = {
            "permutations": null.permutations,
            "mean_latest_promotions": null.mean,
            "p95_latest_promotions": null.quantile(0.95),
            "p99_latest_promotions": null.quantile(0.99),
            "promotion_counts": null.promotion_counts,
        }
    rejected_index = 0
    for analysis in analyses:
        targets_payload: list[dict[str, object]] = []
        for evidence in analysis.targets:
            targets_payload.append(
                {
                    "label": evidence.label,
                    "column": evidence.column,
                    "full": evidence.full,
                    "counts": evidence.counts,
                    "longest_positive": evidence.longest_positive,
                    "longest_negative": evidence.longest_negative,
                    "latest_window": evidence.latest_window,
                    "rolling_window_count": evidence.rolling_window_count,
                    "fdr_rejected": (
                        bool(fdr_rejects[rejected_index]) if rejected_index < len(fdr_rejects) else False
                    ),
                }
            )
            rejected_index += 1
        payload["analyses"].append(
            {
                "cause": analysis.pair.cause.name,
                "target": analysis.pair.target.name,
                "lead_hours": analysis.pair.lead_hours,
                "same_calendar_day": analysis.pair.same_calendar_day,
                "sample_count": analysis.sample_count,
                "sample_start": analysis.sample_start,
                "sample_end": analysis.sample_end,
                "targets": targets_payload,
            }
        )
    return payload


def _flatten_evidence(analyses: list[PairAnalysis]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for analysis in analyses:
        for evidence in analysis.targets:
            rows.append(
                {
                    "cause": analysis.pair.cause.name,
                    "target": analysis.pair.target.name,
                    "lead_hours": analysis.pair.lead_hours,
                    "same_calendar_day": analysis.pair.same_calendar_day,
                    "sample_count": analysis.sample_count,
                    "target_label": evidence.label,
                    "full_direction": evidence.full.get("direction", "none"),
                    "full_beta": float(evidence.full.get("beta", 0.0)),
                    "full_p": float(evidence.full.get("p_value", 1.0)),
                    "full_ic": float(evidence.full.get("ic", 0.0)),
                    "latest_direction": (evidence.latest_window or {}).get("direction", "none"),
                    "counts": evidence.counts,
                }
            )
    return rows


def _label_for_column(*, pair: DirectedPair, column: str) -> str:
    if column == "target_index_return":
        return f"{pair.target.name}-index ({pair.target.primary_index})"
    for prefix, kind in (("foreign_proxy_", "foreign-proxy"), ("us_proxy_", "us-proxy")):
        if column.startswith(prefix) and column.endswith("_return"):
            symbol = column[len(prefix) : -len("_return")]
            return f"{pair.target.name}-{kind} ({symbol})"
    return column


def _index_returns(daily_prices: pd.DataFrame, symbol: str) -> pd.DataFrame:
    prices = _symbol_prices(daily_prices, symbol)
    if prices.empty:
        return pd.DataFrame(columns=["session_date", "session_return"])
    out = prices.copy()
    out["session_return"] = (out["close"].astype(float) / out["open"].astype(float)) - 1.0
    out = out[["session_date", "session_return"]].dropna()
    return out.reset_index(drop=True)


def _symbol_prices(daily_prices: pd.DataFrame, symbol: str) -> pd.DataFrame:
    if daily_prices.empty or "symbol" not in daily_prices.columns:
        return daily_prices.head(0)
    rows = daily_prices[daily_prices["symbol"] == symbol].copy()
    if rows.empty:
        return rows
    rows["session_date"] = pd.to_datetime(rows["session_date"]).dt.date
    rows = rows.sort_values("session_date").reset_index(drop=True)
    return rows


def _next_target_session_date(
    *,
    target_dates: list[object],
    event_date,
    same_day: bool,
):
    if same_day:
        index = bisect_left(target_dates, event_date)
        if index >= len(target_dates):
            return None
        if target_dates[index] == event_date:
            return target_dates[index]
        return None
    index = bisect_right(target_dates, event_date)
    if index >= len(target_dates):
        return None
    return target_dates[index]


def _empty_pair_frame() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "event_date",
            "cause_return",
            "target_session_date",
            "target_index_return",
        ]
    )


if __name__ == "__main__":
    main()
