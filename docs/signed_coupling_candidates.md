# Signed Coupling Candidate Scan

Question: which Asia index/proxy pairs showed positive or negative signed coupling events from US index moves at t0?

Method: rolling HAC OLS regressions on daily OHLCV. A rolling window counts as positive or negative only when p <= 0.05 and beta/correlation have the same sign.

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Rolling window: 504 trading days
- Step: 21 trading days
- Clean overnight filter: on
- Cause symbols: broad US index causes
- Candidate analyses: 44

## Bottom Line

- Full-sample A-to-B and A-to-T direction agreements: 6
- Latest-window A-to-B and A-to-T direction agreements: 0
- India is included but flagged as alignment risk because same-day session timing needs stricter handling before promotion.

## Ranked Candidate Summary

| Rank | Market | Proxy | Cause | Sample | Foreign Full | Proxy Full | Foreign Events +/- | Proxy Events +/- | Latest Foreign | Latest Proxy | Full Agree | Latest Agree | Risk |
|---:|---|---|---|---:|---|---|---:|---:|---|---|---:|---:|---|
| 1 | ChinaHK | FXI | us_basket | 4094 | negative (b=-0.1072, ic=-0.097, p=0.000161) | negative (b=-0.1835, ic=-0.114, p=1e-05) | 0/51 | 0/55 | none (2023-07-12 to 2026-03-23, p=0.151) | none (2023-07-12 to 2026-03-23, p=0.285) | True | False |  |
| 2 | ChinaHK | EWH | SPY | 5720 | negative (b=-0.2952, ic=-0.067, p=3.47e-05) | negative (b=-0.2274, ic=-0.043, p=0.0169) | 0/69 | 9/43 | none (2023-08-02 to 2026-04-15, p=0.54) | none (2023-08-02 to 2026-04-15, p=0.341) | True | False |  |
| 3 | ChinaHK | FXI | SPY | 4094 | negative (b=-0.4035, ic=-0.059, p=0.0273) | negative (b=-0.7035, ic=-0.071, p=0.0147) | 0/37 | 3/43 | none (2023-07-12 to 2026-03-23, p=0.546) | none (2023-07-12 to 2026-03-23, p=0.574) | True | False |  |
| 4 | Taiwan | EWT | us_basket | 4810 | negative (b=-0.0803, ic=-0.082, p=0.00111) | negative (b=-0.1098, ic=-0.080, p=0.000408) | 68/84 | 0/31 | positive (2023-07-17 to 2026-04-28, p=1.6e-09) | none (2023-07-17 to 2026-04-28, p=0.812) | True | False |  |
| 5 | ChinaHK | FXI | QQQ | 4094 | positive (b=0.1414, ic=0.049, p=0.0309) | positive (b=0.2098, ic=0.050, p=0.0323) | 34/7 | 28/1 | none (2023-07-12 to 2026-03-23, p=0.188) | none (2023-07-12 to 2026-03-23, p=0.451) | True | False |  |
| 6 | ChinaHK | ASHR | us_basket | 2362 | negative (b=-0.0834, ic=-0.071, p=0.00488) | negative (b=-0.0862, ic=-0.051, p=0.0417) | 0/24 | 0/18 | none (2023-07-31 to 2026-04-13, p=0.199) | none (2023-07-31 to 2026-04-13, p=0.751) | True | False |  |
| 7 | Japan | EWJ | us_basket | 5707 | positive (b=0.1730, ic=0.166, p=6.9e-09) | negative (b=-0.0743, ic=-0.070, p=0.00311) | 89/0 | 0/61 | positive (2023-07-31 to 2026-03-31, p=0.000107) | none (2023-07-31 to 2026-03-31, p=0.354) | False | False |  |
| 8 | Japan | DXJ | us_basket | 3763 | positive (b=0.2407, ic=0.216, p=1.9e-07) | none (b=-0.0674, ic=-0.056, p=0.111) | 58/0 | 0/42 | positive (2023-08-22 to 2026-04-22, p=4.93e-05) | none (2023-08-22 to 2026-04-22, p=0.361) | False | False |  |
| 9 | Korea | EWY | us_basket | 4851 | negative (b=-0.1752, ic=-0.165, p=3.65e-10) | none (b=-0.0656, ic=-0.041, p=0.112) | 0/157 | 0/37 | none (2023-07-31 to 2026-04-29, p=0.323) | none (2023-07-31 to 2026-04-29, p=0.317) | False | False |  |
| 10 | ChinaHK | EWH | us_basket | 5720 | none (b=-0.0043, ic=-0.004, p=0.857) | negative (b=-0.0590, ic=-0.046, p=0.0275) | 40/53 | 1/35 | none (2023-08-02 to 2026-04-15, p=0.201) | none (2023-08-02 to 2026-04-15, p=0.377) | False | False |  |
| 11 | ChinaHK | EWH | QQQ | 5152 | positive (b=0.1277, ic=0.075, p=8.22e-06) | none (b=0.0747, ic=0.037, p=0.0532) | 54/4 | 20/15 | none (2023-08-03 to 2026-04-16, p=0.278) | negative (2023-08-03 to 2026-04-16, p=0.0291) | False | False |  |
| 12 | India | EPI | us_basket | 3390 | positive (b=0.1320, ic=0.117, p=0.000204) | negative (b=-0.1592, ic=-0.114, p=0.00117) | 15/0 | 0/32 | none (2023-07-20 to 2026-04-14, p=0.855) | none (2023-07-20 to 2026-04-14, p=0.762) | False | False | alignment |
| 13 | Korea | EWY | QQQ | 4851 | none (b=-0.0660, ic=-0.034, p=0.13) | positive (b=0.1765, ic=0.060, p=0.00949) | 8/56 | 24/0 | none (2023-07-31 to 2026-04-29, p=0.886) | none (2023-07-31 to 2026-04-29, p=0.697) | False | False |  |
| 14 | India | INDA | SPY | 2650 | none (b=-0.2416, ic=-0.034, p=0.177) | none (b=-0.3006, ic=-0.031, p=0.43) | 0/2 | 0/22 | none (2023-07-31 to 2026-04-22, p=0.879) | none (2023-07-31 to 2026-04-22, p=0.851) | False | False | alignment |
| 15 | ChinaHK | EWH | DIA | 5368 | negative (b=-0.1552, ic=-0.058, p=0.000692) | none (b=-0.0685, ic=-0.021, p=0.224) | 3/48 | 14/7 | none (2023-07-25 to 2026-04-07, p=0.275) | none (2023-07-25 to 2026-04-07, p=0.0514) | False | False |  |
| 16 | Japan | DXJ | DIA | 3763 | negative (b=-0.2369, ic=-0.063, p=0.0245) | positive (b=0.2232, ic=0.056, p=0.0121) | 0/23 | 17/0 | negative (2023-08-22 to 2026-04-22, p=0.0166) | none (2023-08-22 to 2026-04-22, p=0.126) | False | False |  |
| 17 | Japan | EWJ | SPY | 5707 | none (b=-0.0973, ic=-0.022, p=0.257) | none (b=0.0202, ic=0.005, p=0.819) | 0/11 | 7/10 | none (2023-07-31 to 2026-03-31, p=0.951) | none (2023-07-31 to 2026-03-31, p=0.697) | False | False |  |
| 18 | India | INDA | us_basket | 2650 | none (b=-0.0111, ic=-0.011, p=0.747) | none (b=-0.0675, ic=-0.048, p=0.16) | 0/0 | 0/17 | none (2023-07-31 to 2026-04-22, p=0.851) | none (2023-07-31 to 2026-04-22, p=0.569) | False | False | alignment |
| 19 | Korea | KORU | us_basket | 2429 | negative (b=-0.0959, ic=-0.093, p=0.00876) | none (b=-0.1827, ic=-0.039, p=0.135) | 0/70 | 0/16 | none (2023-07-05 to 2026-04-06, p=0.363) | none (2023-07-05 to 2026-04-06, p=0.446) | False | False |  |
| 20 | India | INDA | QQQ | 2650 | none (b=-0.0132, ic=-0.005, p=0.844) | none (b=0.0382, ic=0.012, p=0.644) | 11/1 | 14/0 | none (2023-07-31 to 2026-04-22, p=0.114) | none (2023-07-31 to 2026-04-22, p=0.961) | False | False | alignment |
| 21 | Taiwan | EWT | SPY | 4810 | none (b=0.0650, ic=0.015, p=0.512) | none (b=-0.1398, ic=-0.024, p=0.318) | 16/58 | 0/13 | none (2023-07-17 to 2026-04-28, p=0.725) | none (2023-07-17 to 2026-04-28, p=0.653) | False | False |  |
| 22 | Korea | EWY | SPY | 4851 | none (b=0.0984, ic=0.022, p=0.352) | negative (b=-0.3870, ic=-0.057, p=0.0218) | 40/15 | 10/2 | none (2023-07-31 to 2026-04-29, p=0.979) | none (2023-07-31 to 2026-04-29, p=0.841) | False | False |  |
| 23 | Japan | DXJ | SPY | 3763 | none (b=0.0401, ic=0.006, p=0.86) | none (b=-0.1973, ic=-0.026, p=0.432) | 0/6 | 4/7 | none (2023-08-22 to 2026-04-22, p=0.875) | none (2023-08-22 to 2026-04-22, p=0.933) | False | False |  |
| 24 | Japan | DXJ | QQQ | 3763 | none (b=0.1429, ic=0.048, p=0.113) | none (b=-0.1059, ic=-0.033, p=0.22) | 23/0 | 0/10 | positive (2023-08-22 to 2026-04-22, p=0.014) | none (2023-08-22 to 2026-04-22, p=0.118) | False | False |  |
| 25 | Japan | EWJ | DIA | 5358 | negative (b=-0.1852, ic=-0.070, p=0.000416) | none (b=0.0501, ic=0.018, p=0.323) | 0/46 | 8/0 | negative (2023-08-23 to 2026-04-23, p=0.0165) | none (2023-08-23 to 2026-04-23, p=0.114) | False | False |  |
| 26 | Korea | KORU | SPY | 2429 | none (b=0.2126, ic=0.029, p=0.372) | none (b=-1.5884, ic=-0.048, p=0.243) | 8/0 | 8/0 | none (2023-07-05 to 2026-04-06, p=0.999) | none (2023-07-05 to 2026-04-06, p=0.859) | False | False |  |
| 27 | Japan | EWJ | QQQ | 5142 | positive (b=0.1046, ic=0.060, p=0.00435) | none (b=-0.0272, ic=-0.016, p=0.452) | 26/0 | 0/6 | positive (2023-07-26 to 2026-03-26, p=0.025) | none (2023-07-26 to 2026-03-26, p=0.0719) | False | False |  |
| 28 | Korea | FLKR | DIA | 1555 | none (b=0.2112, ic=0.073, p=0.0552) | none (b=0.1656, ic=0.040, p=0.133) | 13/0 | 6/0 | none (2023-07-27 to 2026-04-28, p=0.818) | none (2023-07-27 to 2026-04-28, p=0.612) | False | False |  |
| 29 | Korea | EWY | DIA | 4851 | none (b=0.1034, ic=0.036, p=0.117) | negative (b=-0.2269, ic=-0.052, p=0.0251) | 45/0 | 3/2 | none (2023-07-31 to 2026-04-29, p=0.885) | none (2023-07-31 to 2026-04-29, p=0.736) | False | False |  |
| 30 | Taiwan | EWT | QQQ | 4810 | none (b=-0.0312, ic=-0.017, p=0.427) | none (b=0.0714, ic=0.028, p=0.213) | 51/23 | 1/2 | positive (2023-07-17 to 2026-04-28, p=0.00213) | none (2023-07-17 to 2026-04-28, p=0.842) | False | False |  |
| 31 | India | EPI | QQQ | 3390 | none (b=0.1591, ic=0.053, p=0.0959) | none (b=0.1237, ic=0.033, p=0.261) | 14/2 | 1/2 | none (2023-07-20 to 2026-04-14, p=0.192) | none (2023-07-20 to 2026-04-14, p=0.971) | False | False | alignment |
| 32 | ChinaHK | ASHR | QQQ | 2362 | none (b=-0.0697, ic=-0.025, p=0.274) | none (b=0.0323, ic=0.008, p=0.723) | 0/5 | 0/3 | none (2023-07-31 to 2026-04-13, p=0.259) | none (2023-07-31 to 2026-04-13, p=0.524) | False | False |  |
| 33 | Taiwan | EWT | DIA | 4810 | none (b=0.0407, ic=0.015, p=0.468) | none (b=-0.0966, ic=-0.026, p=0.237) | 23/45 | 2/0 | negative (2023-07-17 to 2026-04-28, p=0.00725) | none (2023-07-17 to 2026-04-28, p=0.927) | False | False |  |
| 34 | India | EPI | DIA | 3390 | none (b=-0.1475, ic=-0.040, p=0.16) | none (b=0.0048, ic=0.001, p=0.968) | 1/18 | 1/1 | none (2023-07-20 to 2026-04-14, p=0.191) | none (2023-07-20 to 2026-04-14, p=0.914) | False | False | alignment |
| 35 | Korea | KORU | DIA | 2429 | positive (b=0.2006, ic=0.069, p=0.0365) | none (b=0.3289, ic=0.025, p=0.278) | 14/0 | 2/0 | none (2023-07-05 to 2026-04-06, p=0.909) | none (2023-07-05 to 2026-04-06, p=0.412) | False | False |  |
| 36 | ChinaHK | ASHR | DIA | 2362 | none (b=0.0825, ic=0.025, p=0.293) | none (b=-0.0182, ic=-0.004, p=0.852) | 3/0 | 2/0 | none (2023-07-31 to 2026-04-13, p=0.337) | none (2023-07-31 to 2026-04-13, p=0.615) | False | False |  |
| 37 | India | EPI | SPY | 3390 | none (b=-0.3702, ic=-0.051, p=0.176) | none (b=-0.7458, ic=-0.082, p=0.0568) | 0/2 | 0/2 | none (2023-07-20 to 2026-04-14, p=0.936) | none (2023-07-20 to 2026-04-14, p=0.775) | False | False | alignment |
| 38 | ChinaHK | FXI | DIA | 4094 | none (b=-0.1092, ic=-0.030, p=0.221) | none (b=-0.1315, ic=-0.025, p=0.29) | 3/21 | 0/1 | none (2023-07-12 to 2026-03-23, p=0.249) | none (2023-07-12 to 2026-03-23, p=0.546) | False | False |  |
| 39 | India | INDA | DIA | 2650 | none (b=0.0582, ic=0.020, p=0.477) | none (b=-0.0047, ic=-0.001, p=0.959) | 0/7 | 0/1 | none (2023-07-31 to 2026-04-22, p=0.11) | none (2023-07-31 to 2026-04-22, p=0.998) | False | False | alignment |
| 40 | Korea | FLKR | us_basket | 1555 | negative (b=-0.0914, ic=-0.088, p=0.0352) | none (b=-0.0779, ic=-0.052, p=0.115) | 0/28 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.342) | none (2023-07-27 to 2026-04-28, p=0.325) | False | False |  |
| 41 | Korea | KORU | QQQ | 2429 | negative (b=-0.1680, ic=-0.068, p=0.0224) | none (b=-0.0569, ic=-0.005, p=0.849) | 0/23 | 0/0 | none (2023-07-05 to 2026-04-06, p=0.906) | none (2023-07-05 to 2026-04-06, p=0.44) | False | False |  |
| 42 | Korea | FLKR | QQQ | 1555 | negative (b=-0.1931, ic=-0.077, p=0.028) | none (b=-0.1169, ic=-0.032, p=0.246) | 0/15 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.824) | none (2023-07-27 to 2026-04-28, p=0.603) | False | False |  |
| 43 | ChinaHK | ASHR | SPY | 2362 | none (b=0.0913, ic=0.011, p=0.646) | none (b=-0.1731, ic=-0.014, p=0.624) | 0/6 | 0/0 | none (2023-07-31 to 2026-04-13, p=0.519) | none (2023-07-31 to 2026-04-13, p=0.653) | False | False |  |
| 44 | Korea | FLKR | SPY | 1555 | none (b=0.3797, ic=0.045, p=0.288) | none (b=-0.0910, ic=-0.008, p=0.861) | 0/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.956) | none (2023-07-27 to 2026-04-28, p=0.953) | False | False |  |

