# Signed Coupling Candidate Scan

Question: which Asia index/proxy pairs showed positive or negative signed coupling events from US index moves at t0?

Method: rolling HAC OLS regressions on daily OHLCV. A rolling window counts as positive or negative only when p <= 0.05 and beta/correlation have the same sign.

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Rolling window: 504 trading days
- Step: 21 trading days
- Clean overnight filter: on
- Candidate analyses: 44

## Bottom Line

- Full-sample A-to-B and A-to-T direction agreements: 23
- Latest-window A-to-B and A-to-T direction agreements: 0
- India is included but flagged as alignment risk because same-day session timing needs stricter handling before promotion.

## Ranked Candidate Summary

| Rank | Market | Proxy | Cause | Sample | Foreign Full | Proxy Full | Foreign Events +/- | Proxy Events +/- | Latest Foreign | Latest Proxy | Full Agree | Latest Agree | Risk |
|---:|---|---|---|---:|---|---|---:|---:|---|---|---:|---:|---|
| 1 | ChinaHK | FXI | SPY | 4094 | negative (b=-0.1191, ic=-0.107, p=6.93e-05) | negative (b=-0.3734, ic=-0.172, p=3e-10) | 0/51 | 0/98 | none (2023-07-12 to 2026-03-23, p=0.168) | negative (2023-07-12 to 2026-03-23, p=0.0283) | True | False |  |
| 2 | Taiwan | EWT | SPY | 4810 | negative (b=-0.0877, ic=-0.084, p=0.00123) | negative (b=-0.2523, ic=-0.142, p=5.46e-09) | 55/85 | 0/94 | positive (2023-07-17 to 2026-04-28, p=1e-09) | negative (2023-07-17 to 2026-04-28, p=0.0141) | True | False |  |
| 3 | ChinaHK | FXI | DIA | 4094 | negative (b=-0.1335, ic=-0.113, p=2.2e-05) | negative (b=-0.3844, ic=-0.167, p=7.57e-10) | 0/48 | 0/91 | none (2023-07-12 to 2026-03-23, p=0.321) | negative (2023-07-12 to 2026-03-23, p=0.0498) | True | False |  |
| 4 | Taiwan | EWT | DIA | 4810 | negative (b=-0.0958, ic=-0.086, p=0.000722) | negative (b=-0.2628, ic=-0.140, p=1.45e-08) | 72/85 | 0/86 | positive (2023-07-17 to 2026-04-28, p=3.08e-07) | negative (2023-07-17 to 2026-04-28, p=0.0409) | True | False |  |
| 5 | ChinaHK | EWH | DIA | 5368 | negative (b=-0.0650, ic=-0.056, p=0.00916) | negative (b=-0.2230, ic=-0.128, p=2.88e-08) | 16/53 | 0/84 | none (2023-07-25 to 2026-04-07, p=0.311) | none (2023-07-25 to 2026-04-07, p=0.306) | True | False |  |
| 6 | Taiwan | EWT | us_basket | 4810 | negative (b=-0.0803, ic=-0.082, p=0.00111) | negative (b=-0.2079, ic=-0.125, p=3.58e-07) | 68/84 | 0/78 | positive (2023-07-17 to 2026-04-28, p=1.6e-09) | negative (2023-07-17 to 2026-04-28, p=0.0173) | True | False |  |
| 7 | ChinaHK | FXI | us_basket | 4094 | negative (b=-0.1072, ic=-0.097, p=0.000161) | negative (b=-0.3385, ic=-0.157, p=6.03e-09) | 0/51 | 0/77 | none (2023-07-12 to 2026-03-23, p=0.151) | negative (2023-07-12 to 2026-03-23, p=0.0258) | True | False |  |
| 8 | ChinaHK | FXI | QQQ | 4094 | negative (b=-0.0622, ic=-0.067, p=0.00464) | negative (b=-0.2221, ic=-0.122, p=2.97e-06) | 0/29 | 0/72 | none (2023-07-12 to 2026-03-23, p=0.112) | negative (2023-07-12 to 2026-03-23, p=0.0274) | True | False |  |
| 9 | Korea | EWY | SPY | 4851 | negative (b=-0.1937, ic=-0.170, p=5.8e-10) | negative (b=-0.2248, ic=-0.109, p=2.64e-05) | 0/161 | 0/68 | none (2023-07-31 to 2026-04-29, p=0.306) | negative (2023-07-31 to 2026-04-29, p=0.0243) | True | False |  |
| 10 | Taiwan | EWT | QQQ | 4810 | negative (b=-0.0491, ic=-0.067, p=0.0046) | negative (b=-0.1085, ic=-0.088, p=0.000319) | 64/83 | 0/67 | positive (2023-07-17 to 2026-04-28, p=5.18e-08) | negative (2023-07-17 to 2026-04-28, p=0.0254) | True | False |  |
| 11 | Korea | EWY | us_basket | 4851 | negative (b=-0.1752, ic=-0.165, p=3.65e-10) | negative (b=-0.1672, ic=-0.086, p=0.000684) | 0/157 | 0/66 | none (2023-07-31 to 2026-04-29, p=0.323) | negative (2023-07-31 to 2026-04-29, p=0.0267) | True | False |  |
| 12 | Korea | EWY | DIA | 4851 | negative (b=-0.2059, ic=-0.171, p=1.23e-09) | negative (b=-0.2481, ic=-0.113, p=1.11e-05) | 2/138 | 0/61 | none (2023-07-31 to 2026-04-29, p=0.309) | none (2023-07-31 to 2026-04-29, p=0.0568) | True | False |  |
| 13 | Korea | KORU | QQQ | 2429 | negative (b=-0.0815, ic=-0.098, p=0.00482) | negative (b=-0.3630, ic=-0.083, p=0.00254) | 0/74 | 0/34 | none (2023-07-05 to 2026-04-06, p=0.488) | negative (2023-07-05 to 2026-04-06, p=0.025) | True | False |  |
| 14 | Korea | KORU | SPY | 2429 | negative (b=-0.0988, ic=-0.092, p=0.012) | negative (b=-0.5193, ic=-0.092, p=0.00161) | 0/69 | 0/31 | none (2023-07-05 to 2026-04-06, p=0.348) | negative (2023-07-05 to 2026-04-06, p=0.0223) | True | False |  |
| 15 | Korea | KORU | us_basket | 2429 | negative (b=-0.0959, ic=-0.093, p=0.00876) | negative (b=-0.4772, ic=-0.088, p=0.0022) | 0/70 | 0/30 | none (2023-07-05 to 2026-04-06, p=0.363) | negative (2023-07-05 to 2026-04-06, p=0.0274) | True | False |  |
| 16 | ChinaHK | ASHR | DIA | 2362 | negative (b=-0.0857, ic=-0.068, p=0.0099) | negative (b=-0.1870, ic=-0.087, p=0.000317) | 0/22 | 0/25 | none (2023-07-31 to 2026-04-13, p=0.351) | none (2023-07-31 to 2026-04-13, p=0.766) | True | False |  |
| 17 | ChinaHK | ASHR | SPY | 2362 | negative (b=-0.0880, ic=-0.072, p=0.00369) | negative (b=-0.1702, ic=-0.083, p=0.000461) | 0/25 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.222) | none (2023-07-31 to 2026-04-13, p=0.58) | True | False |  |
| 18 | ChinaHK | ASHR | us_basket | 2362 | negative (b=-0.0834, ic=-0.071, p=0.00488) | negative (b=-0.1672, ic=-0.084, p=0.000467) | 0/24 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.199) | none (2023-07-31 to 2026-04-13, p=0.555) | True | False |  |
| 19 | ChinaHK | ASHR | QQQ | 2362 | negative (b=-0.0620, ic=-0.066, p=0.00799) | negative (b=-0.1197, ic=-0.075, p=0.00146) | 0/26 | 0/22 | none (2023-07-31 to 2026-04-13, p=0.16) | none (2023-07-31 to 2026-04-13, p=0.436) | True | False |  |
| 20 | Korea | KORU | DIA | 2429 | negative (b=-0.0830, ic=-0.074, p=0.0255) | negative (b=-0.4584, ic=-0.078, p=0.0102) | 2/49 | 0/17 | none (2023-07-05 to 2026-04-06, p=0.292) | none (2023-07-05 to 2026-04-06, p=0.0901) | True | False |  |
| 21 | Korea | FLKR | QQQ | 1555 | negative (b=-0.0810, ic=-0.096, p=0.0188) | negative (b=-0.1222, ic=-0.087, p=0.0106) | 0/33 | 0/15 | none (2023-07-27 to 2026-04-28, p=0.407) | negative (2023-07-27 to 2026-04-28, p=0.0337) | True | False |  |
| 22 | Korea | FLKR | us_basket | 1555 | negative (b=-0.0914, ic=-0.088, p=0.0352) | negative (b=-0.1519, ic=-0.087, p=0.0172) | 0/28 | 0/6 | none (2023-07-27 to 2026-04-28, p=0.342) | negative (2023-07-27 to 2026-04-28, p=0.0301) | True | False |  |
| 23 | Korea | FLKR | SPY | 1555 | negative (b=-0.0927, ic=-0.085, p=0.0473) | negative (b=-0.1609, ic=-0.088, p=0.0159) | 0/28 | 0/5 | none (2023-07-27 to 2026-04-28, p=0.323) | negative (2023-07-27 to 2026-04-28, p=0.0259) | True | False |  |
| 24 | Japan | EWJ | SPY | 5707 | positive (b=0.1905, ic=0.172, p=1.14e-08) | negative (b=-0.1611, ic=-0.115, p=3.6e-07) | 91/0 | 0/102 | positive (2023-07-31 to 2026-03-31, p=4.32e-05) | negative (2023-07-31 to 2026-03-31, p=0.0171) | False | False |  |
| 25 | Japan | EWJ | us_basket | 5707 | positive (b=0.1730, ic=0.166, p=6.9e-09) | negative (b=-0.1409, ic=-0.108, p=1.04e-06) | 89/0 | 0/97 | positive (2023-07-31 to 2026-03-31, p=0.000107) | negative (2023-07-31 to 2026-03-31, p=0.0274) | False | False |  |
| 26 | ChinaHK | EWH | SPY | 5720 | none (b=-0.0244, ic=-0.022, p=0.373) | negative (b=-0.2369, ic=-0.141, p=4.88e-07) | 36/55 | 0/93 | none (2023-08-02 to 2026-04-15, p=0.222) | none (2023-08-02 to 2026-04-15, p=0.0946) | False | False |  |
| 27 | Japan | EWJ | DIA | 5358 | positive (b=0.1742, ic=0.150, p=7.58e-06) | negative (b=-0.1763, ic=-0.120, p=1.22e-06) | 65/0 | 0/82 | positive (2023-08-23 to 2026-04-23, p=0.0025) | none (2023-08-23 to 2026-04-23, p=0.175) | False | False |  |
| 28 | ChinaHK | EWH | us_basket | 5720 | none (b=-0.0043, ic=-0.004, p=0.857) | negative (b=-0.2004, ic=-0.127, p=3.79e-06) | 40/53 | 0/81 | none (2023-08-02 to 2026-04-15, p=0.201) | none (2023-08-02 to 2026-04-15, p=0.0854) | False | False |  |
| 29 | ChinaHK | EWH | QQQ | 5152 | none (b=0.0026, ic=0.004, p=0.847) | negative (b=-0.0913, ic=-0.087, p=0.000127) | 17/28 | 0/74 | none (2023-08-03 to 2026-04-16, p=0.166) | negative (2023-08-03 to 2026-04-16, p=0.0286) | False | False |  |
| 30 | Japan | EWJ | QQQ | 5142 | positive (b=0.1058, ic=0.145, p=1.46e-07) | negative (b=-0.0757, ic=-0.084, p=8.74e-05) | 67/0 | 0/71 | positive (2023-07-26 to 2026-03-26, p=0.00123) | negative (2023-07-26 to 2026-03-26, p=0.0143) | False | False |  |
| 31 | Japan | DXJ | SPY | 3763 | positive (b=0.2434, ic=0.218, p=4.55e-07) | negative (b=-0.1175, ic=-0.083, p=0.0221) | 58/0 | 0/53 | positive (2023-08-22 to 2026-04-22, p=1.63e-05) | negative (2023-08-22 to 2026-04-22, p=0.0473) | False | False |  |
| 32 | India | EPI | SPY | 3390 | positive (b=0.1244, ic=0.110, p=0.000784) | negative (b=-0.2753, ic=-0.158, p=6.5e-08) | 15/0 | 0/52 | none (2023-07-20 to 2026-04-14, p=0.841) | none (2023-07-20 to 2026-04-14, p=0.242) | False | False | alignment |
| 33 | Japan | DXJ | QQQ | 3763 | positive (b=0.1885, ic=0.199, p=3.42e-08) | negative (b=-0.0939, ic=-0.078, p=0.01) | 59/0 | 0/48 | positive (2023-08-22 to 2026-04-22, p=0.000233) | none (2023-08-22 to 2026-04-22, p=0.0661) | False | False |  |
| 34 | India | EPI | QQQ | 3390 | positive (b=0.1116, ic=0.116, p=3.49e-05) | negative (b=-0.1606, ic=-0.109, p=0.000148) | 14/3 | 0/48 | none (2023-07-20 to 2026-04-14, p=0.516) | none (2023-07-20 to 2026-04-14, p=0.234) | False | False | alignment |
| 35 | India | INDA | SPY | 2650 | none (b=-0.0175, ic=-0.016, p=0.636) | negative (b=-0.1756, ic=-0.099, p=0.00175) | 0/0 | 0/48 | none (2023-07-31 to 2026-04-22, p=0.83) | none (2023-07-31 to 2026-04-22, p=0.207) | False | False | alignment |
| 36 | Japan | DXJ | us_basket | 3763 | positive (b=0.2407, ic=0.216, p=1.9e-07) | negative (b=-0.1090, ic=-0.077, p=0.0259) | 58/0 | 0/47 | positive (2023-08-22 to 2026-04-22, p=4.93e-05) | none (2023-08-22 to 2026-04-22, p=0.0643) | False | False |  |
| 37 | India | EPI | us_basket | 3390 | positive (b=0.1320, ic=0.117, p=0.000204) | negative (b=-0.2470, ic=-0.143, p=8.54e-07) | 15/0 | 0/45 | none (2023-07-20 to 2026-04-14, p=0.855) | none (2023-07-20 to 2026-04-14, p=0.233) | False | False | alignment |
| 38 | Korea | EWY | QQQ | 4851 | negative (b=-0.1063, ic=-0.135, p=3.05e-08) | none (b=-0.0604, ic=-0.042, p=0.0841) | 0/159 | 0/42 | none (2023-07-31 to 2026-04-29, p=0.405) | negative (2023-07-31 to 2026-04-29, p=0.0334) | False | False |  |
| 39 | India | INDA | DIA | 2650 | none (b=-0.0041, ic=-0.004, p=0.928) | negative (b=-0.1869, ic=-0.102, p=0.00721) | 0/0 | 0/39 | none (2023-07-31 to 2026-04-22, p=0.517) | none (2023-07-31 to 2026-04-22, p=0.295) | False | False | alignment |
| 40 | India | INDA | us_basket | 2650 | none (b=-0.0111, ic=-0.011, p=0.747) | negative (b=-0.1682, ic=-0.099, p=0.00311) | 0/0 | 0/38 | none (2023-07-31 to 2026-04-22, p=0.851) | none (2023-07-31 to 2026-04-22, p=0.203) | False | False | alignment |
| 41 | India | EPI | DIA | 3390 | positive (b=0.1343, ic=0.112, p=0.00126) | negative (b=-0.2790, ic=-0.152, p=1.98e-07) | 15/0 | 0/33 | none (2023-07-20 to 2026-04-14, p=0.618) | none (2023-07-20 to 2026-04-14, p=0.272) | False | False | alignment |
| 42 | India | INDA | QQQ | 2650 | none (b=-0.0087, ic=-0.010, p=0.687) | negative (b=-0.1174, ic=-0.086, p=0.00556) | 0/1 | 0/29 | none (2023-07-31 to 2026-04-22, p=0.448) | none (2023-07-31 to 2026-04-22, p=0.173) | False | False | alignment |
| 43 | Japan | DXJ | DIA | 3763 | positive (b=0.2501, ic=0.210, p=2.63e-06) | none (b=-0.0917, ic=-0.061, p=0.104) | 57/0 | 0/21 | positive (2023-08-22 to 2026-04-22, p=0.00272) | none (2023-08-22 to 2026-04-22, p=0.148) | False | False |  |
| 44 | Korea | FLKR | DIA | 1555 | none (b=-0.0747, ic=-0.066, p=0.0871) | none (b=-0.1390, ic=-0.073, p=0.0624) | 2/9 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.345) | none (2023-07-27 to 2026-04-28, p=0.0726) | False | False |  |

