from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.pipeline import load_universe
from time_lag_strategy.pipeline.settings_loader import load_settings


@dataclass(frozen=True)
class WindowResult:
    start: object
    end: object
    beta: float
    p_value: float
    ic: float
    sample_count: int

    @property
    def direction(self) -> str:
        if self.p_value > 0.05:
            return "none"
        if self.beta > 0 and self.ic > 0:
            return "positive"
        if self.beta < 0 and self.ic < 0:
            return "negative"
        return "none"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Assess whether US index t0 influenced KOSPI t1 historically."
    )
    parser.add_argument("--universe", default="config/universe.korea-anchor.toml")
    parser.add_argument("--settings", default="config/settings.daily-research.toml")
    parser.add_argument("--window", type=int, default=504)
    parser.add_argument("--step", type=int, default=21)
    parser.add_argument("--output", default="docs/kospi_influence_assessment.md")
    args = parser.parse_args()

    universe = load_universe(args.universe)
    settings = load_settings(args.settings)
    daily_path = Path(settings.storage.parquet_dir) / "daily_prices.parquet"
    if not daily_path.exists():
        raise SystemExit(f"daily price cache not found: {daily_path}")

    daily_prices = pd.read_parquet(daily_path)
    merged = build_direct_kospi_frame(
        daily_prices,
        us_symbols=universe.us_feature_symbols,
        kospi_symbol="^KS11",
    )

    cause_columns = [
        "us_basket_intraday_return_to_event",
        *[
            f"{symbol}_intraday_return_to_event"
            for symbol in universe.us_feature_symbols
            if f"{symbol}_intraday_return_to_event" in merged.columns
        ],
    ]
    analyses = {
        column: analyze_column(
            merged=merged,
            cause_col=column,
            window=args.window,
            step=args.step,
        )
        for column in cause_columns
    }
    sign_stats = daily_sign_stats(merged, cause_col="us_basket_intraday_return_to_event")
    output = render_markdown(
        universe_path=args.universe,
        settings_path=args.settings,
        daily_path=str(daily_path),
        sample_start=merged["event_date"].min(),
        sample_end=merged["event_date"].max(),
        sample_count=len(merged),
        window=args.window,
        step=args.step,
        analyses=analyses,
        sign_stats=sign_stats,
    )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(json.dumps({
        "sample_start": str(merged["event_date"].min()),
        "sample_end": str(merged["event_date"].max()),
        "sample_count": int(len(merged)),
        "window": args.window,
        "step": args.step,
        "analyses": analyses,
        "sign_stats": sign_stats,
        "output": str(output_path),
    }, indent=2, default=str))


def build_direct_kospi_frame(
    daily_prices: pd.DataFrame,
    *,
    us_symbols: list[str],
    kospi_symbol: str,
) -> pd.DataFrame:
    prices = daily_prices.copy()
    prices["session_date"] = pd.to_datetime(prices["session_date"]).dt.date
    rows: list[pd.DataFrame] = []
    for symbol in [*us_symbols, kospi_symbol]:
        symbol_prices = prices[prices["symbol"] == symbol].copy()
        if symbol_prices.empty:
            continue
        symbol_prices = symbol_prices.sort_values("session_date")
        symbol_prices["daily_return"] = (
            symbol_prices["close"].astype(float) / symbol_prices["open"].astype(float)
        ) - 1.0
        rows.append(
            symbol_prices[["session_date", "symbol", "daily_return"]]
        )
    if not rows:
        return pd.DataFrame()
    long = pd.concat(rows, ignore_index=True)
    wide = long.pivot(index="session_date", columns="symbol", values="daily_return")

    us = wide[[symbol for symbol in us_symbols if symbol in wide.columns]].copy()
    us.columns = [f"{symbol}_intraday_return_to_event" for symbol in us.columns]
    us["us_basket_intraday_return_to_event"] = us.mean(axis=1)
    us = us.dropna(subset=["us_basket_intraday_return_to_event"]).reset_index()
    us = us.rename(columns={"session_date": "event_date"})

    kospi = wide[[kospi_symbol]].dropna().reset_index()
    kospi = kospi.rename(
        columns={"session_date": "kospi_session_date", kospi_symbol: "return_b_t_plus_1"}
    )
    records: list[dict[str, object]] = []
    kospi_dates = list(kospi["kospi_session_date"])
    kospi_returns = dict(zip(kospi["kospi_session_date"], kospi["return_b_t_plus_1"]))
    for event_date in us["event_date"]:
        next_dates = [date for date in kospi_dates if date > event_date]
        if not next_dates:
            continue
        target_date = next_dates[0]
        records.append(
            {
                "event_date": event_date,
                "kospi_target_date": target_date,
                "return_b_t_plus_1": float(kospi_returns[target_date]),
            }
        )
    labels = pd.DataFrame(records)
    return us.merge(labels, on="event_date", how="inner").sort_values("event_date")


