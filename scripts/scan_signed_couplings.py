from __future__ import annotations

import argparse
import json
from bisect import bisect_right
from dataclasses import dataclass
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from time_lag_strategy.data.yfinance_provider import (
    YFinanceDailyRequest,
    YFinanceProvider,
)
from time_lag_strategy.pipeline import ForeignMarket, load_universe
from time_lag_strategy.pipeline.cause_universe import load_cause_symbols
from time_lag_strategy.pipeline.settings_loader import load_settings
from time_lag_strategy.storage.duckdb_store import MarketDataStore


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
        return classify_direction(beta=self.beta, ic=self.ic, p_value=self.p_value)


@dataclass(frozen=True)
class PairAnalysis:
    market: str
    foreign_symbol: str
    proxy_symbol: str
    cause: str
    sample_start: object
    sample_end: object
    sample_count: int
    foreign: dict[str, object]
    proxy: dict[str, object]
    full_agreement: bool
    latest_agreement: bool
    alignment_risk: bool


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan signed daily US-to-Asia coupling candidates."
    )
    parser.add_argument("--universe", default="config/universe.asia-core.toml")
    parser.add_argument("--settings", default="config/settings.daily-research.toml")
    parser.add_argument("--window", type=int, default=504)
    parser.add_argument("--step", type=int, default=21)
    parser.add_argument("--output", default="docs/signed_coupling_candidates.md")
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
        window=args.window,
        step=args.step,
        clean_overnight=not args.include_weekend_gaps,
    )
    output = render_markdown(
        universe_path=args.universe,
        settings_path=args.settings,
        daily_path=str(daily_path),
        window=args.window,
        step=args.step,
        analyses=analyses,
        clean_overnight=not args.include_weekend_gaps,
        cause_symbols_path=args.cause_symbols,
    )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(output_path),
                "candidate_count": len(analyses),
                "markets": sorted({item.market for item in analyses}),
                "causes": sorted({item.cause for item in analyses}),
                "full_agreements": sum(item.full_agreement for item in analyses),
                "latest_agreements": sum(item.latest_agreement for item in analyses),
            },
            indent=2,
            default=str,
        )
    )


def classify_direction(*, beta: float, ic: float, p_value: float) -> str:
    if p_value > 0.05:
        return "none"
    if beta > 0 and ic > 0:
        return "positive"
    if beta < 0 and ic < 0:
        return "negative"
    return "none"


def build_pair_frame(
    daily_prices: pd.DataFrame,
    *,
    cause_symbol: str,
    foreign_symbol: str,
    proxy_symbol: str,
    us_symbols: list[str] | None = None,
) -> pd.DataFrame:
    cause = _cause_returns(daily_prices, cause_symbol=cause_symbol, us_symbols=us_symbols)
    foreign = _symbol_returns(daily_prices, foreign_symbol)
    proxy = _symbol_returns(daily_prices, proxy_symbol)
    if cause.empty or foreign.empty or proxy.empty:
        return _empty_pair_frame()

    foreign_targets = foreign.rename(
        columns={
            "session_date": "foreign_target_date",
            "daily_return": "foreign_return_t_plus_1",
        }
    )[["foreign_target_date", "foreign_return_t_plus_1"]]
    proxy_targets = proxy.rename(
        columns={
            "session_date": "proxy_target_date",
            "close": "proxy_target_close",
        }
    )[["proxy_target_date", "proxy_target_close"]]

    records: list[dict[str, object]] = []
    foreign_dates = list(foreign_targets["foreign_target_date"])
    proxy_dates = list(proxy_targets["proxy_target_date"])
    foreign_by_date = foreign_targets.set_index("foreign_target_date")
    proxy_by_date = proxy_targets.set_index("proxy_target_date")

    for row in cause.itertuples(index=False):
        event_date = row.event_date
        next_foreign = _next_date(foreign_dates, event_date)
        next_proxy = _next_date(proxy_dates, event_date)
        if next_foreign is None or next_proxy is None:
            continue
        event_proxy = proxy[proxy["session_date"] == event_date]
        if event_proxy.empty:
            continue
        entry_close = float(event_proxy.iloc[0]["close"])
        if entry_close == 0:
            continue
        proxy_target_close = float(proxy_by_date.loc[next_proxy, "proxy_target_close"])
        records.append(
            {
                "event_date": event_date,
                "cause_return": round(float(row.cause_return), 12),
                "foreign_target_date": next_foreign,
                "foreign_return_t_plus_1": round(
                    float(foreign_by_date.loc[next_foreign, "foreign_return_t_plus_1"]),
                    12,
                ),
                "proxy_target_date": next_proxy,
                "proxy_return_t_plus_1": round((proxy_target_close / entry_close) - 1.0, 12),
            }
        )

    if not records:
        return _empty_pair_frame()
    return pd.DataFrame(records).sort_values("event_date").reset_index(drop=True)


