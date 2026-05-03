# Daily Viability Monitor Design

## Goal

Build a daily-updating paper-trading monitor that pools data, refreshes coupling evidence, evaluates buy signals, and only alerts when a trade is viable.

## Current State

The repository already has event construction, coupling scans, signal scoring, threshold tuning, sizing, and Telegram alert formatting. The production gap is statefulness: daily collection can replace historical tables, research artifacts are JSON files rather than queryable state, and the daily runner can emit decisions without an explicit active-trade or viability ledger.

## Architecture

The monitor will add a stateful layer around the existing pipeline. `MarketDataStore` will support append/upsert writes keyed by natural identifiers, so daily data pooling accumulates evidence. A new monitor module will persist coupling artifacts, daily decisions, and active paper trades in DuckDB/Parquet tables.

The daily job will run in quiet mode by default. It updates data, rebuilds event tables, refreshes coupling when enough samples exist, computes current scores and expected net edge, applies a viability gate, and sends Telegram only for actionable BUY alerts.

## Data Flow

1. Collect intraday and daily bars.
2. Upsert pooled bars into `bars_raw`, `daily_prices`, and `foreign_sessions`.
3. Rebuild event tables from the pooled store.
4. Refresh coupling into `promoted_pairs`.
5. Evaluate the latest row per proxy into `daily_signal_decisions`.
6. Alert only when the final decision is `BUY` and no active paper trade already exists for the proxy.

## Viability Gate

A trade is viable only if every condition passes:

- data is fresh enough for the configured run date
- coupling is promoted for the proxy
- sample count meets the minimum
- signal score is at or above the entry threshold
- expected net return is positive after costs
- liquidity and model-health flags are true
- Kelly sizing produces at least one share
- the proxy is not already in `active_paper_trades`

## Error Handling

Provider failures should not trigger alerts. They should produce a stored decision with `action = "NO_TRADE"` and a specific reason such as `data_collection_failed` or `insufficient_history`. Telegram errors should fail the command loudly when `dry_run = false`.

## Testing

Tests will cover append/upsert behavior, coupling-artifact persistence, viability-gate rejection reasons, duplicate-alert suppression, and end-to-end dry-run alert formatting.

## Non-Goals

This does not place broker orders, trade daily by force, guarantee profitable trades, or promote pairs without statistical evidence.
