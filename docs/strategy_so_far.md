# Strategy So Far

## Objective

Find cross-market lead-lag regimes where a US market move at `t0` predicts the
next clean overnight session return for an Asia index and its tradable US-listed
proxy ETF.

The strategy is still in research mode. No pair is currently promoted for live
trading.

## Data Mode

Research uses yfinance daily OHLCV history:

- US cause return: daily close/open as the research approximation for the
  15:50 ET event move.
- Foreign index target: next clean overnight foreign session open/close return.
- Tradable proxy target: next clean overnight proxy ETF close/close return.

The live daily alert path remains intraday-only and uses 5-minute bars.

## Clean Overnight Rule

Use only clean overnight observations:

- US event day must be Monday through Thursday.
- Foreign target must be exactly the next calendar day, Tuesday through Friday.
- Proxy ETF target must also be exactly the next calendar day, Tuesday through
  Friday.

This removes Friday-to-Monday weekend effects and long holiday gaps. It also
means some otherwise valid trading sessions are deliberately excluded when a
foreign or US holiday breaks the clean next-day relationship.

## Coupling Definition

Coupling is signed:

- positive: beta and IC are positive, with `p <= 0.05`
- negative: beta and IC are negative, with `p <= 0.05`
- none: insignificant, or beta/IC signs disagree

Negative coupling is not rejected by default. It is potentially tradable only
when the foreign index and proxy ETF agree in the same negative direction.

## Candidate Universe

Core US causes:

- equal-weighted `us_basket` of `QQQ`, `SPY`, `DIA`
- `QQQ`
- `SPY`
- `DIA`

Expanded US industry causes live in `config/us_industry_causes.toml` and are
research-only candidates:

- semiconductors: `SMH`, `SOXX`
- autos and mobility: `CARZ`, `DRIV`
- food, beverage, and agriculture: `PBJ`, `FTXG`, `MOO`
- software, cloud, and cybersecurity: `IGV`, `SKYY`, `HACK`
- biotech and medical devices: `IBB`, `XBI`, `IHI`
- energy and clean energy: `XLE`, `OIH`, `TAN`, `ICLN`
- materials, mining, copper, and rare earths: `XME`, `PICK`, `COPX`, `REMX`
- industrials, aerospace, and transport: `XLI`, `ITA`, `XAR`, `IYT`
- financials and banks: `XLF`, `KRE`, `KBE`
- consumer discretionary, staples, and retail: `XLY`, `XLP`, `XRT`

Asia markets and proxies:

- Korea: `^KS11` with `EWY`, `FLKR`, `KORU`
- Taiwan: `^TWII` with `EWT`
- Japan: `^N225` with `EWJ`, `DXJ`
- China/Hong Kong: `^HSI` with `FXI`, `EWH`, `ASHR`
- India: `^NSEI` with `INDA`, `EPI`

India remains alignment-risk until session-close timestamps are modeled more
strictly.

## Current Research Gates

A candidate is interesting only if:

- `A -> B` foreign-index coupling is significant in a signed direction.
- `A -> T` proxy coupling is significant in the same signed direction.
- The latest rolling window confirms the same direction.
- The clean overnight rule is satisfied.
- Time-binned tests do not show the result is a one-off historical artifact.

A candidate is not live-tradable unless the latest rolling regime confirms both
foreign and proxy agreement.

## Current Findings

With the clean overnight filter on:

Core US index causes:

- Full-history signed agreements: `23 / 44`
- Latest rolling-window signed agreements: `0 / 44`
- 2019-2022 signed agreements: `4 / 44`
- 2019-2021 detect, then 2022 confirm agreements: `0 / 44`

The 2019-2022 clean overnight agreements are Korea-focused:

- `EWY` with `us_basket`: negative
- `EWY` with `QQQ`: negative
- `EWY` with `SPY`: negative
- `KORU` with `SPY`: negative

This supports the idea that Korea had a real historical negative coupling
episode, but it does not currently justify a live signal because latest-window
foreign/proxy agreement is still absent.

Expanded US industry ETF causes:

- Candidate analyses: `341`
- Full-history signed agreements: `55 / 341`
- Latest rolling-window signed agreements: `0 / 341`
- 2019-2022 signed agreements: `8 / 341`
- 2019-2021 detect, then 2022 confirm agreements: `0 / 341`

The strongest full-history industry agreements are mostly negative China/Hong
Kong, Taiwan, and Korea relationships versus US financials, health care,
industrials, software, semiconductors, energy, and staples. None are current
live candidates because the latest rolling window does not show matching
foreign/proxy agreement.

The 2019-2022 industry agreements are also negative:

- India `INDA` or `EPI` with `FTXG` or `XLP`, flagged as alignment risk.
- Korea `FLKR` with `XLP`.
- Korea `EWY` with `IHI` or `XLP`.
- Korea `KORU` with `XLP`.

The industry sweep broadens the historical evidence but does not change the
current trading answer: no expanded pair is promoted unless the latest regime
confirms both the foreign index and tradable proxy in the same signed direction.

## Global Multi-Market Scan (2026-05-08)

Full symmetric coupling scan across 13 markets, 156 directed pairs, 588
(pair × target) analyses.

Scan details:

- Universe: `config/universe.global.toml`
- Settings: `config/settings.global-research.toml`
- Rolling window: 504 trading days, step 21
- Permutation null: 200 permutations
- BH-FDR alpha: 0.05