def apply_clean_overnight_filter(frame: pd.DataFrame) -> pd.DataFrame:
    """Keep only Mon-Thu US events with next-calendar-day Tue-Fri targets."""
    if frame.empty:
        return frame.copy()
    required = {"event_date", "foreign_target_date", "proxy_target_date"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"clean overnight filter missing columns: {sorted(missing)}")

    out = frame.copy()
    event_dates = pd.to_datetime(out["event_date"]).dt.date
    foreign_dates = pd.to_datetime(out["foreign_target_date"]).dt.date
    proxy_dates = pd.to_datetime(out["proxy_target_date"]).dt.date
    next_calendar_dates = event_dates.map(lambda item: item + timedelta(days=1))
    event_weekdays = pd.to_datetime(event_dates).dt.weekday
    foreign_weekdays = pd.to_datetime(foreign_dates).dt.weekday
    proxy_weekdays = pd.to_datetime(proxy_dates).dt.weekday
    mask = (
        event_weekdays.between(0, 3)
        & foreign_weekdays.between(1, 4)
        & proxy_weekdays.between(1, 4)
        & (foreign_dates == next_calendar_dates)
        & (proxy_dates == next_calendar_dates)
    )
    return out[mask].reset_index(drop=True)


def ensure_daily_prices_for_symbols(
    *,
    daily_prices: pd.DataFrame,
    symbols: list[str],
    period: str,
    store: MarketDataStore,
) -> pd.DataFrame:
    existing = set(daily_prices["symbol"]) if "symbol" in daily_prices.columns else set()
    missing = [symbol for symbol in symbols if symbol not in existing]
    if not missing:
        return daily_prices
    provider = YFinanceProvider()
    fetched = provider.download_daily_prices(
        YFinanceDailyRequest(symbols=missing, period=period)
    )
    if not fetched.empty:
        store.upsert_table("daily_prices", fetched, key_columns=["symbol", "session_date"])
    return store.read_table("daily_prices")


def scan_universe(
    *,
    daily_prices: pd.DataFrame,
    markets: list[ForeignMarket],
    us_symbols: list[str],
    window: int,
    step: int,
    cause_symbols: list[str] | None = None,
    clean_overnight: bool = True,
) -> list[PairAnalysis]:
    causes = cause_symbols if cause_symbols is not None else ["us_basket", *us_symbols]
    analyses: list[PairAnalysis] = []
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
                    analyze_pair(
                        frame=frame,
                        market=market,
                        proxy_symbol=proxy_symbol,
                        cause=cause,
                        window=window,
                        step=step,
                    )
                )
    return analyses


def analyze_pair(
    *,
    frame: pd.DataFrame,
    market: ForeignMarket,
    proxy_symbol: str,
    cause: str,
    window: int,
    step: int,
) -> PairAnalysis:
    foreign = analyze_target(
        frame=frame,
        target_col="foreign_return_t_plus_1",
        window=window,
        step=step,
    )
    proxy = analyze_target(
        frame=frame,
        target_col="proxy_return_t_plus_1",
        window=window,
        step=step,
    )
    full_agreement = _directions_agree(
        foreign["full"]["direction"],
        proxy["full"]["direction"],
    )
    latest_agreement = _directions_agree(
        _latest_direction(foreign),
        _latest_direction(proxy),
    )
    return PairAnalysis(
        market=market.name,
        foreign_symbol=market.foreign_symbol,
        proxy_symbol=proxy_symbol,
        cause=cause,
        sample_start=frame["event_date"].min(),
        sample_end=frame["event_date"].max(),
        sample_count=len(frame),
        foreign=foreign,
        proxy=proxy,
        full_agreement=full_agreement,
        latest_agreement=latest_agreement,
        alignment_risk=market.name.lower() == "india",
    )