## By Market

### ChinaHK

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| FXI | SPY | 0 | 51 | 0 | 98 | 0 | 25 | 0 | 31 | none (2023-07-12 to 2026-03-23, p=0.168) | negative (2023-07-12 to 2026-03-23, p=0.0283) |
| FXI | DIA | 0 | 48 | 0 | 91 | 0 | 26 | 0 | 31 | none (2023-07-12 to 2026-03-23, p=0.321) | negative (2023-07-12 to 2026-03-23, p=0.0498) |
| EWH | DIA | 16 | 53 | 0 | 84 | 16 | 26 | 0 | 32 | none (2023-07-25 to 2026-04-07, p=0.311) | none (2023-07-25 to 2026-04-07, p=0.306) |
| FXI | us_basket | 0 | 51 | 0 | 77 | 0 | 25 | 0 | 31 | none (2023-07-12 to 2026-03-23, p=0.151) | negative (2023-07-12 to 2026-03-23, p=0.0258) |
| FXI | QQQ | 0 | 29 | 0 | 72 | 0 | 23 | 0 | 30 | none (2023-07-12 to 2026-03-23, p=0.112) | negative (2023-07-12 to 2026-03-23, p=0.0274) |
| ASHR | DIA | 0 | 22 | 0 | 25 | 0 | 18 | 0 | 24 | none (2023-07-31 to 2026-04-13, p=0.351) | none (2023-07-31 to 2026-04-13, p=0.766) |
| ASHR | SPY | 0 | 25 | 0 | 24 | 0 | 24 | 0 | 18 | none (2023-07-31 to 2026-04-13, p=0.222) | none (2023-07-31 to 2026-04-13, p=0.58) |
| ASHR | us_basket | 0 | 24 | 0 | 24 | 0 | 24 | 0 | 18 | none (2023-07-31 to 2026-04-13, p=0.199) | none (2023-07-31 to 2026-04-13, p=0.555) |
| ASHR | QQQ | 0 | 26 | 0 | 22 | 0 | 21 | 0 | 18 | none (2023-07-31 to 2026-04-13, p=0.16) | none (2023-07-31 to 2026-04-13, p=0.436) |
| EWH | SPY | 36 | 55 | 0 | 93 | 36 | 24 | 0 | 32 | none (2023-08-02 to 2026-04-15, p=0.222) | none (2023-08-02 to 2026-04-15, p=0.0946) |
| EWH | us_basket | 40 | 53 | 0 | 81 | 39 | 24 | 0 | 26 | none (2023-08-02 to 2026-04-15, p=0.201) | none (2023-08-02 to 2026-04-15, p=0.0854) |
| EWH | QQQ | 17 | 28 | 0 | 74 | 17 | 21 | 0 | 26 | none (2023-08-03 to 2026-04-16, p=0.166) | negative (2023-08-03 to 2026-04-16, p=0.0286) |

