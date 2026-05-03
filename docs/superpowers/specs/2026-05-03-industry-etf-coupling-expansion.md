# Industry ETF Coupling Expansion

## Summary

Expand the A-side coupling search from broad US index ETFs to curated US-listed
industry ETFs. The goal is to test whether industry-specific US moves at `t0`
lead Asia foreign indices and their tradable US proxy ETFs on the next clean
overnight session.

## Candidate A Universe

Use a curated, liquid-enough starting universe:

- Semiconductors: `SMH`, `SOXX`
- Autos/mobility: `CARZ`, `DRIV`
- Food, beverage, agriculture: `PBJ`, `FTXG`, `MOO`
- Software, cloud, cybersecurity: `IGV`, `SKYY`, `HACK`
- Biotech and medical devices: `IBB`, `XBI`, `IHI`
- Energy, oil services, clean energy: `XLE`, `OIH`, `TAN`, `ICLN`
- Materials, mining, copper, rare earths: `XME`, `PICK`, `COPX`, `REMX`
- Industrials, aerospace, transport: `XLI`, `ITA`, `XAR`, `IYT`
- Financials and banks: `XLF`, `KRE`, `KBE`
- Consumer, retail, staples: `XLY`, `XLP`, `XRT`

Store this list in `config/us_industry_causes.toml`.

## Method

Reuse the existing signed and time-binned scan logic:

- cause return: industry ETF daily close/open
- foreign target: next clean overnight foreign index open/close
- proxy target: next clean overnight proxy ETF close/close
- clean overnight filter remains on by default
- direction remains signed: positive, negative, or none

The scan must require same-direction agreement between:

- `A -> B`, industry ETF to foreign index
- `A -> T`, industry ETF to tradable proxy ETF

## Outputs

- `docs/industry_coupling_candidates.md`
- `docs/industry_time_binned_coupling_report.md`

The existing broad-index reports remain intact.

## Implementation

- Add a small TOML loader for industry cause groups.
- Extend `scan_signed_couplings.py` with `--cause-symbols`.
- Extend `scan_time_binned_couplings.py` with `--cause-symbols`.
- Refresh missing daily yfinance data for industry ETFs before report generation.

## Non-Goals

- Do not promote any pair automatically.
- Do not change the live 15:50 intraday runner.
- Do not add every possible thematic ETF; start curated and keep the multiple
  testing burden visible.