def analyze_target(
    *,
    frame: pd.DataFrame,
    target_col: str,
    window: int,
    step: int,
) -> dict[str, object]:
    full = signed_hac(frame["cause_return"], frame[target_col])
    windows = rolling_windows(
        frame=frame,
        target_col=target_col,
        window=window,
        step=step,
    )
    return {
        "full": window_dict(full),
        "rolling_window_count": len(windows),
        "counts": {
            "positive": sum(item.direction == "positive" for item in windows),
            "negative": sum(item.direction == "negative" for item in windows),
            "none": sum(item.direction == "none" for item in windows),
        },
        "longest_positive_streak": longest_streak(windows, "positive"),
        "longest_negative_streak": longest_streak(windows, "negative"),
        "first_positive": first_window(windows, "positive"),
        "last_positive": last_window(windows, "positive"),
        "first_negative": first_window(windows, "negative"),
        "last_negative": last_window(windows, "negative"),
        "latest_window": window_dict(windows[-1]) if windows else None,
    }


def rolling_windows(
    *,
    frame: pd.DataFrame,
    target_col: str,
    window: int,
    step: int,
) -> list[WindowResult]:
    rows = frame.sort_values("event_date").reset_index(drop=True)
    out: list[WindowResult] = []
    for start in range(0, len(rows) - window + 1, step):
        chunk = rows.iloc[start:start + window]
        evidence = signed_hac(chunk["cause_return"], chunk[target_col])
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
        [np.inf, -np.inf],
        np.nan,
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
        "direction": item.direction,
        "sample_count": item.sample_count,
    }


def render_markdown(
    *,
    universe_path: str,
    settings_path: str,
    daily_path: str,
    window: int,
    step: int,
    analyses: list[PairAnalysis],
    clean_overnight: bool,
    cause_symbols_path: str | None = None,
) -> str:
    ranked = sorted(
        analyses,
        key=lambda item: (
            item.latest_agreement,
            item.full_agreement,
            _event_total(item.proxy),
            _event_total(item.foreign),
            item.sample_count,
        ),
        reverse=True,
    )
    lines = [
        "# Signed Coupling Candidate Scan",
        "",
        "Question: which Asia index/proxy pairs showed positive or negative signed coupling events from US index moves at t0?",
        "",
        "Method: rolling HAC OLS regressions on daily OHLCV. A rolling window counts as positive or negative only when p <= 0.05 and beta/correlation have the same sign.",
        "",
        f"- Universe: `{universe_path}`",
        f"- Settings: `{settings_path}`",
        f"- Daily data: `{daily_path}`",
        f"- Rolling window: {window} trading days",
        f"- Step: {step} trading days",
        f"- Clean overnight filter: {'on' if clean_overnight else 'off'}",
        f"- Cause symbols: `{cause_symbols_path}`" if cause_symbols_path else "- Cause symbols: broad US index causes",
        f"- Candidate analyses: {len(analyses)}",
        "",
        "## Bottom Line",
        "",
        f"- Full-sample A-to-B and A-to-T direction agreements: {sum(item.full_agreement for item in analyses)}",
        f"- Latest-window A-to-B and A-to-T direction agreements: {sum(item.latest_agreement for item in analyses)}",
        "- India is included but flagged as alignment risk because same-day session timing needs stricter handling before promotion.",
        "",
        "## Ranked Candidate Summary",
        "",
        "| Rank | Market | Proxy | Cause | Sample | Foreign Full | Proxy Full | Foreign Events +/- | Proxy Events +/- | Latest Foreign | Latest Proxy | Full Agree | Latest Agree | Risk |",
        "|---:|---|---|---|---:|---|---|---:|---:|---|---|---:|---:|---|",
    ]
    for index, item in enumerate(ranked, start=1):
        foreign_latest = item.foreign["latest_window"] or {}
        proxy_latest = item.proxy["latest_window"] or {}
        lines.append(
            "| "
            + " | ".join(
                [
                    str(index),
                    item.market,
                    item.proxy_symbol,
                    item.cause,
                    str(item.sample_count),
                    _format_full(item.foreign),
                    _format_full(item.proxy),
                    _format_counts(item.foreign),
                    _format_counts(item.proxy),
                    _format_latest(foreign_latest),
                    _format_latest(proxy_latest),
                    str(item.full_agreement),
                    str(item.latest_agreement),
                    "alignment" if item.alignment_risk else "",
                ]
            )
            + " |"
        )

    lines.extend(
        [
            "",
            "## By Market",
            "",
        ]
    )
    for market in sorted({item.market for item in analyses}):
        market_items = [item for item in ranked if item.market == market]
        lines.extend(
            [
                f"### {market}",
                "",
                "| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |",
                "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|",
            ]
        )
        for item in market_items:
            lines.append(
                "| "
                + " | ".join(
                    [
                        item.proxy_symbol,
                        item.cause,
                        str(item.foreign["counts"]["positive"]),
                        str(item.foreign["counts"]["negative"]),
                        str(item.proxy["counts"]["positive"]),
                        str(item.proxy["counts"]["negative"]),
                        str(item.foreign["longest_positive_streak"]["count"]),
                        str(item.foreign["longest_negative_streak"]["count"]),
                        str(item.proxy["longest_positive_streak"]["count"]),
                        str(item.proxy["longest_negative_streak"]["count"]),
                        _format_latest(item.foreign["latest_window"] or {}),
                        _format_latest(item.proxy["latest_window"] or {}),
                    ]
                )
                + " |"
            )
        lines.append("")

    lines.extend(
        [
            "## Notes",
            "",
            "- `Foreign` means US cause at t0 versus the foreign index next-session open-to-close return.",
            "- `Proxy` means US cause at t0 versus the tradable ETF next-session close-to-close return.",
            "- This is research evidence only. It does not promote any pair to live trading.",
            "- Daily US close/open is the research proxy for the pre-close event move.",
        ]
    )
    return "\n".join(lines)