## By Market

### ChinaHK

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| FXI | us_basket | 0 | 51 | 0 | 55 | 0 | 25 | 0 | 29 | none (2023-07-12 to 2026-03-23, p=0.151) | none (2023-07-12 to 2026-03-23, p=0.285) |
| EWH | SPY | 0 | 69 | 9 | 43 | 0 | 30 | 5 | 25 | none (2023-08-02 to 2026-04-15, p=0.54) | none (2023-08-02 to 2026-04-15, p=0.341) |
| FXI | SPY | 0 | 37 | 3 | 43 | 0 | 24 | 3 | 26 | none (2023-07-12 to 2026-03-23, p=0.546) | none (2023-07-12 to 2026-03-23, p=0.574) |
| FXI | QQQ | 34 | 7 | 28 | 1 | 30 | 6 | 23 | 1 | none (2023-07-12 to 2026-03-23, p=0.188) | none (2023-07-12 to 2026-03-23, p=0.451) |
| ASHR | us_basket | 0 | 24 | 0 | 18 | 0 | 24 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.199) | none (2023-07-31 to 2026-04-13, p=0.751) |
| EWH | us_basket | 40 | 53 | 1 | 35 | 39 | 24 | 1 | 26 | none (2023-08-02 to 2026-04-15, p=0.201) | none (2023-08-02 to 2026-04-15, p=0.377) |
| EWH | QQQ | 54 | 4 | 20 | 15 | 30 | 2 | 6 | 15 | none (2023-08-03 to 2026-04-16, p=0.278) | negative (2023-08-03 to 2026-04-16, p=0.0291) |
| EWH | DIA | 3 | 48 | 14 | 7 | 3 | 27 | 14 | 4 | none (2023-07-25 to 2026-04-07, p=0.275) | none (2023-07-25 to 2026-04-07, p=0.0514) |
| ASHR | QQQ | 0 | 5 | 0 | 3 | 0 | 3 | 0 | 3 | none (2023-07-31 to 2026-04-13, p=0.259) | none (2023-07-31 to 2026-04-13, p=0.524) |
| ASHR | DIA | 3 | 0 | 2 | 0 | 3 | 0 | 2 | 0 | none (2023-07-31 to 2026-04-13, p=0.337) | none (2023-07-31 to 2026-04-13, p=0.615) |
| FXI | DIA | 3 | 21 | 0 | 1 | 3 | 19 | 0 | 1 | none (2023-07-12 to 2026-03-23, p=0.249) | none (2023-07-12 to 2026-03-23, p=0.546) |
| ASHR | SPY | 0 | 6 | 0 | 0 | 0 | 4 | 0 | 0 | none (2023-07-31 to 2026-04-13, p=0.519) | none (2023-07-31 to 2026-04-13, p=0.653) |

