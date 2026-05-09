"""Index-vs-Proxy IC Diagnostic.

For each top candidate flow from the global scan, compare the index-on-index
coupling IC to the US-listed proxy ETF IC in matching rolling windows. This
answers the critical question: does the lead-lag signal transmit to tradable
instruments, or does it decay at the proxy level?

Usage:
    python scripts/diagnose_proxy_decay.py
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats


# ---------------------------------------------------------------------------
# Configuration: top candidate flows to diagnose
# ---------------------------------------------------------------------------

@dataclass
class CandidateFlow:
    cause: str           # cause market primary index symbol
    cause_name: str      # human readable
    target_index: str    # target market primary index symbol
    target_name: str
    target_proxies: list[str]  # US-listed proxy ETFs
    lead_hours: float


CANDIDATES = [
    CandidateFlow("^N225", "Japan", "^FTSE", "UK", ["EWU"], 1.0),
    CandidateFlow("^AXJO", "Australia", "^FTSE", "UK", ["EWU"], 1.0),
    CandidateFlow("^GSPC", "US", "^FTSE", "UK", ["EWU"], 11.0),
    CandidateFlow("^FCHI", "France", "^N225", "Japan", ["EWJ", "DXJ"], 8.5),
    CandidateFlow("^FCHI", "France", "^AXJO", "Australia", ["EWA"], 8.5),
    CandidateFlow("^GDAXI", "Germany", "^AXJO", "Australia", ["EWA"], 8.5),
    CandidateFlow("^GSPC", "US", "^AXJO", "Australia", ["EWA"], 4.0),
    CandidateFlow("^GSPC", "US", "^N225", "Japan", ["EWJ", "DXJ"], 4.0),
    CandidateFlow("^AXJO", "Australia", "^STOXX50E", "Eurozone", ["FEZ", "EZU"], 1.0),
    CandidateFlow("^N225", "Japan", "^STOXX50E", "Eurozone", ["FEZ", "EZU"], 1.0),
]

ROLLING_WINDOW = 504
ROLLING_STEP = 21


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_daily_prices(parquet_path: str | Path) -> pd.DataFrame:
    """Load and normalize daily prices from the global research parquet."""
    df = pd.read_parquet(parquet_path)
    # Normalize column names
    if "session_date" in df.columns:
        df = df.rename(columns={"session_date": "date"})
    elif "Date" in df.columns:
        df = df.rename(columns={"Date": "date"})
    df["date"] = pd.to_datetime(df["date"])
    if "Symbol" in df.columns:
        df = df.rename(columns={"Symbol": "symbol"})
    if "Close" in df.columns:
        df = df.rename(columns={"Close": "close", "Open": "open",
                                 "High": "high", "Low": "low",
                                 "Volume": "volume"})
    return df.sort_values(["symbol", "date"]).reset_index(drop=True)


def compute_daily_returns(prices: pd.DataFrame, symbol: str) -> pd.Series:
    """Compute close-to-close daily returns for a symbol."""
    sym = prices[prices["symbol"] == symbol].set_index("date")["close"].sort_index()
    return sym.pct_change().dropna()


# ---------------------------------------------------------------------------
# Rolling IC computation
# ---------------------------------------------------------------------------

@dataclass
class RollingICResult:
    symbol: str
    is_index: bool
    windows: int
    positive_sig_windows: int
    negative_sig_windows: int
    none_windows: int
    median_ic: float
    mean_ic: float
    median_beta: float
    latest_ic: float | None
    latest_p: float | None
    latest_direction: str
    ic_series: list[float] = field(default_factory=list)


def rolling_ic_analysis(
    cause_returns: pd.Series,
    target_returns: pd.Series,
    *,
    window: int = ROLLING_WINDOW,
    step: int = ROLLING_STEP,
) -> RollingICResult | None:
    """Run rolling HAC-OLS and IC analysis on aligned return series."""
    # Align
    common = cause_returns.index.intersection(target_returns.index)
    if len(common) < window + step:
        return None

    cause = cause_returns.reindex(common).dropna()
    target = target_returns.reindex(common).dropna()
    common = cause.index.intersection(target.index)
    cause = cause.loc[common]
    target = target.loc[common]

    # Shift: target is next-day return after cause day
    # cause[t] predicts target[t+1]
    cause_shifted = cause.iloc[:-1]
    target_shifted = target.iloc[1:]
    cause_shifted.index = target_shifted.index  # align indices

    n = len(cause_shifted)
    if n < window:
        return None

    ics = []
    betas = []
    p_values = []
    directions = []

    starts = range(0, n - window + 1, step)
    for start in starts:
        end = start + window
        c = cause_shifted.iloc[start:end]
        t = target_shifted.iloc[start:end]

        ic = float(c.corr(t))
        ics.append(ic)

        x = sm.add_constant(c.values.astype(float), has_constant="add")
        y = t.values.astype(float)
        try:
            fit = sm.OLS(y, x).fit(cov_type="HAC", cov_kwds={"maxlags": 5})
            beta = float(fit.params[1])
            p = float(fit.pvalues[1])
        except Exception:
            beta = 0.0
            p = 1.0

        betas.append(beta)
        p_values.append(p)

        if p <= 0.05 and beta > 0 and ic > 0:
            directions.append("positive")
        elif p <= 0.05 and beta < 0 and ic < 0:
            directions.append("negative")
        else:
            directions.append("none")

    pos = sum(1 for d in directions if d == "positive")
    neg = sum(1 for d in directions if d == "negative")
    non = sum(1 for d in directions if d == "none")

    return RollingICResult(
        symbol=target.name if hasattr(target, "name") else "unknown",
        is_index=False,
        windows=len(ics),
        positive_sig_windows=pos,
        negative_sig_windows=neg,
        none_windows=non,
        median_ic=float(np.median(ics)),
        mean_ic=float(np.mean(ics)),
        median_beta=float(np.median(betas)),
        latest_ic=ics[-1] if ics else None,
        latest_p=p_values[-1] if p_values else None,
        latest_direction=directions[-1] if directions else "none",
        ic_series=ics,
    )


# ---------------------------------------------------------------------------
# Main diagnostic
# ---------------------------------------------------------------------------

def run_diagnostic() -> dict:
    parquet_path = Path("data/global_research_parquet/daily_prices.parquet")
    if not parquet_path.exists():
        print(f"ERROR: {parquet_path} not found", file=sys.stderr)
        sys.exit(1)

    prices = load_daily_prices(parquet_path)
    available_symbols = set(prices["symbol"].unique())
    print(f"Loaded {len(prices)} rows, {len(available_symbols)} symbols\n")

    results: dict[str, dict] = {}

    for candidate in CANDIDATES:
        flow_key = f"{candidate.cause_name} → {candidate.target_name}"
        print(f"{'='*60}")
        print(f"  {flow_key} (lead {candidate.lead_hours}h)")
        print(f"{'='*60}")

        # Check data availability
        missing = []
        if candidate.cause not in available_symbols:
            missing.append(candidate.cause)
        if candidate.target_index not in available_symbols:
            missing.append(candidate.target_index)
        for proxy in candidate.target_proxies:
            if proxy not in available_symbols:
                missing.append(proxy)

        if missing:
            print(f"  SKIP — missing symbols: {missing}\n")
            continue

        cause_ret = compute_daily_returns(prices, candidate.cause)
        index_ret = compute_daily_returns(prices, candidate.target_index)

        # Index coupling
        index_result = rolling_ic_analysis(cause_ret, index_ret)
        if index_result is None:
            print(f"  SKIP — insufficient data for index\n")
            continue

        index_result.symbol = candidate.target_index
        index_result.is_index = True

        print(f"\n  INDEX ({candidate.target_index}):")
        print(f"    Windows: {index_result.windows}")
        print(f"    +sig / -sig / none: {index_result.positive_sig_windows} / "
              f"{index_result.negative_sig_windows} / {index_result.none_windows}")
        print(f"    Median IC: {index_result.median_ic:.4f}")
        print(f"    Latest IC: {index_result.latest_ic:.4f}, "
              f"p={index_result.latest_p:.4f}, "
              f"dir={index_result.latest_direction}")

        proxy_results = []
        for proxy_sym in candidate.target_proxies:
            proxy_ret = compute_daily_returns(prices, proxy_sym)
            proxy_result = rolling_ic_analysis(cause_ret, proxy_ret)
            if proxy_result is None:
                print(f"\n  PROXY ({proxy_sym}): SKIP — insufficient data")
                continue

            proxy_result.symbol = proxy_sym
            proxy_result.is_index = False
            proxy_results.append(proxy_result)

            # Transmission ratio
            transmission = (
                abs(proxy_result.median_ic) / abs(index_result.median_ic)
                if abs(index_result.median_ic) > 0.001 else 0.0
            )

            print(f"\n  PROXY ({proxy_sym}):")
            print(f"    Windows: {proxy_result.windows}")
            print(f"    +sig / -sig / none: {proxy_result.positive_sig_windows} / "
                  f"{proxy_result.negative_sig_windows} / {proxy_result.none_windows}")
            print(f"    Median IC: {proxy_result.median_ic:.4f}")
            print(f"    Latest IC: {proxy_result.latest_ic:.4f}, "
                  f"p={proxy_result.latest_p:.4f}, "
                  f"dir={proxy_result.latest_direction}")
            print(f"    ⚡ Transmission ratio: {transmission:.1%} "
                  f"{'✅ TRADABLE' if transmission >= 0.50 else '❌ DECAYED'}")

        flow_result = {
            "cause": candidate.cause,
            "cause_name": candidate.cause_name,
            "target_index": candidate.target_index,
            "target_name": candidate.target_name,
            "lead_hours": candidate.lead_hours,
            "index": {
                "symbol": index_result.symbol,
                "windows": index_result.windows,
                "positive_sig": index_result.positive_sig_windows,
                "negative_sig": index_result.negative_sig_windows,
                "median_ic": index_result.median_ic,
                "mean_ic": index_result.mean_ic,
                "latest_ic": index_result.latest_ic,
                "latest_p": index_result.latest_p,
                "latest_direction": index_result.latest_direction,
            },
            "proxies": [
                {
                    "symbol": pr.symbol,
                    "windows": pr.windows,
                    "positive_sig": pr.positive_sig_windows,
                    "negative_sig": pr.negative_sig_windows,
                    "median_ic": pr.median_ic,
                    "mean_ic": pr.mean_ic,
                    "latest_ic": pr.latest_ic,
                    "latest_p": pr.latest_p,
                    "latest_direction": pr.latest_direction,
                    "transmission_ratio": (
                        abs(pr.median_ic) / abs(index_result.median_ic)
                        if abs(index_result.median_ic) > 0.001 else 0.0
                    ),
                }
                for pr in proxy_results
            ],
        }
        results[flow_key] = flow_result
        print()

    # Summary table
    print("\n" + "=" * 80)
    print("  TRANSMISSION SUMMARY")
    print("=" * 80)
    print(f"{'Flow':<30} {'Index IC':>10} {'Proxy':>8} {'Proxy IC':>10} "
          f"{'Trans%':>8} {'Verdict':>12}")
    print("-" * 80)

    for flow_key, flow in results.items():
        idx_ic = flow["index"]["median_ic"]
        for proxy in flow["proxies"]:
            tr = proxy["transmission_ratio"]
            verdict = "✅ TRADABLE" if tr >= 0.50 else "⚠️ WEAK" if tr >= 0.25 else "❌ DEAD"
            print(f"{flow_key:<30} {idx_ic:>10.4f} {proxy['symbol']:>8} "
                  f"{proxy['median_ic']:>10.4f} {tr:>7.1%} {verdict:>12}")

    # Save results
    output_path = Path("docs/proxy_decay_diagnostic.json")
    output_path.write_text(json.dumps(results, indent=2, default=str))
    print(f"\nResults saved to {output_path}")

    return results


if __name__ == "__main__":
    run_diagnostic()
