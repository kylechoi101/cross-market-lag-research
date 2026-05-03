# Cross-Market Pre-Close Proxy Lag Strategy v1

Local research and paper-alert tooling for timestamp-aligned `A_t -> B_t+1`
and `A_t -> T_t+1` lead-lag tests. The system is long-only and never executes
orders; alerts are intended for manual review before trading through KB
Securities M-able.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
mkdir -p data/logs
.venv/bin/python -m pytest
```

Copy `.env.example` to `.env` and add Telegram credentials if you want live
Telegram delivery. Add `GURUFOCUS_API_KEY` if you want the GuruFocus daily-price
sidecar to populate cached daily prices and `foreign_sessions`. Keep
`dry_run = true` in `config/settings.example.toml` while collecting enough
forward samples.

## Projects

- `lag-data`: yfinance collection, raw bar normalization, DuckDB + Parquet
  storage, and event-time feature/label construction.
- `lag-model`: rigorous lead-lag research with VAR lag selection, Granger,
  ARDL, DTW permutation tests, stationarity checks, BH/FDR correction, and
  ARX-GARCH volatility modeling.
- `lag-strategy`: threshold backtests, multiprocessing-aware threshold tuning,
  cost stress, promotion checks, uncertainty-adjusted Kelly sizing, and
  Telegram paper alerts.
- `lag-system`: local health checks.

## CLI

```bash
lag-system healthcheck
lag-data collect-history --symbols QQQ SPY DIA EWY EWT EWJ FXI INDA --period 60d --interval 5m
lag-data collect-gurufocus-prices --symbols AAPL MSFT --start-date 2026-01-01 --end-date 2026-01-31
lag-model run-leadlag --csv path/to/event_frame.csv --cause qqq_return --target ewy_t_plus_1
lag-model run-volatility --csv path/to/event_frame.csv --target ewy_t_plus_1 --exog qqq_return spy_return
lag-strategy backtest --csv path/to/strategy_events.csv --entry-threshold 0.7 --exit-threshold 0.4
lag-strategy tune-thresholds --csv path/to/strategy_events.csv --entry-thresholds 0.5 0.7 0.9 --exit-thresholds 0.3 0.5
lag-strategy cost-stress --csv path/to/strategy_events.csv --entry-threshold 0.7 --exit-threshold 0.4 --stress-bps 0 25 50 100
lag-strategy promotion-check --a-to-b-p 0.01 --a-to-t-p 0.02 --dtw-p 0.03 --volatility-passed --dsr-probability 0.97 --pbo 0.12 --white-reality-p 0.04 --holdout-net-return 0.03 --cost-stress-survives --live-ic-positive
lag-strategy paper-alert --symbol EWY --score 0.8 --expected-net-return 0.012 --confidence 0.74 --target-fraction 0.03 --target-notional 3000 --shares 60
```

Promotion checks deliberately ignore descriptive beta/correlation as sufficient
evidence. They require `A_t -> B_t+1`, `A_t -> T_t+1`, DTW, volatility,
DSR/PBO/WRC, holdout, cost stress, and live IC gates to pass.

## Notes

yfinance intraday history is limited, so the collector is part of the research
dataset creation process. Use the recent 60-day window only as a smoke test;
promotion should wait for forward-collected, event-time samples.

For a long-history free research pass, set `research_price_mode = "daily"` and
`daily_history_period = "max"` under `[data]`. Daily mode uses yfinance daily
OHLCV and approximates the 15:50 ET event price with the daily close, preserving
the same feature schema for coupling scans and validation. The daily alert
runner still collects 5-minute bars for live 15:50 ET decisions.

The launchd plist files are templates. They assume the Mac is using
America/Los_Angeles time, where `12:50` corresponds to the 15:50 ET event time
during normal US market calendar alignment.