### India

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EPI | us_basket | 15 | 0 | 0 | 32 | 15 | 0 | 0 | 16 | none (2023-07-20 to 2026-04-14, p=0.855) | none (2023-07-20 to 2026-04-14, p=0.762) |
| INDA | SPY | 0 | 2 | 0 | 22 | 0 | 1 | 0 | 17 | none (2023-07-31 to 2026-04-22, p=0.879) | none (2023-07-31 to 2026-04-22, p=0.851) |
| INDA | us_basket | 0 | 0 | 0 | 17 | 0 | 0 | 0 | 13 | none (2023-07-31 to 2026-04-22, p=0.851) | none (2023-07-31 to 2026-04-22, p=0.569) |
| INDA | QQQ | 11 | 1 | 14 | 0 | 7 | 1 | 11 | 0 | none (2023-07-31 to 2026-04-22, p=0.114) | none (2023-07-31 to 2026-04-22, p=0.961) |
| EPI | QQQ | 14 | 2 | 1 | 2 | 13 | 2 | 1 | 1 | none (2023-07-20 to 2026-04-14, p=0.192) | none (2023-07-20 to 2026-04-14, p=0.971) |
| EPI | DIA | 1 | 18 | 1 | 1 | 1 | 7 | 1 | 1 | none (2023-07-20 to 2026-04-14, p=0.191) | none (2023-07-20 to 2026-04-14, p=0.914) |
| EPI | SPY | 0 | 2 | 0 | 2 | 0 | 1 | 0 | 2 | none (2023-07-20 to 2026-04-14, p=0.936) | none (2023-07-20 to 2026-04-14, p=0.775) |
| INDA | DIA | 0 | 7 | 0 | 1 | 0 | 7 | 0 | 1 | none (2023-07-31 to 2026-04-22, p=0.11) | none (2023-07-31 to 2026-04-22, p=0.998) |

