# Signed Coupling Strategy Design

## Summary

The current coupling scanner treats positive A->T relationships as the main
valid signal shape. The KOSPI daily assessment showed a different pattern:
US index moves have influenced KOSPI next-session returns in both directions
across history, with long negative and positive regimes. The scanner should
therefore identify signed, regime-aware coupling events instead of rejecting
non-positive relationships by default.

This design adds a research-first signed coupling scan across the Asia universe,
then uses its results to update the production coupling signal logic.

## Goals

- Detect whether a US index or basket at `t0` influenced a foreign index at
  `t1`, positively or negatively.
- Scan several candidate pairs and report which pairs showed coupling events,
  how often they appeared, and how persistent they were.
- Preserve the current daily live runner's intraday-only behavior.
- Make negative coupling tradable by inverting the signal score rather than
  rejecting the pair.
- Separate economic coupling (`A -> B`) from tradable proxy coupling (`A -> T`).

## Non-Goals

- This does not add exit automation.
- This does not promote any pair automatically into live trading.
- This does not add full settings schema validation.
- This does not use DTW on full daily histories because the existing DTW
  implementation is quadratic and too slow for universe-wide daily scans.

## Candidate Universe

The first scan uses the existing Asia universe.

US causes:

- `us_basket`: equal-weighted `QQQ`, `SPY`, and `DIA`
- `QQQ`
- `SPY`
- `DIA`

Foreign indices:

- Korea: `^KS11`
- Taiwan: `^TWII`
- Japan: `^N225`
- China/Hong Kong: `^HSI`
- India: `^NSEI`

Tradable proxies:

- Korea: `EWY`, `FLKR`, `KORU`
- Taiwan: `EWT`
- Japan: `EWJ`, `DXJ`
- China/Hong Kong: `FXI`, `EWH`, `ASHR`
- India: `INDA`, `EPI`

## Research Scan

Add a standalone research script:

- `scripts/scan_signed_couplings.py`

The script reads daily OHLCV from the existing `daily_prices` parquet/cache and
builds daily returns compatible with the existing research approximation:

- US/proxy return: daily `close / open - 1`
- foreign index label: next session `close / open - 1`
- proxy tradable label: next session `close / close.shift(1) - 1`

For each `A -> B` and `A -> T` candidate, it runs rolling HAC OLS:

- rolling window: 504 trading days
- step: 21 trading days
- coupling event: `p <= 0.05` and beta/correlation have the same sign
- direction: positive if beta and correlation are positive, negative if both
  are negative, otherwise none

The report records:

- full-sample beta, IC, and p-value
- positive event count
- negative event count
- no-event count
- longest positive streak
- longest negative streak
- first and last event windows by direction
- latest window status
- proxy agreement: whether `A -> B` and `A -> T` share a compatible direction

Primary output:

- `docs/signed_coupling_candidates.md`

## Strategy Update

After the research scan identifies useful candidates, update scanner outputs to
carry signed evidence:

- `a_to_b_direction`
- `a_to_t_direction`
- `latest_a_to_b_direction`
- `latest_a_to_t_direction`
- positive/negative event counts
- positive/negative longest streaks
- latest rolling-window p-values and betas

Replace positive-only rejection logic with signed logic:

- reject pairs with no statistically significant coupling evidence
- reject pairs whose recent regime is insignificant when recent confirmation is
  required
- reject pairs where economic `A -> B` coupling and tradable `A -> T` coupling
  disagree
- allow negative coupling when the signal transform can invert it

Add a signed score for strategy generation:

```text
signed_score = coupling_direction * raw_us_return
```

where `coupling_direction` is `+1` for positive coupling and `-1` for negative
coupling. This keeps downstream threshold, validation, and sizing logic mostly
unchanged while allowing inverse regimes to be tested.

## Data Flow

1. Daily research mode collects US ETFs, VIX, FX, sectors, foreign indices, and
   proxies into `daily_prices`.
2. The signed scan reads `daily_prices` and builds candidate return tables.
3. Rolling signed tests produce candidate evidence.
4. The markdown report ranks candidates by recent significance, event count,
   streak length, and proxy agreement.
5. Scanner/signal updates consume signed evidence in later research runs.
6. The daily live pipeline remains based on 5-minute intraday bars and frozen
   promoted artifacts.

## Testing

Add focused tests for:

- signed direction classification
- longest streak calculation
- rolling coupling event counts
- agreement/disagreement between `A -> B` and `A -> T`
- scanner rejection reasons accepting negative signed coupling when inversion is
  available
- daily live orchestration remaining intraday-only

Run:

```bash
rtk .venv/bin/python -m pytest tests/
```

## Decisions

- Implement the standalone signed scan/report first so candidate evidence is
  visible before production scanner behavior changes.
- Add signed scanner/signal support behind the research path after the report is
  generated. Do not promote any candidate automatically.
- Include India in the candidate report, but mark it as an alignment-risk market
  until overlapping-session handling is tightened.