### India

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EPI | SPY | 15 | 0 | 0 | 52 | 15 | 0 | 0 | 29 | none (2023-07-20 to 2026-04-14, p=0.841) | none (2023-07-20 to 2026-04-14, p=0.242) |
| EPI | QQQ | 14 | 3 | 0 | 48 | 14 | 3 | 0 | 27 | none (2023-07-20 to 2026-04-14, p=0.516) | none (2023-07-20 to 2026-04-14, p=0.234) |
| INDA | SPY | 0 | 0 | 0 | 48 | 0 | 0 | 0 | 41 | none (2023-07-31 to 2026-04-22, p=0.83) | none (2023-07-31 to 2026-04-22, p=0.207) |
| EPI | us_basket | 15 | 0 | 0 | 45 | 15 | 0 | 0 | 28 | none (2023-07-20 to 2026-04-14, p=0.855) | none (2023-07-20 to 2026-04-14, p=0.233) |
| INDA | DIA | 0 | 0 | 0 | 39 | 0 | 0 | 0 | 35 | none (2023-07-31 to 2026-04-22, p=0.517) | none (2023-07-31 to 2026-04-22, p=0.295) |
| INDA | us_basket | 0 | 0 | 0 | 38 | 0 | 0 | 0 | 25 | none (2023-07-31 to 2026-04-22, p=0.851) | none (2023-07-31 to 2026-04-22, p=0.203) |
| EPI | DIA | 15 | 0 | 0 | 33 | 15 | 0 | 0 | 19 | none (2023-07-20 to 2026-04-14, p=0.618) | none (2023-07-20 to 2026-04-14, p=0.272) |
| INDA | QQQ | 0 | 1 | 0 | 29 | 0 | 1 | 0 | 24 | none (2023-07-31 to 2026-04-22, p=0.448) | none (2023-07-31 to 2026-04-22, p=0.173) |