### Japan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWJ | us_basket | 89 | 0 | 0 | 61 | 31 | 0 | 0 | 18 | positive (2023-07-31 to 2026-03-31, p=0.000107) | none (2023-07-31 to 2026-03-31, p=0.354) |
| DXJ | us_basket | 58 | 0 | 0 | 42 | 32 | 0 | 0 | 20 | positive (2023-08-22 to 2026-04-22, p=4.93e-05) | none (2023-08-22 to 2026-04-22, p=0.361) |
| DXJ | DIA | 0 | 23 | 17 | 0 | 0 | 11 | 9 | 0 | negative (2023-08-22 to 2026-04-22, p=0.0166) | none (2023-08-22 to 2026-04-22, p=0.126) |
| EWJ | SPY | 0 | 11 | 7 | 10 | 0 | 7 | 6 | 9 | none (2023-07-31 to 2026-03-31, p=0.951) | none (2023-07-31 to 2026-03-31, p=0.697) |
| DXJ | SPY | 0 | 6 | 4 | 7 | 0 | 4 | 3 | 3 | none (2023-08-22 to 2026-04-22, p=0.875) | none (2023-08-22 to 2026-04-22, p=0.933) |
| DXJ | QQQ | 23 | 0 | 0 | 10 | 11 | 0 | 0 | 5 | positive (2023-08-22 to 2026-04-22, p=0.014) | none (2023-08-22 to 2026-04-22, p=0.118) |
| EWJ | DIA | 0 | 46 | 8 | 0 | 0 | 20 | 3 | 0 | negative (2023-08-23 to 2026-04-23, p=0.0165) | none (2023-08-23 to 2026-04-23, p=0.114) |
| EWJ | QQQ | 26 | 0 | 0 | 6 | 10 | 0 | 0 | 6 | positive (2023-07-26 to 2026-03-26, p=0.025) | none (2023-07-26 to 2026-03-26, p=0.0719) |