def _symbol_returns(daily_prices: pd.DataFrame, symbol: str) -> pd.DataFrame:
    prices = daily_prices.copy()
    prices["session_date"] = pd.to_datetime(prices["session_date"]).dt.date
    rows = prices[prices["symbol"] == symbol].copy()
    if rows.empty:
        return pd.DataFrame(columns=["session_date", "daily_return", "close"])
    rows = rows.sort_values("session_date")
    rows["daily_return"] = (
        rows["close"].astype(float) / rows["open"].astype(float)
    ) - 1.0
    return rows[["session_date", "daily_return", "close"]].dropna()


def _cause_returns(
    daily_prices: pd.DataFrame,
    *,
    cause_symbol: str,
    us_symbols: list[str] | None,
) -> pd.DataFrame:
    if cause_symbol != "us_basket":
        single = _symbol_returns(daily_prices, cause_symbol)
        return single.rename(
            columns={"session_date": "event_date", "daily_return": "cause_return"}
        )[["event_date", "cause_return"]]

    frames = []
    for symbol in us_symbols or []:
        returns = _symbol_returns(daily_prices, symbol)
        if returns.empty:
            continue
        frames.append(
            returns.rename(columns={"daily_return": symbol})[["session_date", symbol]]
        )
    if not frames:
        return pd.DataFrame(columns=["event_date", "cause_return"])
    wide = frames[0]
    for frame in frames[1:]:
        wide = wide.merge(frame, on="session_date", how="outer")
    symbol_cols = [col for col in wide.columns if col != "session_date"]
    wide["cause_return"] = wide[symbol_cols].mean(axis=1)
    return wide.rename(columns={"session_date": "event_date"})[
        ["event_date", "cause_return"]
    ].dropna()


def _next_date(dates: list[object], event_date: object) -> object | None:
    index = bisect_right(dates, event_date)
    if index >= len(dates):
        return None
    return dates[index]


def _empty_pair_frame() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "event_date",
            "cause_return",
            "foreign_target_date",
            "foreign_return_t_plus_1",
            "proxy_target_date",
            "proxy_return_t_plus_1",
        ]
    )


def _directions_agree(left: str, right: str) -> bool:
    return left != "none" and left == right


def _latest_direction(analysis: dict[str, object]) -> str:
    latest = analysis["latest_window"]
    if not latest:
        return "none"
    return str(latest["direction"])


def _event_total(analysis: dict[str, object]) -> int:
    return int(analysis["counts"]["positive"]) + int(analysis["counts"]["negative"])


def _format_full(analysis: dict[str, object]) -> str:
    full = analysis["full"]
    return (
        f"{full['direction']} "
        f"(b={float(full['beta']):.4f}, ic={float(full['ic']):.3f}, "
        f"p={float(full['p_value']):.3g})"
    )


def _format_counts(analysis: dict[str, object]) -> str:
    counts = analysis["counts"]
    return f"{counts['positive']}/{counts['negative']}"


def _format_latest(latest: dict[str, object]) -> str:
    if not latest:
        return "none"
    return (
        f"{latest['direction']} "
        f"({latest['start']} to {latest['end']}, p={float(latest['p_value']):.3g})"
    )


if __name__ == "__main__":
    main()