### Japan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWJ | SPY | 91 | 0 | 0 | 102 | 31 | 0 | 0 | 48 | positive (2023-07-31 to 2026-03-31, p=4.32e-05) | negative (2023-07-31 to 2026-03-31, p=0.0171) |
| EWJ | us_basket | 89 | 0 | 0 | 97 | 31 | 0 | 0 | 46 | positive (2023-07-31 to 2026-03-31, p=0.000107) | negative (2023-07-31 to 2026-03-31, p=0.0274) |
| EWJ | DIA | 65 | 0 | 0 | 82 | 32 | 0 | 0 | 46 | positive (2023-08-23 to 2026-04-23, p=0.0025) | none (2023-08-23 to 2026-04-23, p=0.175) |
| EWJ | QQQ | 67 | 0 | 0 | 71 | 31 | 0 | 0 | 20 | positive (2023-07-26 to 2026-03-26, p=0.00123) | negative (2023-07-26 to 2026-03-26, p=0.0143) |
| DXJ | SPY | 58 | 0 | 0 | 53 | 32 | 0 | 0 | 20 | positive (2023-08-22 to 2026-04-22, p=1.63e-05) | negative (2023-08-22 to 2026-04-22, p=0.0473) |
| DXJ | QQQ | 59 | 0 | 0 | 48 | 32 | 0 | 0 | 22 | positive (2023-08-22 to 2026-04-22, p=0.000233) | none (2023-08-22 to 2026-04-22, p=0.0661) |
| DXJ | us_basket | 58 | 0 | 0 | 47 | 32 | 0 | 0 | 19 | positive (2023-08-22 to 2026-04-22, p=4.93e-05) | none (2023-08-22 to 2026-04-22, p=0.0643) |
| DXJ | DIA | 57 | 0 | 0 | 21 | 32 | 0 | 0 | 18 | positive (2023-08-22 to 2026-04-22, p=0.00272) | none (2023-08-22 to 2026-04-22, p=0.148) |

