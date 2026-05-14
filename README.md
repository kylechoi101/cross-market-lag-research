# Cross-Market Lead-Lag Strategy Research Pipeline

> A rigorous, end-to-end research pipeline for testing whether US equity market
> movements predict overnight returns in foreign markets through US-listed
> proxy ETFs. **Spoiler: they don't — and the pipeline correctly proved it.**

## The Result

This pipeline scanned **13 global markets**, **156 directed pairs**, and
**588 coupling analyses**. The findings:

- **Cross-market coupling is real.** 60 latest-window promotions vs. a
  permutation null mean of 20 (3× chance, past p99). US markets
  statistically lead Asia, Europe, and Australasia at the index level.
- **The signal doesn't transmit to tradable instruments.** US-listed proxy
  ETFs (EWJ, EWY, EWA, EWU) show 1–22% IC transmission from their
  underlying indexes. The proxy ETF reprices overnight via authorized
  participant arbitrage, consuming the gap before retail can trade it.
- **The pipeline correctly killed every candidate.** DSR, PBO, White's
  Reality Check, cost stress, and walk-forward validation all rejected
  promotion. Zero false positives.

The fact that the system produced a clean negative result — rather than a
false positive that would have lost money — is the point. The validation
gates work.

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│  Universe    │────▶│  Data Pool   │────▶│  Event       │
│  (TOML)     │     │  (yfinance,  │     │  Builder     │
│             │     │   GuruFocus, │     │  (15:50 ET   │
│             │     │   paid APIs) │     │   alignment) │
└─────────────┘     └──────────────┘     └──────┬───────┘
                                                │
                    ┌──────────────┐     ┌──────▼───────┐
                    │  Validation  │◀────│  Coupling    │
                    │  Battery     │     │  Scanner     │
                    │  (DSR, PBO,  │     │  (Granger,   │
                    │   WRC, cost  │     │   ARDL, DTW, │
                    │   stress)    │     │   HAC-OLS)   │
                    └──────┬───────┘     └──────────────┘
                           │
                    ┌──────▼───────┐     ┌──────────────┐
                    │  Signal      │────▶│  Execution   │
                    │  Scoring &   │     │  Plan &      │
                    │  Kelly       │     │  Telegram    │
                    │  Sizing      │     │  Alert       │
                    └──────────────┘     └──────────────┘