def analyze_column(
    *,
    merged: pd.DataFrame,
    cause_col: str,
    window: int,
    step: int,
) -> dict:
    full = signed_hac(merged[cause_col], merged["return_b_t_plus_1"])
    windows = rolling_windows(
        merged=merged,
        cause_col=cause_col,
        window=window,
        step=step,
    )
    counts = {
        "positive": sum(item.direction == "positive" for item in windows),
        "negative": sum(item.direction == "negative" for item in windows),
        "none": sum(item.direction == "none" for item in windows),
    }
    positive_streak = longest_streak(windows, "positive")
    negative_streak = longest_streak(windows, "negative")
    return {
        "full": {
            "beta": full.beta,
            "p_value": full.p_value,
            "ic": full.ic,
            "sample_count": full.sample_count,
            "direction": full.direction,
        },
        "rolling_window_count": len(windows),
        "counts": counts,
        "longest_positive_streak": positive_streak,
        "longest_negative_streak": negative_streak,
        "first_positive": first_window(windows, "positive"),
        "last_positive": last_window(windows, "positive"),
        "first_negative": first_window(windows, "negative"),
        "last_negative": last_window(windows, "negative"),
        "latest_window": window_dict(windows[-1]) if windows else None,
    }


def rolling_windows(
    *,
    merged: pd.DataFrame,
    cause_col: str,
    window: int,
    step: int,
) -> list[WindowResult]:
    rows = merged.sort_values("event_date").reset_index(drop=True)
    out: list[WindowResult] = []
    for start in range(0, len(rows) - window + 1, step):
        chunk = rows.iloc[start:start + window]
        evidence = signed_hac(chunk[cause_col], chunk["return_b_t_plus_1"])
        out.append(
            WindowResult(
                start=chunk.iloc[0]["event_date"],
                end=chunk.iloc[-1]["event_date"],
                beta=evidence.beta,
                p_value=evidence.p_value,
                ic=evidence.ic,
                sample_count=evidence.sample_count,
            )
        )
    return out


def signed_hac(cause: pd.Series, target: pd.Series) -> WindowResult:
    clean = pd.DataFrame({"cause": cause, "target": target}).replace(
        [np.inf, -np.inf], np.nan
    ).dropna()
    if len(clean) < 8 or clean["cause"].std() == 0 or clean["target"].std() == 0:
        return WindowResult(None, None, 0.0, 1.0, 0.0, len(clean))
    fitted = sm.OLS(
        clean["target"].astype(float),
        sm.add_constant(clean["cause"].astype(float)),
    ).fit(cov_type="HAC", cov_kwds={"maxlags": 1})
    beta = float(fitted.params["cause"])
    p_value = float(fitted.pvalues["cause"])
    ic = float(clean["cause"].corr(clean["target"]))
    if not np.isfinite(ic):
        ic = 0.0
    return WindowResult(None, None, beta, p_value, ic, len(clean))


def longest_streak(windows: list[WindowResult], direction: str) -> dict[str, object]:
    best_start = None
    best_end = None
    best_len = 0
    current_start = None
    current_end = None
    current_len = 0

    for item in windows:
        if item.direction == direction:
            if current_len == 0:
                current_start = item.start
            current_end = item.end
            current_len += 1
            if current_len > best_len:
                best_start = current_start
                best_end = current_end
                best_len = current_len
        else:
            current_start = None
            current_end = None
            current_len = 0
    return {"count": best_len, "start": best_start, "end": best_end}


def first_window(windows: list[WindowResult], direction: str) -> dict[str, object] | None:
    for item in windows:
        if item.direction == direction:
            return window_dict(item)
    return None


def last_window(windows: list[WindowResult], direction: str) -> dict[str, object] | None:
    for item in reversed(windows):
        if item.direction == direction:
            return window_dict(item)
    return None


def window_dict(item: WindowResult) -> dict[str, object]:
    return {
        "start": item.start,
        "end": item.end,
        "beta": item.beta,
        "p_value": item.p_value,
        "ic": item.ic,
    }


