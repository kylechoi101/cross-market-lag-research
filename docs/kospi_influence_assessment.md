# KOSPI Influence Assessment

Question: did the US index move at `t0` ever influence KOSPI at `t1`, positively or negatively?

Method: rolling HAC OLS regressions of `KOSPI t1 open-to-close return` on `US t0 close/open return`. A window counts as positive or negative only when `p <= 0.05` and beta/correlation have the same sign.

- Universe: `config/universe.korea-anchor.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Sample: 1993-01-29 to 2026-04-29 (8369 aligned event days)
- Rolling window: 504 trading days, step 21 trading days

## Bottom Line

- Basket full-sample direction: `negative` (beta=-0.064564, IC=-0.0534, p=0.003244)
- Positive rolling windows: 40 / 375
- Negative rolling windows: 189 / 375
- Longest positive streak: 37 windows (1995-11-27 to 2000-11-20)
- Longest negative streak: 60 windows (2000-07-25 to 2007-07-02)
- First positive window: `{"start": "1995-11-27", "end": "1997-11-20", "beta": 0.17305274969640427, "p_value": 0.012447372925255173, "ic": 0.15450938640650777}`
- Last positive window: `{"start": "2024-02-08", "end": "2026-02-11", "beta": 0.10361651429114735, "p_value": 0.03350875638882406, "ic": 0.09812889199157691}`
- First negative window: `{"start": "2000-07-25", "end": "2002-07-30", "beta": -0.11265816057765195, "p_value": 0.024915358567335993, "ic": -0.10461715066201326}`
- Last negative window: `{"start": "2022-07-08", "end": "2024-07-10", "beta": -0.07334466935405581, "p_value": 0.04746969099994943, "ic": -0.08310682646316575}`
- Latest rolling window: `{"start": "2024-04-10", "end": "2026-04-14", "beta": 0.06503420798382353, "p_value": 0.3315201398019375, "ic": 0.04901530819867549}`

## Directional Daily Signs

- Same-sign days: 3933 / 8335 (47.19%)
- Opposite-sign days: 4402 / 8335 (52.81%)

## By US Index

| Cause | Full Direction | Full Beta | Full IC | Full p | Positive Windows | Negative Windows | Longest Positive | Longest Negative |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| us_basket | negative | -0.064564 | -0.0534 | 0.003244 | 40 | 189 | 37 | 60 |
| QQQ | negative | -0.055742 | -0.0678 | 0.0005857 | 4 | 163 | 4 | 59 |
| SPY | negative | -0.069459 | -0.0540 | 0.003456 | 41 | 182 | 38 | 49 |
| DIA | negative | -0.101095 | -0.0741 | 0.0001676 | 22 | 168 | 16 | 60 |

## Notes

- A single day cannot prove influence, so the main counts are rolling statistical windows.
- The daily sign table is descriptive only; it does not imply causality.
- `t0` US return is daily close/open as a research proxy for the pre-close event move.