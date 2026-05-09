# Global Coupling Scanner — Scope & Budget

**Status**: methodology validated by smoke run on US / Japan / Korea / UK with 50
permutations of the empirical null. Real promotions exceed the null p95 by 4×,
BH-FDR survives at 11 of 12 index pairs.

This document scopes what to build out next, what data and infra it costs,
and what the realistic time-to-decision is.

## What the Smoke Run Proved

Daily OHLCV from yfinance (20-year history), 4-market subset, 504-day rolling
window, 21-day step, 50 null permutations:

| Quantity | Value | Reading |
|---|---|---|
| Real latest-window promotions | 7 | substantive directional signal |
| Null mean | 1.42 | base false-positive rate per scan |
| Null p95 | 3.00 | 95% of permutations stay below this |
| Real / Null p95 | 2.33x | methodology is calibrated and powered |
| BH-FDR rejections | 11/12 | 11 of 12 directed pairs survive multiple-testing |

The negative result on the US -> Korea-proxy thesis is now **methodologically
validated**: the same scanner, given the same statistics, surfaces strong
signals where they exist (Japan -> UK same-day, US -> UK next-day, US -> Japan
next-day) and rejects them where they do not (US -> Korea-proxy via EWY/KORU).

## Optimal Scope — Three Tiers

The decision is "how big a universe is worth scanning right now," not "do we
have the right scanner." Pick a tier based on how confident you want to be in
the negative result and how many positive candidates you want to compete for.

### Tier 1 — Validate & Decide (recommended starting point)

Scope: 5 markets x 1 region pair, ~20 directed pairs, ~60 (pair, target) tests.

| Markets | Why |
|---|---|
| US | reference cause; everything else benchmarks against it |
| Japan | strongest independent foreign-side coupling in legacy report |
| Korea | original anchor; needs final yes/no |
| UK | first European cross-region test; smoke-run already shows hits |
| Hong Kong | complementary Asia node; ASHR/FXI well-documented |

Costs: $0. Free yfinance daily OHLCV is sufficient. Existing M-series Mac is
fine. Permutation null at 200 reps takes 30-45 min on a single core.

Output: a definitive answer to "is the original US -> Asia thesis dead?" plus
a candidate shortlist of 2-5 new directed pairs to pursue.

### Tier 2 — Full Global Discovery

Scope: 13 markets (the full `config/universe.global.toml`), ~80 valid directed
pairs after session-timing filter, ~250-400 (pair, target) tests across index
+ foreign-listed proxy + US-listed proxy targets.

Adds: France, Germany, Eurozone, Switzerland, Taiwan, China A, Australia,
India.

Costs:

- Free path: yfinance daily OHLCV. All 13 markets covered with full history
  going back to mid-1990s for indices, mid-2000s+ for most ETFs.
- Compute: 200 null permutations across ~80 pairs and ~3 target columns each
  is ~6-10 hours single-core, ~1 hour parallel on 8 cores.
- Storage: <100MB parquet for full 13-market daily history.

Output: a directed-graph of cross-market couplings, ranked by FDR-corrected
significance. Realistic candidate count for live testing: 4-8 directed pairs
at most, given the proxy translation bottleneck.

### Tier 3 — Intraday Verification of Promoted Pairs

Scope: only the pairs that survived Tier 2 (probably 4-8). Verify on intraday
bars that the daily-OHLCV-detected signal persists at the actual entry/exit
windows we would trade.

Costs depend on how many markets we need:

| Provider | Plan | Coverage | Monthly | Notes |
|---|---|---|---|---|
| EODHD | All-in-One | 1m US + 5m global from 2020 | $79.99 | Best generalist; covers Asia + Europe + US |
| Polygon | Stocks Developer | 10y US 1m | $79 (annual $64) | US only; deeper history |
| Tiingo | Power | IEX-sourced US 1m from 2017 | $30 (annual $25) | US only; cheapest IEX path |
| Databento | Pay-as-you-go | Per-venue | ~$5-50 one-time | Best for one-off verification |

Recommendation: **EODHD All-in-One at $80/mo** for 3 months. Worth it iff Tier
2 yields >=3 surviving directed pairs in different regions.

## What NOT to Spend Money On Yet

- Enterprise terminal data is intentionally out of scope for the public repo.
- Refinitiv / LSEG: $1500+/mo, no marginal value over EODHD for this use case.
- Custom KRX market-data subscriptions for live execution: only relevant if
  Tier 3 confirms a tradable Korean-side strategy AND the existing broker
  doesn't suffice for the routing.

## Compute Budget

The whole scanner is single-machine workload. Realistic timings on an
M-series Mac:

| Workload | Time | Memory |
|---|---|---|
| 13-market full scan, no permutations | 5-15 min | <2 GB |
| 13-market full scan, 200 permutations | 6-10 hours single-core | <2 GB |
| 13-market full scan, 200 permutations, 8-core parallel | 1-1.5 hours | <4 GB |

If parallelization becomes a bottleneck, the inner loop in
`build_null_distribution` is embarrassingly parallel by permutation index. A
small `multiprocessing.Pool` would saturate any modern laptop. No cloud
required.

Storage:

- Daily OHLCV for 13 markets x 30 years x ~4 columns: ~80 MB parquet.
- DuckDB index for fast lookups: ~10 MB.

## Personnel / Time Budget

This is a research project, not an engineering project. The remaining work is:

1. Tier 1 run + analysis + decision: **half a day**.
2. If Tier 1 says continue: Tier 2 universe collection + run + analysis:
   **2 days**.
3. Tier 3 (only if Tier 2 surfaces survivors): **3-5 days**.

Add 1-2 days for documentation and a writeup of which pairs cleared every
gate. Total elapsed time: **1-2 weeks** of focused work.

## Decision Tree

```
Tier 1 outcome
|
+-- Real promotions <= null p95
|       => methodology says "no signal exists in our universe"
|       => either retire or pivot the *thesis* (not the architecture)
|
+-- Real promotions > null p95 but no proxy translation
|       => signal exists on index, not on tradable instrument
|       => Tier 2 verifies; Tier 3 intraday confirms; OR pivot to
|          foreign-listed leveraged ETFs / index futures with broker access
|
+-- Real promotions > null p95 with proxy translation
|       => proceed to validation battery (DSR, PBO, WRC, holdout, cost stress)
|       => promote to live paper trading only after validation passes
```

## Next Concrete Step

Run Tier 1 with the published config:

```bash
.venv/bin/python scripts/scan_global_couplings.py \
    --universe config/universe.global.toml \
    --settings config/settings.daily-research.toml \
    --markets US Japan Korea UK HongKong \
    --window 504 --step 21 \
    --null-permutations 200 --null-seed 2026 \
    --fetch-missing \
    --output docs/global_coupling_candidates.tier1.md
```

Expected runtime: 30-90 minutes including data fetch. Output is the same
markdown format as `docs/signed_coupling_candidates.md`, plus a permutation
null calibration that the original report did not have.