### Korea

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWY | SPY | 0 | 161 | 0 | 68 | 0 | 42 | 0 | 30 | none (2023-07-31 to 2026-04-29, p=0.306) | negative (2023-07-31 to 2026-04-29, p=0.0243) |
| EWY | us_basket | 0 | 157 | 0 | 66 | 0 | 42 | 0 | 36 | none (2023-07-31 to 2026-04-29, p=0.323) | negative (2023-07-31 to 2026-04-29, p=0.0267) |
| EWY | DIA | 2 | 138 | 0 | 61 | 2 | 42 | 0 | 26 | none (2023-07-31 to 2026-04-29, p=0.309) | none (2023-07-31 to 2026-04-29, p=0.0568) |
| KORU | QQQ | 0 | 74 | 0 | 34 | 0 | 37 | 0 | 29 | none (2023-07-05 to 2026-04-06, p=0.488) | negative (2023-07-05 to 2026-04-06, p=0.025) |
| KORU | SPY | 0 | 69 | 0 | 31 | 0 | 36 | 0 | 29 | none (2023-07-05 to 2026-04-06, p=0.348) | negative (2023-07-05 to 2026-04-06, p=0.0223) |
| KORU | us_basket | 0 | 70 | 0 | 30 | 0 | 36 | 0 | 29 | none (2023-07-05 to 2026-04-06, p=0.363) | negative (2023-07-05 to 2026-04-06, p=0.0274) |
| KORU | DIA | 2 | 49 | 0 | 17 | 2 | 24 | 0 | 17 | none (2023-07-05 to 2026-04-06, p=0.292) | none (2023-07-05 to 2026-04-06, p=0.0901) |
| FLKR | QQQ | 0 | 33 | 0 | 15 | 0 | 20 | 0 | 13 | none (2023-07-27 to 2026-04-28, p=0.407) | negative (2023-07-27 to 2026-04-28, p=0.0337) |
| FLKR | us_basket | 0 | 28 | 0 | 6 | 0 | 20 | 0 | 4 | none (2023-07-27 to 2026-04-28, p=0.342) | negative (2023-07-27 to 2026-04-28, p=0.0301) |
| FLKR | SPY | 0 | 28 | 0 | 5 | 0 | 20 | 0 | 3 | none (2023-07-27 to 2026-04-28, p=0.323) | negative (2023-07-27 to 2026-04-28, p=0.0259) |
| EWY | QQQ | 0 | 159 | 0 | 42 | 0 | 42 | 0 | 34 | none (2023-07-31 to 2026-04-29, p=0.405) | negative (2023-07-31 to 2026-04-29, p=0.0334) |
| FLKR | DIA | 2 | 9 | 0 | 0 | 2 | 8 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.345) | none (2023-07-27 to 2026-04-28, p=0.0726) |

