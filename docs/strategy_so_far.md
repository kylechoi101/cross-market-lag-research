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

## Next Improvements

- Store actual foreign session close timestamps in UTC.
- Replace date-only prior/next foreign selection with timestamp-aware alignment.
- Add target gap metadata to each event.
- Reject or downweight observations where foreign and proxy target sessions are
  misaligned.
- Add multiple-testing correction across time bins before any promotion.