```

### Pipeline Stages

| Stage | Module | What It Does |
|---|---|---|
| Universe | `config/*.toml` | Markets, session times, proxy ETFs, FX pairs |
| Data | `data/`, `storage/duckdb_store.py` | DuckDB + Parquet dual storage, multi-provider |
| Events | `pipeline/strategy_builder.py` | Timestamp-aligned features at 15:50 ET |
| Coupling | `pipeline/scanner.py` | HAC-OLS, Granger, ARDL, DTW, BH-FDR correction |
| Signals | `strategy/signals.py` | 10 signal families, walk-forward feature selection |
| Thresholds | `pipeline/calibration.py` | Expanding-window optimization with purged splits |
| Validation | `validation/` | DSR, PBO, White's Reality Check, cost stress |
| Sizing | `strategy/sizing.py` | Uncertainty-adjusted Kelly with caps |
| Execution | `pipeline/execution_plan.py` | Trade decisions, Telegram alerts |
| Orchestration | `pipeline/orchestrator.py` | End-to-end research and daily pipelines |

## Key Research Findings

### Index-Level Coupling Is Real

US daily returns predict next-day foreign index returns with strong, persistent
information coefficients:

| Flow | IC | Significant Windows |
|---|---|---|
| US → Australia (^AXJO) | +0.527 | 345/369 |
| US → Japan (^N225) | +0.345 | 604/670 |
| Germany → Australia | +0.381 | 350/374 |
| France → Japan | +0.317 | 345/389 |
| US → UK (^FTSE) | +0.250 | 447/475 |

### Proxy ETF Transmission Is Dead

The same signal measured on US-listed proxy ETFs collapses to near zero:

| Flow | Index IC | Proxy | Proxy IC | Transmission |
|---|---|---|---|---|
| US → Australia | +0.527 | EWA | -0.011 | 2.1% |
| US → Japan | +0.345 | EWJ | -0.078 | 22.7% |
| France → Japan | +0.317 | EWJ | +0.003 | 1.1% |
| US → UK | +0.250 | EWU | -0.016 | 6.3% |

EWJ has *negative* IC when ^N225 is positive — the proxy ETF prices the
opposite direction due to authorized participant rebalancing mechanics.

### Korea Anchor: Confirmed Dead

The original Korea thesis (US → KOSPI → KORU/EWY) was tested exhaustively:

- EWY: 0/287 positive rolling windows
- KORU: 0/133 positive rolling windows
- Validation failures: DSR, PBO, White's Reality Check, cost stress — all failed
- Overnight gap analysis: when US > +1%, KORU overnight return = **-34 bps** (wrong direction)

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
mkdir -p data/logs
.venv/bin/python -m pytest
```

Copy `.env.example` to `.env` and add optional API credentials for paid data
providers and Telegram alerts.

### Environment Variables

| Variable | Required | Purpose |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | No | Telegram alert delivery |
| `TELEGRAM_CHAT_ID` | No | Telegram chat target |
| `GURUFOCUS_API_KEY` | No | GuruFocus daily price sidecar |
| `EODHD_API_KEY` | No | EODHD historical data |
| `POLYGON_API_KEY` | No | Polygon intraday data |

None are required for the research pipeline with yfinance (free).

### Data Provenance

This repository does not include proprietary market data. The default research
path uses yfinance/public market data, while optional provider adapters require
user-supplied API credentials. Generated DuckDB, Parquet, CSV, chart, and raw
vendor files are intentionally excluded from version control.

## CLI Tools

```bash
# Data collection
lag-data collect-history --symbols QQQ SPY DIA EWY KORU --period 60d --interval 5m
lag-data collect-daily-yfinance --symbols QQQ SPY DIA EWY --period max

# Statistical modeling
lag-model run-leadlag --csv events.csv --cause qqq_return --target ewy_t_plus_1
lag-model run-volatility --csv events.csv --target ewy_t_plus_1

# Strategy backtesting
lag-strategy backtest --csv strategy_events.csv --entry-threshold 0.7
lag-strategy cost-stress --csv strategy_events.csv --stress-bps 0 25 50 100
lag-strategy promotion-check --a-to-b-p 0.01 --a-to-t-p 0.02 ...

# End-to-end pipelines
lag-pipeline research --universe config/universe.global.toml --settings config/settings.global-research.toml
lag-pipeline run --universe config/universe.korea-anchor.toml --settings config/settings.example.toml
```

## Methodology

### Coupling Detection

For each directed pair (cause market A → target market B):

1. Compute daily close-to-close returns for both markets
2. Align with A[t] predicting B[t+1] (next clean trading day)
3. Apply the **clean overnight rule**: only use Mon→Tue through Thu→Fri
   observations, excluding weekends and holidays
4. Test coupling via HAC-robust OLS (Newey-West, 5 lags):
   - β coefficient and p-value
   - Rank information coefficient (IC)
   - Sign agreement: both β and IC must be same sign with p ≤ 0.05
5. Apply Benjamini-Hochberg FDR correction across all pairs
6. Rolling-window analysis (504 trading days, step 21) to detect regime changes

### Validation Battery

Every candidate must pass **all** gates before promotion:

| Gate | Method | Purpose |
|---|---|---|
| Coupling (A→B) | HAC-OLS, p ≤ 0.05 | Index-level causality |
| Coupling (A→T) | HAC-OLS, p ≤ 0.05 | Proxy-level causality |
| Direction match | Sign(A→B) == Sign(A→T) | Index and proxy agree |
| DSR | Deflated Sharpe Ratio | Multiple testing correction |
| PBO | Probability of Backtest Overfitting | CSCV-based |
| WRC | White's Reality Check | Bootstrap null |
| Cost stress | Spread + commission sensitivity | Survives realistic costs |
| Holdout | Out-of-sample net return > 0 | Walk-forward validation |
| Rolling regime | Latest window confirms direction | Current-regime check |

### Signal Scoring

10 signal families generate daily scores from event-aligned features:

- `mean_us_indices`: Average return of QQQ, SPY, DIA
- `nasdaq_only`: QQQ return only
- `weighted_us_basket`: Volume-weighted US basket
- `vix_weighted`: VIX-adjusted US return
- `momentum_blend`: Trailing momentum with intraday signal
- `fx_adjusted`: FX-hedged signal
- `controlled_linear_features`: Walk-forward OLS with selected features
- Plus sector-specific variants

Walk-forward feature selection prevents lookahead bias. Expanding-window OLS
coefficients are fitted on training data only.

### Position Sizing

Uncertainty-adjusted Kelly criterion with configurable caps:

```
f* = (p × b - q) / b
f_adjusted = f* × confidence_factor
f_capped = min(f_adjusted, max_fraction)
```

Where `p` is estimated win probability, `b` is win/loss ratio, and the
confidence factor decays with estimation uncertainty.

## Project Structure

```
time_lag_strategy/
├── config/                      # Universe and settings TOML files
│   ├── universe.global.toml     # 13-market global universe
│   ├── universe.korea-anchor.toml
│   ├── settings.example.toml
│   └── settings.global-research.toml
├── docs/                        # Research results and reports
│   ├── global_coupling_candidates.md
│   ├── proxy_decay_diagnostic.json
│   └── ...
├── launchd/                     # macOS scheduler templates
├── scripts/                     # Standalone research scripts
│   ├── scan_global_couplings.py
│   ├── diagnose_proxy_decay.py
│   └── ...
├── src/time_lag_strategy/
│   ├── alerts/                  # Telegram integration
│   ├── analysis/                # Anomaly detection, visualization
│   ├── cli/                     # CLI entry points
│   ├── data/                    # yfinance and optional API provider adapters
│   ├── model/                   # Lead-lag and volatility models
│   ├── pipeline/                # Orchestration, scanning, calibration
│   ├── storage/                 # DuckDB + Parquet store
│   ├── strategy/                # Backtesting, signals, costs, sizing
│   └── validation/              # DSR, PBO, WRC, promotion gates
├── tests/                       # Test suite
├── data_guide.md                # Data provider comparison
└── pyproject.toml
```

## What This Project Demonstrates

1. **End-to-end quantitative research pipeline** — from data collection through
   validation to execution-ready alerts
2. **Rigorous statistical methodology** — HAC-robust inference, BH-FDR
   correction, walk-forward validation, multiple overfitting controls
3. **Correct negative result** — the validation suite killed every candidate
   before capital was deployed. Zero false positives, zero losses
4. **Production-grade engineering** — frozen dataclasses, TOML-driven config,
   multi-provider data abstraction, DuckDB + Parquet storage, 95 tests
5. **Research discipline** — the project reports a negative result clearly,
   documents validation failures, and avoids presenting an untradeable
   statistical relationship as an executable edge

## Disclaimer

This project is research software. It does not execute trades, provide
financial advice, or guarantee any trading outcomes. The research conclusion
is that the tested strategy does not produce a tradable edge through
US-listed proxy ETFs. Use at your own risk.

## License

**CC BY-NC-SA 4.0** — Creative Commons Attribution-NonCommercial-ShareAlike 4.0
International. See [LICENSE](LICENSE) for the full legal text.

In plain English:

- **Attribution** — credit the original author when you use this work.
- **NonCommercial** — you may NOT use this work for commercial purposes.
  No selling, no monetized products, no paid services built on top of it.
- **ShareAlike** — if you remix, transform, or build upon this work, you
  MUST distribute your contributions under the same CC BY-NC-SA 4.0 license.
  Derivative works must remain open and non-commercial.

If you want to use this work commercially, contact the author for a separate
licensing arrangement.