### Taiwan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWT | SPY | 55 | 85 | 0 | 94 | 36 | 45 | 0 | 40 | positive (2023-07-17 to 2026-04-28, p=1e-09) | negative (2023-07-17 to 2026-04-28, p=0.0141) |
| EWT | DIA | 72 | 85 | 0 | 86 | 72 | 44 | 0 | 36 | positive (2023-07-17 to 2026-04-28, p=3.08e-07) | negative (2023-07-17 to 2026-04-28, p=0.0409) |
| EWT | us_basket | 68 | 84 | 0 | 78 | 37 | 44 | 0 | 35 | positive (2023-07-17 to 2026-04-28, p=1.6e-09) | negative (2023-07-17 to 2026-04-28, p=0.0173) |
| EWT | QQQ | 64 | 83 | 0 | 67 | 32 | 44 | 0 | 28 | positive (2023-07-17 to 2026-04-28, p=5.18e-08) | negative (2023-07-17 to 2026-04-28, p=0.0254) |

## Notes

- `Foreign` means US cause at t0 versus the foreign index next-session open-to-close return.
- `Proxy` means US cause at t0 versus the tradable ETF next-session close-to-close return.
- This is research evidence only. It does not promote any pair to live trading.
- Daily US close/open is the research proxy for the pre-close event move.