Results:

- Latest-window signed promotions: `60`
- Full-sample signed promotions: `107`
- Permutation null mean: `20.45`, p95: `27.05`, p99: `32.02`
- BH-FDR rejections: `52`
- Conclusion: real 60 vs null mean 20.45 — **coupling signal is real** (≈3×
  chance, past p99)

Top index-on-index flows by IC and rolling consistency:

| Cause → Target     | Lead  | Index IC | +/- Windows |
|---------------------|-------|----------|-------------|
| US → Australia      | 4h    | 0.527    | 345/0       |
| Germany → Australia | 8.5h  | 0.381    | 350/0       |
| France → Australia  | 8.5h  | 0.368    | 350/0       |
| US → Japan          | 4h    | 0.345    | 604/0       |
| France → Japan      | 8.5h  | 0.317    | 345/0       |
| US → UK             | 11h   | 0.250    | 447/0       |
| Japan → UK          | 1h    | 0.222    | 380/0       |
| Australia → UK      | 1h    | 0.336    | 309/0       |

Korea anchor status: **dead**. EWY: 0/287 positive rolling windows. KORU:
0/133 positive rolling windows. All validation gates failed (DSR, PBO, White's
Reality Check, cost stress).

## Proxy Decay Diagnostic (2026-05-08)

Ran `scripts/diagnose_proxy_decay.py` to compare index-on-index coupling IC
with US-listed proxy ETF IC across matching rolling windows.

Key question: does the lead-lag signal transmit to tradable instruments?

Results:

| Cause → Target      | Index IC | Proxy | Proxy IC | Transmission | Verdict |
|----------------------|----------|-------|----------|--------------|---------|
| US → Australia       | +0.527   | EWA   | -0.011   | 2.1%         | dead    |
| Germany → Australia  | +0.381   | EWA   | -0.007   | 1.7%         | dead    |
| France → Australia   | +0.368   | EWA   | +0.007   | 1.9%         | dead    |
| US → Japan           | +0.345   | EWJ   | -0.078   | 22.7%        | dead    |
| US → Japan           | +0.345   | DXJ   | -0.053   | 15.4%        | dead    |
| France → Japan       | +0.317   | EWJ   | +0.003   | 1.1%         | dead    |
| France → Japan       | +0.317   | DXJ   | -0.033   | 10.5%        | dead    |
| US → UK              | +0.250   | EWU   | -0.016   | 6.3%         | dead    |
| Japan → UK           | -0.046   | EWU   | +0.002   | 5.3%         | dead    |
| Australia → UK       | -0.036   | EWU   | -0.024   | 67.2%        | weak    |
| Australia → Eurozone | -0.030   | FEZ   | -0.019   | 63.2%        | weak    |
| Australia → Eurozone | -0.030   | EZU   | -0.024   | 79.4%        | weak    |
| Japan → Eurozone     | -0.021   | FEZ   | -0.000   | 0.1%         | dead    |
| Japan → Eurozone     | -0.021   | EZU   | -0.001   | 4.6%         | dead    |

10 of 14 proxy tests: transmission <25%. The strongest index couplings collapse
entirely at the proxy ETF level.

Two survivors (Australia→UK via EWU, Australia→Eurozone via EZU) show 63-79%
transmission, but the underlying index IC is only -0.03 to -0.04. Even at 100%
transmission, expected return per event is ≈3-4 bps — below the 10 bps cost
floor.

Structural causes of proxy decay:

- NAV discount/premium noise
- Unhedged FX exposure (5-15 bps daily vol)
- US-hours repricing disconnected from foreign session dynamics
- Dividend/rebalancing tracking error
- Sign reversal: EWJ has negative IC when ^N225 is positive, meaning the proxy
  prices the opposite direction

**Conclusion: cross-market coupling is real and persistent at the index level,
but architecturally untradable via US-listed proxy ETFs at current cost
structure.**

## Detector Update

The coupling detector should use a current-regime rule:

```text
promote_candidate =
  clean_overnight_observation
  and recent_A_to_B_direction != none
  and recent_A_to_T_direction == recent_A_to_B_direction
  and signed relationship survives validation
  and expected net return clears costs
```

Historical bins such as 2019-2022 should calibrate what a regime looks like.
They should not promote a pair by themselves.

## Remaining Options

Option A — Foreign-listed execution:

- Trade index futures or local ETFs via IBKR international access
- Bypasses the proxy decay problem entirely
- Requires international margin account and FX management

Option B — Pivot the tradable expression:

- Options on proxy ETFs for leveraged payoff
- Pairs/spread trades between leading and lagging markets
- Intraday proxy reaction during US hours (not overnight holds)

Option C — Accept the research result:

- The pipeline worked as designed: coupling scan found signal, validation gates
  correctly blocked promotion, proxy diagnostic confirmed why
- A clean negative result, not a system failure

## Next Improvements

- Store actual foreign session close timestamps in UTC.
- Replace date-only prior/next foreign selection with timestamp-aware alignment.
- Add target gap metadata to each event.
- Reject or downweight observations where foreign and proxy target sessions are
  misaligned.
- Add multiple-testing correction across time bins before any promotion.
- Evaluate index futures as tradable instruments if pursuing Option A.
- Build intraday reaction model if pursuing Option B.