def daily_sign_stats(merged: pd.DataFrame, *, cause_col: str) -> dict[str, object]:
    clean = merged[[cause_col, "return_b_t_plus_1"]].dropna()
    us = clean[cause_col].astype(float)
    kospi = clean["return_b_t_plus_1"].astype(float)
    same = ((us > 0) & (kospi > 0)) | ((us < 0) & (kospi < 0))
    opposite = ((us > 0) & (kospi < 0)) | ((us < 0) & (kospi > 0))
    nonzero = same | opposite
    return {
        "nonzero_days": int(nonzero.sum()),
        "same_sign_days": int(same.sum()),
        "opposite_sign_days": int(opposite.sum()),
        "same_sign_rate": float(same.sum() / nonzero.sum()) if nonzero.any() else None,
        "opposite_sign_rate": float(opposite.sum() / nonzero.sum()) if nonzero.any() else None,
    }


def render_markdown(
    *,
    universe_path: str,
    settings_path: str,
    daily_path: str,
    sample_start,
    sample_end,
    sample_count: int,
    window: int,
    step: int,
    analyses: dict[str, dict],
    sign_stats: dict[str, object],
) -> str:
    basket = analyses["us_basket_intraday_return_to_event"]
    lines = [
        "# KOSPI Influence Assessment",
        "",
        "Question: did the US index move at `t0` ever influence KOSPI at `t1`, positively or negatively?",
        "",
        "Method: rolling HAC OLS regressions of `KOSPI t1 open-to-close return` on `US t0 close/open return`. A window counts as positive or negative only when `p <= 0.05` and beta/correlation have the same sign.",
        "",
        f"- Universe: `{universe_path}`",
        f"- Settings: `{settings_path}`",
        f"- Daily data: `{daily_path}`",
        f"- Sample: {sample_start} to {sample_end} ({sample_count} aligned event days)",
        f"- Rolling window: {window} trading days, step {step} trading days",
        "",
        "## Bottom Line",
        "",
        f"- Basket full-sample direction: `{basket['full']['direction']}` (beta={basket['full']['beta']:.6f}, IC={basket['full']['ic']:.4f}, p={basket['full']['p_value']:.4g})",
        f"- Positive rolling windows: {basket['counts']['positive']} / {basket['rolling_window_count']}",
        f"- Negative rolling windows: {basket['counts']['negative']} / {basket['rolling_window_count']}",
        f"- Longest positive streak: {format_streak(basket['longest_positive_streak'])}",
        f"- Longest negative streak: {format_streak(basket['longest_negative_streak'])}",
        f"- First positive window: `{json.dumps(basket['first_positive'], default=str)}`",
        f"- Last positive window: `{json.dumps(basket['last_positive'], default=str)}`",
        f"- First negative window: `{json.dumps(basket['first_negative'], default=str)}`",
        f"- Last negative window: `{json.dumps(basket['last_negative'], default=str)}`",
        f"- Latest rolling window: `{json.dumps(basket['latest_window'], default=str)}`",
        "",
        "## Directional Daily Signs",
        "",
        f"- Same-sign days: {sign_stats['same_sign_days']} / {sign_stats['nonzero_days']} ({sign_stats['same_sign_rate']:.2%})",
        f"- Opposite-sign days: {sign_stats['opposite_sign_days']} / {sign_stats['nonzero_days']} ({sign_stats['opposite_sign_rate']:.2%})",
        "",
        "## By US Index",
        "",
        "| Cause | Full Direction | Full Beta | Full IC | Full p | Positive Windows | Negative Windows | Longest Positive | Longest Negative |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for column, result in analyses.items():
        label = column.replace("_intraday_return_to_event", "")
        lines.append(
            "| "
            + " | ".join(
                [
                    label,
                    result["full"]["direction"],
                    f"{result['full']['beta']:.6f}",
                    f"{result['full']['ic']:.4f}",
                    f"{result['full']['p_value']:.4g}",
                    str(result["counts"]["positive"]),
                    str(result["counts"]["negative"]),
                    str(result["longest_positive_streak"]["count"]),
                    str(result["longest_negative_streak"]["count"]),
                ]
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- A single day cannot prove influence, so the main counts are rolling statistical windows.",
            "- The daily sign table is descriptive only; it does not imply causality.",
            "- `t0` US return is daily close/open as a research proxy for the pre-close event move.",
        ]
    )
    return "\n".join(lines)


def format_streak(streak: dict[str, object]) -> str:
    if not streak["count"]:
        return "0"
    return f"{streak['count']} windows ({streak['start']} to {streak['end']})"


if __name__ == "__main__":
    main()