### Korea

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWY | us_basket | 0 | 157 | 0 | 37 | 0 | 42 | 0 | 19 | none (2023-07-31 to 2026-04-29, p=0.323) | none (2023-07-31 to 2026-04-29, p=0.317) |
| EWY | QQQ | 8 | 56 | 24 | 0 | 5 | 29 | 23 | 0 | none (2023-07-31 to 2026-04-29, p=0.886) | none (2023-07-31 to 2026-04-29, p=0.697) |
| KORU | us_basket | 0 | 70 | 0 | 16 | 0 | 36 | 0 | 16 | none (2023-07-05 to 2026-04-06, p=0.363) | none (2023-07-05 to 2026-04-06, p=0.446) |
| EWY | SPY | 40 | 15 | 10 | 2 | 21 | 12 | 10 | 2 | none (2023-07-31 to 2026-04-29, p=0.979) | none (2023-07-31 to 2026-04-29, p=0.841) |
| KORU | SPY | 8 | 0 | 8 | 0 | 6 | 0 | 2 | 0 | none (2023-07-05 to 2026-04-06, p=0.999) | none (2023-07-05 to 2026-04-06, p=0.859) |
| FLKR | DIA | 13 | 0 | 6 | 0 | 9 | 0 | 4 | 0 | none (2023-07-27 to 2026-04-28, p=0.818) | none (2023-07-27 to 2026-04-28, p=0.612) |
| EWY | DIA | 45 | 0 | 3 | 2 | 27 | 0 | 3 | 2 | none (2023-07-31 to 2026-04-29, p=0.885) | none (2023-07-31 to 2026-04-29, p=0.736) |
| KORU | DIA | 14 | 0 | 2 | 0 | 13 | 0 | 2 | 0 | none (2023-07-05 to 2026-04-06, p=0.909) | none (2023-07-05 to 2026-04-06, p=0.412) |
| FLKR | us_basket | 0 | 28 | 0 | 0 | 0 | 20 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.342) | none (2023-07-27 to 2026-04-28, p=0.325) |
| KORU | QQQ | 0 | 23 | 0 | 0 | 0 | 13 | 0 | 0 | none (2023-07-05 to 2026-04-06, p=0.906) | none (2023-07-05 to 2026-04-06, p=0.44) |
| FLKR | QQQ | 0 | 15 | 0 | 0 | 0 | 12 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.824) | none (2023-07-27 to 2026-04-28, p=0.603) |
| FLKR | SPY | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.956) | none (2023-07-27 to 2026-04-28, p=0.953) |

### Taiwan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWT | us_basket | 68 | 84 | 0 | 31 | 37 | 44 | 0 | 26 | positive (2023-07-17 to 2026-04-28, p=1.6e-09) | none (2023-07-17 to 2026-04-28, p=0.812) |
| EWT | SPY | 16 | 58 | 0 | 13 | 12 | 26 | 0 | 5 | none (2023-07-17 to 2026-04-28, p=0.725) | none (2023-07-17 to 2026-04-28, p=0.653) |
| EWT | QQQ | 51 | 23 | 1 | 2 | 24 | 13 | 1 | 1 | positive (2023-07-17 to 2026-04-28, p=0.00213) | none (2023-07-17 to 2026-04-28, p=0.842) |
| EWT | DIA | 23 | 45 | 2 | 0 | 15 | 25 | 2 | 0 | negative (2023-07-17 to 2026-04-28, p=0.00725) | none (2023-07-17 to 2026-04-28, p=0.927) |

## Notes

- `Foreign` means US cause at t0 versus the foreign index next-session open-to-close return.
- `Proxy` means US cause at t0 versus the tradable ETF next-session close-to-close return.
- This is research evidence only. It does not promote any pair to live trading.
- Daily US close/open is the research proxy for the pre-close event move.