# Signed Coupling Candidate Scan

Question: which Asia index/proxy pairs showed positive or negative signed coupling events from US index moves at t0?

Method: rolling HAC OLS regressions on daily OHLCV. A rolling window counts as positive or negative only when p <= 0.05 and beta/correlation have the same sign.

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Rolling window: 504 trading days
- Step: 21 trading days
- Candidate analyses: 44

## Bottom Line

- Full-sample A-to-B and A-to-T direction agreements: 13
- Latest-window A-to-B and A-to-T direction agreements: 0
- India is included but flagged as alignment risk because same-day session timing needs stricter handling before promotion.

## Ranked Candidate Summary

| Rank | Market | Proxy | Cause | Sample | Foreign Full | Proxy Full | Foreign Events +/- | Proxy Events +/- | Latest Foreign | Latest Proxy | Full Agree | Latest Agree | Risk |
|---:|---|---|---|---:|---|---|---:|---:|---|---|---:|---:|---|
| 1 | ChinaHK | FXI | SPY | 5423 | negative (b=-0.0811, ic=-0.070, p=0.00535) | negative (b=-0.2840, ic=-0.127, p=1.79e-07) | 0/46 | 0/98 | none (2024-04-18 to 2026-04-22, p=0.895) | none (2024-04-18 to 2026-04-22, p=0.429) | True | False |  |
| 2 | ChinaHK | FXI | DIA | 5423 | negative (b=-0.0942, ic=-0.077, p=0.00193) | negative (b=-0.3067, ic=-0.129, p=9.57e-08) | 0/47 | 0/95 | none (2024-04-18 to 2026-04-22, p=0.982) | none (2024-04-18 to 2026-04-22, p=0.445) | True | False |  |
| 3 | ChinaHK | FXI | us_basket | 5423 | negative (b=-0.0732, ic=-0.064, p=0.00819) | negative (b=-0.2588, ic=-0.117, p=1.04e-06) | 0/28 | 0/95 | none (2024-04-18 to 2026-04-22, p=0.828) | none (2024-04-18 to 2026-04-22, p=0.396) | True | False |  |
| 4 | Korea | EWY | SPY | 6529 | negative (b=-0.1350, ic=-0.116, p=1.19e-07) | negative (b=-0.1477, ic=-0.069, p=0.00122) | 3/184 | 0/77 | none (2024-03-28 to 2026-04-01, p=0.311) | negative (2024-03-28 to 2026-04-01, p=0.00166) | True | False |  |
| 5 | Korea | EWY | us_basket | 6529 | negative (b=-0.1252, ic=-0.114, p=7.45e-08) | negative (b=-0.1006, ic=-0.050, p=0.017) | 3/189 | 0/63 | none (2024-03-28 to 2026-04-01, p=0.313) | negative (2024-03-28 to 2026-04-01, p=0.00301) | True | False |  |
| 6 | Korea | EWY | DIA | 6529 | negative (b=-0.1471, ic=-0.119, p=1.08e-07) | negative (b=-0.1719, ic=-0.076, p=0.000443) | 4/167 | 0/63 | none (2024-03-28 to 2026-04-01, p=0.225) | negative (2024-03-28 to 2026-04-01, p=0.0447) | True | False |  |
| 7 | Korea | KORU | SPY | 3284 | negative (b=-0.0899, ic=-0.083, p=0.00481) | negative (b=-0.4664, ic=-0.082, p=0.00112) | 3/82 | 0/44 | none (2024-04-15 to 2026-04-17, p=0.297) | negative (2024-04-15 to 2026-04-17, p=0.00688) | True | False |  |
| 8 | Korea | KORU | QQQ | 3284 | negative (b=-0.0769, ic=-0.091, p=0.00116) | negative (b=-0.3144, ic=-0.071, p=0.00321) | 0/87 | 0/41 | none (2024-04-15 to 2026-04-17, p=0.41) | negative (2024-04-15 to 2026-04-17, p=0.00781) | True | False |  |
| 9 | Korea | KORU | us_basket | 3284 | negative (b=-0.0900, ic=-0.086, p=0.00284) | negative (b=-0.4278, ic=-0.078, p=0.002) | 3/82 | 0/38 | none (2024-04-15 to 2026-04-17, p=0.306) | negative (2024-04-15 to 2026-04-17, p=0.01) | True | False |  |
| 10 | Korea | KORU | DIA | 3284 | negative (b=-0.0807, ic=-0.071, p=0.0115) | negative (b=-0.4346, ic=-0.073, p=0.00641) | 6/62 | 0/18 | none (2024-04-15 to 2026-04-17, p=0.258) | none (2024-04-15 to 2026-04-17, p=0.0593) | True | False |  |
| 11 | Korea | FLKR | SPY | 2101 | negative (b=-0.0833, ic=-0.076, p=0.0273) | negative (b=-0.1452, ic=-0.078, p=0.0146) | 3/33 | 0/4 | none (2024-04-24 to 2026-04-28, p=0.323) | negative (2024-04-24 to 2026-04-28, p=0.00424) | True | False |  |
| 12 | Korea | FLKR | QQQ | 2101 | negative (b=-0.0775, ic=-0.091, p=0.0059) | negative (b=-0.1060, ic=-0.074, p=0.0152) | 0/47 | 0/3 | none (2024-04-24 to 2026-04-28, p=0.406) | negative (2024-04-24 to 2026-04-28, p=0.00723) | True | False |  |
| 13 | Korea | FLKR | us_basket | 2101 | negative (b=-0.0860, ic=-0.082, p=0.0161) | negative (b=-0.1361, ic=-0.076, p=0.0191) | 3/37 | 0/2 | none (2024-04-24 to 2026-04-28, p=0.336) | negative (2024-04-24 to 2026-04-28, p=0.00694) | True | False |  |
| 14 | ChinaHK | EWH | DIA | 7113 | none (b=-0.0271, ic=-0.022, p=0.256) | negative (b=-0.1788, ic=-0.100, p=1.24e-06) | 30/47 | 0/85 | none (2024-04-04 to 2026-04-08, p=0.98) | none (2024-04-04 to 2026-04-08, p=0.768) | False | False |  |
| 15 | ChinaHK | FXI | QQQ | 5423 | none (b=-0.0411, ic=-0.043, p=0.0527) | negative (b=-0.1639, ic=-0.088, p=0.000112) | 0/16 | 0/81 | none (2024-04-18 to 2026-04-22, p=0.661) | none (2024-04-18 to 2026-04-22, p=0.362) | False | False |  |
| 16 | ChinaHK | EWH | SPY | 7578 | none (b=0.0065, ic=0.005, p=0.793) | negative (b=-0.1820, ic=-0.105, p=7.25e-06) | 53/44 | 0/74 | none (2024-04-01 to 2026-04-02, p=0.892) | none (2024-04-01 to 2026-04-02, p=0.299) | False | False |  |
| 17 | ChinaHK | EWH | us_basket | 7578 | none (b=0.0202, ic=0.018, p=0.352) | negative (b=-0.1515, ic=-0.093, p=4.39e-05) | 59/25 | 0/73 | none (2024-04-01 to 2026-04-02, p=0.831) | none (2024-04-01 to 2026-04-02, p=0.272) | False | False |  |
| 18 | Taiwan | EWT | SPY | 6500 | none (b=-0.0368, ic=-0.034, p=0.102) | negative (b=-0.1694, ic=-0.092, p=8.37e-06) | 76/85 | 0/71 | positive (2024-04-10 to 2026-04-14, p=1.05e-10) | none (2024-04-10 to 2026-04-14, p=0.102) | False | False |  |
| 19 | Taiwan | EWT | us_basket | 6500 | none (b=-0.0369, ic=-0.037, p=0.0781) | negative (b=-0.1350, ic=-0.078, p=0.000156) | 83/90 | 0/64 | positive (2024-04-10 to 2026-04-14, p=1.34e-10) | none (2024-04-10 to 2026-04-14, p=0.111) | False | False |  |
| 20 | ChinaHK | EWH | QQQ | 6827 | none (b=0.0127, ic=0.017, p=0.319) | negative (b=-0.0694, ic=-0.064, p=0.000924) | 27/14 | 0/63 | none (2024-04-23 to 2026-04-27, p=0.661) | none (2024-04-23 to 2026-04-27, p=0.087) | False | False |  |
| 21 | India | EPI | us_basket | 4573 | positive (b=0.1450, ic=0.122, p=3.22e-06) | negative (b=-0.1937, ic=-0.107, p=3.63e-05) | 23/1 | 0/62 | none (2024-04-03 to 2026-04-07, p=0.407) | negative (2024-04-03 to 2026-04-07, p=0.0387) | False | False | alignment |
| 22 | India | EPI | SPY | 4573 | positive (b=0.1371, ic=0.114, p=1.76e-05) | negative (b=-0.2203, ic=-0.120, p=3.01e-06) | 23/1 | 0/61 | none (2024-04-03 to 2026-04-07, p=0.404) | negative (2024-04-03 to 2026-04-07, p=0.0394) | False | False | alignment |
| 23 | Taiwan | EWT | QQQ | 6500 | none (b=-0.0254, ic=-0.034, p=0.0988) | negative (b=-0.0635, ic=-0.049, p=0.0161) | 85/92 | 0/56 | positive (2024-04-10 to 2026-04-14, p=2.63e-09) | none (2024-04-10 to 2026-04-14, p=0.0909) | False | False |  |
| 24 | Japan | DXJ | us_basket | 4999 | positive (b=0.2384, ic=0.207, p=1.01e-09) | none (b=-0.0770, ic=-0.052, p=0.0722) | 90/0 | 0/56 | positive (2024-04-25 to 2026-04-29, p=6.19e-07) | negative (2024-04-25 to 2026-04-29, p=0.0378) | False | False |  |
| 25 | Japan | DXJ | SPY | 4999 | positive (b=0.2433, ic=0.210, p=1.76e-09) | none (b=-0.0849, ic=-0.057, p=0.0551) | 100/0 | 0/54 | positive (2024-04-25 to 2026-04-29, p=1.16e-07) | negative (2024-04-25 to 2026-04-29, p=0.026) | False | False |  |
| 26 | India | EPI | DIA | 4573 | positive (b=0.1506, ic=0.118, p=5.61e-05) | negative (b=-0.2260, ic=-0.116, p=1.66e-05) | 22/1 | 0/54 | none (2024-04-03 to 2026-04-07, p=0.179) | none (2024-04-03 to 2026-04-07, p=0.221) | False | False | alignment |
| 27 | Taiwan | EWT | DIA | 6500 | none (b=-0.0417, ic=-0.037, p=0.0769) | negative (b=-0.1806, ic=-0.093, p=1.01e-05) | 83/84 | 0/53 | positive (2024-04-10 to 2026-04-14, p=3.5e-09) | none (2024-04-10 to 2026-04-14, p=0.208) | False | False |  |
| 28 | Japan | EWJ | SPY | 7579 | positive (b=0.2112, ic=0.181, p=2.03e-14) | negative (b=-0.1163, ic=-0.081, p=4.63e-05) | 165/0 | 0/53 | positive (2024-04-01 to 2026-04-02, p=2.44e-07) | negative (2024-04-01 to 2026-04-02, p=0.0174) | False | False |  |
| 29 | Korea | EWY | QQQ | 6529 | negative (b=-0.0783, ic=-0.097, p=1.68e-06) | none (b=-0.0210, ic=-0.014, p=0.486) | 0/165 | 1/52 | none (2024-03-28 to 2026-04-01, p=0.447) | negative (2024-03-28 to 2026-04-01, p=0.00157) | False | False |  |
| 30 | Japan | EWJ | DIA | 7114 | positive (b=0.1924, ic=0.158, p=1.37e-09) | negative (b=-0.1387, ic=-0.092, p=1.98e-05) | 115/0 | 0/52 | positive (2024-04-04 to 2026-04-08, p=9.19e-05) | none (2024-04-04 to 2026-04-08, p=0.231) | False | False |  |
| 31 | Japan | DXJ | QQQ | 4999 | positive (b=0.1855, ic=0.191, p=3.1e-10) | negative (b=-0.0640, ic=-0.051, p=0.0471) | 82/0 | 0/50 | positive (2024-04-25 to 2026-04-29, p=6.09e-06) | negative (2024-04-25 to 2026-04-29, p=0.0292) | False | False |  |
| 32 | Japan | EWJ | us_basket | 7579 | positive (b=0.1932, ic=0.177, p=6.35e-15) | negative (b=-0.1003, ic=-0.075, p=0.000121) | 152/0 | 0/48 | positive (2024-04-01 to 2026-04-02, p=1.03e-06) | negative (2024-04-01 to 2026-04-02, p=0.0276) | False | False |  |
| 33 | Japan | EWJ | QQQ | 6828 | positive (b=0.1230, ic=0.160, p=3.86e-13) | negative (b=-0.0528, ic=-0.057, p=0.00281) | 116/0 | 0/48 | positive (2024-04-23 to 2026-04-27, p=4.39e-06) | negative (2024-04-23 to 2026-04-27, p=0.00824) | False | False |  |
| 34 | India | INDA | SPY | 3579 | none (b=0.0007, ic=0.001, p=0.982) | negative (b=-0.1402, ic=-0.081, p=0.0117) | 0/0 | 0/44 | none (2024-04-12 to 2026-04-16, p=0.355) | negative (2024-04-12 to 2026-04-16, p=0.0409) | False | False | alignment |
| 35 | India | INDA | us_basket | 3579 | none (b=0.0053, ic=0.005, p=0.862) | negative (b=-0.1335, ic=-0.080, p=0.018) | 1/0 | 0/42 | none (2024-04-12 to 2026-04-16, p=0.354) | negative (2024-04-12 to 2026-04-16, p=0.0431) | False | False | alignment |
| 36 | India | EPI | QQQ | 4573 | positive (b=0.1209, ic=0.119, p=1.97e-07) | negative (b=-0.1196, ic=-0.078, p=0.0017) | 31/2 | 0/34 | none (2024-04-03 to 2026-04-07, p=0.733) | negative (2024-04-03 to 2026-04-07, p=0.0112) | False | False | alignment |
| 37 | India | INDA | DIA | 3579 | none (b=0.0082, ic=0.007, p=0.835) | negative (b=-0.1558, ic=-0.085, p=0.0236) | 0/0 | 0/33 | none (2024-04-12 to 2026-04-16, p=0.164) | none (2024-04-12 to 2026-04-16, p=0.22) | False | False | alignment |
| 38 | Japan | DXJ | DIA | 4999 | positive (b=0.2480, ic=0.201, p=1.86e-08) | none (b=-0.0665, ic=-0.042, p=0.178) | 82/0 | 0/31 | positive (2024-04-25 to 2026-04-29, p=0.000136) | none (2024-04-25 to 2026-04-29, p=0.131) | False | False |  |
| 39 | ChinaHK | ASHR | QQQ | 3137 | none (b=-0.0371, ic=-0.039, p=0.0762) | none (b=-0.0671, ic=-0.040, p=0.0743) | 0/11 | 0/29 | none (2024-04-15 to 2026-04-17, p=0.68) | none (2024-04-15 to 2026-04-17, p=0.985) | False | False |  |
| 40 | ChinaHK | ASHR | us_basket | 3137 | none (b=-0.0488, ic=-0.042, p=0.0698) | negative (b=-0.1059, ic=-0.051, p=0.0286) | 0/15 | 0/28 | none (2024-04-15 to 2026-04-17, p=0.839) | none (2024-04-15 to 2026-04-17, p=0.903) | False | False |  |
| 41 | ChinaHK | ASHR | SPY | 3137 | none (b=-0.0502, ic=-0.041, p=0.0733) | negative (b=-0.1069, ic=-0.050, p=0.0281) | 0/18 | 0/27 | none (2024-04-15 to 2026-04-17, p=0.905) | none (2024-04-15 to 2026-04-17, p=0.891) | False | False |  |
| 42 | ChinaHK | ASHR | DIA | 3137 | none (b=-0.0505, ic=-0.040, p=0.0911) | negative (b=-0.1371, ic=-0.061, p=0.0113) | 0/19 | 0/24 | none (2024-04-15 to 2026-04-17, p=0.981) | none (2024-04-15 to 2026-04-17, p=0.826) | False | False |  |
| 43 | India | INDA | QQQ | 3579 | none (b=0.0054, ic=0.006, p=0.79) | negative (b=-0.0905, ic=-0.067, p=0.0288) | 11/0 | 0/21 | none (2024-04-12 to 2026-04-16, p=0.646) | negative (2024-04-12 to 2026-04-16, p=0.0153) | False | False | alignment |
| 44 | Korea | FLKR | DIA | 2101 | none (b=-0.0728, ic=-0.063, p=0.0539) | none (b=-0.1315, ic=-0.068, p=0.0546) | 6/17 | 0/1 | none (2024-04-24 to 2026-04-28, p=0.331) | negative (2024-04-24 to 2026-04-28, p=0.0375) | False | False |  |

## By Market

### ChinaHK

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| FXI | SPY | 0 | 46 | 0 | 98 | 0 | 23 | 0 | 40 | none (2024-04-18 to 2026-04-22, p=0.895) | none (2024-04-18 to 2026-04-22, p=0.429) |
| FXI | DIA | 0 | 47 | 0 | 95 | 0 | 24 | 0 | 35 | none (2024-04-18 to 2026-04-22, p=0.982) | none (2024-04-18 to 2026-04-22, p=0.445) |
| FXI | us_basket | 0 | 28 | 0 | 95 | 0 | 10 | 0 | 35 | none (2024-04-18 to 2026-04-22, p=0.828) | none (2024-04-18 to 2026-04-22, p=0.396) |
| EWH | DIA | 30 | 47 | 0 | 85 | 30 | 24 | 0 | 37 | none (2024-04-04 to 2026-04-08, p=0.98) | none (2024-04-04 to 2026-04-08, p=0.768) |
| FXI | QQQ | 0 | 16 | 0 | 81 | 0 | 6 | 0 | 28 | none (2024-04-18 to 2026-04-22, p=0.661) | none (2024-04-18 to 2026-04-22, p=0.362) |
| EWH | SPY | 53 | 44 | 0 | 74 | 47 | 23 | 0 | 36 | none (2024-04-01 to 2026-04-02, p=0.892) | none (2024-04-01 to 2026-04-02, p=0.299) |
| EWH | us_basket | 59 | 25 | 0 | 73 | 53 | 16 | 0 | 36 | none (2024-04-01 to 2026-04-02, p=0.831) | none (2024-04-01 to 2026-04-02, p=0.272) |
| EWH | QQQ | 27 | 14 | 0 | 63 | 27 | 5 | 0 | 25 | none (2024-04-23 to 2026-04-27, p=0.661) | none (2024-04-23 to 2026-04-27, p=0.087) |
| ASHR | QQQ | 0 | 11 | 0 | 29 | 0 | 5 | 0 | 21 | none (2024-04-15 to 2026-04-17, p=0.68) | none (2024-04-15 to 2026-04-17, p=0.985) |
| ASHR | us_basket | 0 | 15 | 0 | 28 | 0 | 8 | 0 | 24 | none (2024-04-15 to 2026-04-17, p=0.839) | none (2024-04-15 to 2026-04-17, p=0.903) |
| ASHR | SPY | 0 | 18 | 0 | 27 | 0 | 15 | 0 | 24 | none (2024-04-15 to 2026-04-17, p=0.905) | none (2024-04-15 to 2026-04-17, p=0.891) |
| ASHR | DIA | 0 | 19 | 0 | 24 | 0 | 15 | 0 | 24 | none (2024-04-15 to 2026-04-17, p=0.981) | none (2024-04-15 to 2026-04-17, p=0.826) |

### India

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EPI | us_basket | 23 | 1 | 0 | 62 | 22 | 1 | 0 | 16 | none (2024-04-03 to 2026-04-07, p=0.407) | negative (2024-04-03 to 2026-04-07, p=0.0387) |
| EPI | SPY | 23 | 1 | 0 | 61 | 22 | 1 | 0 | 30 | none (2024-04-03 to 2026-04-07, p=0.404) | negative (2024-04-03 to 2026-04-07, p=0.0394) |
| EPI | DIA | 22 | 1 | 0 | 54 | 22 | 1 | 0 | 30 | none (2024-04-03 to 2026-04-07, p=0.179) | none (2024-04-03 to 2026-04-07, p=0.221) |
| INDA | SPY | 0 | 0 | 0 | 44 | 0 | 0 | 0 | 31 | none (2024-04-12 to 2026-04-16, p=0.355) | negative (2024-04-12 to 2026-04-16, p=0.0409) |
| INDA | us_basket | 1 | 0 | 0 | 42 | 1 | 0 | 0 | 29 | none (2024-04-12 to 2026-04-16, p=0.354) | negative (2024-04-12 to 2026-04-16, p=0.0431) |
| EPI | QQQ | 31 | 2 | 0 | 34 | 22 | 1 | 0 | 12 | none (2024-04-03 to 2026-04-07, p=0.733) | negative (2024-04-03 to 2026-04-07, p=0.0112) |
| INDA | DIA | 0 | 0 | 0 | 33 | 0 | 0 | 0 | 31 | none (2024-04-12 to 2026-04-16, p=0.164) | none (2024-04-12 to 2026-04-16, p=0.22) |
| INDA | QQQ | 11 | 0 | 0 | 21 | 4 | 0 | 0 | 13 | none (2024-04-12 to 2026-04-16, p=0.646) | negative (2024-04-12 to 2026-04-16, p=0.0153) |

### Japan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| DXJ | us_basket | 90 | 0 | 0 | 56 | 50 | 0 | 0 | 28 | positive (2024-04-25 to 2026-04-29, p=6.19e-07) | negative (2024-04-25 to 2026-04-29, p=0.0378) |
| DXJ | SPY | 100 | 0 | 0 | 54 | 50 | 0 | 0 | 24 | positive (2024-04-25 to 2026-04-29, p=1.16e-07) | negative (2024-04-25 to 2026-04-29, p=0.026) |
| EWJ | SPY | 165 | 0 | 0 | 53 | 53 | 0 | 0 | 24 | positive (2024-04-01 to 2026-04-02, p=2.44e-07) | negative (2024-04-01 to 2026-04-02, p=0.0174) |
| EWJ | DIA | 115 | 0 | 0 | 52 | 36 | 0 | 0 | 19 | positive (2024-04-04 to 2026-04-08, p=9.19e-05) | none (2024-04-04 to 2026-04-08, p=0.231) |
| DXJ | QQQ | 82 | 0 | 0 | 50 | 45 | 0 | 0 | 26 | positive (2024-04-25 to 2026-04-29, p=6.09e-06) | negative (2024-04-25 to 2026-04-29, p=0.0292) |
| EWJ | us_basket | 152 | 0 | 0 | 48 | 51 | 0 | 0 | 19 | positive (2024-04-01 to 2026-04-02, p=1.03e-06) | negative (2024-04-01 to 2026-04-02, p=0.0276) |
| EWJ | QQQ | 116 | 0 | 0 | 48 | 45 | 0 | 0 | 20 | positive (2024-04-23 to 2026-04-27, p=4.39e-06) | negative (2024-04-23 to 2026-04-27, p=0.00824) |
| DXJ | DIA | 82 | 0 | 0 | 31 | 33 | 0 | 0 | 23 | positive (2024-04-25 to 2026-04-29, p=0.000136) | none (2024-04-25 to 2026-04-29, p=0.131) |

### Korea

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWY | SPY | 3 | 184 | 0 | 77 | 3 | 49 | 0 | 24 | none (2024-03-28 to 2026-04-01, p=0.311) | negative (2024-03-28 to 2026-04-01, p=0.00166) |
| EWY | us_basket | 3 | 189 | 0 | 63 | 3 | 60 | 0 | 16 | none (2024-03-28 to 2026-04-01, p=0.313) | negative (2024-03-28 to 2026-04-01, p=0.00301) |
| EWY | DIA | 4 | 167 | 0 | 63 | 3 | 60 | 0 | 24 | none (2024-03-28 to 2026-04-01, p=0.225) | negative (2024-03-28 to 2026-04-01, p=0.0447) |
| KORU | SPY | 3 | 82 | 0 | 44 | 3 | 49 | 0 | 22 | none (2024-04-15 to 2026-04-17, p=0.297) | negative (2024-04-15 to 2026-04-17, p=0.00688) |
| KORU | QQQ | 0 | 87 | 0 | 41 | 0 | 41 | 0 | 22 | none (2024-04-15 to 2026-04-17, p=0.41) | negative (2024-04-15 to 2026-04-17, p=0.00781) |
| KORU | us_basket | 3 | 82 | 0 | 38 | 3 | 47 | 0 | 14 | none (2024-04-15 to 2026-04-17, p=0.306) | negative (2024-04-15 to 2026-04-17, p=0.01) |
| KORU | DIA | 6 | 62 | 0 | 18 | 6 | 29 | 0 | 10 | none (2024-04-15 to 2026-04-17, p=0.258) | none (2024-04-15 to 2026-04-17, p=0.0593) |
| FLKR | SPY | 3 | 33 | 0 | 4 | 3 | 27 | 0 | 4 | none (2024-04-24 to 2026-04-28, p=0.323) | negative (2024-04-24 to 2026-04-28, p=0.00424) |
| FLKR | QQQ | 0 | 47 | 0 | 3 | 0 | 27 | 0 | 2 | none (2024-04-24 to 2026-04-28, p=0.406) | negative (2024-04-24 to 2026-04-28, p=0.00723) |
| FLKR | us_basket | 3 | 37 | 0 | 2 | 3 | 27 | 0 | 2 | none (2024-04-24 to 2026-04-28, p=0.336) | negative (2024-04-24 to 2026-04-28, p=0.00694) |
| EWY | QQQ | 0 | 165 | 1 | 52 | 0 | 58 | 1 | 19 | none (2024-03-28 to 2026-04-01, p=0.447) | negative (2024-03-28 to 2026-04-01, p=0.00157) |
| FLKR | DIA | 6 | 17 | 0 | 1 | 4 | 17 | 0 | 1 | none (2024-04-24 to 2026-04-28, p=0.331) | negative (2024-04-24 to 2026-04-28, p=0.0375) |

### Taiwan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWT | SPY | 76 | 85 | 0 | 71 | 49 | 41 | 0 | 29 | positive (2024-04-10 to 2026-04-14, p=1.05e-10) | none (2024-04-10 to 2026-04-14, p=0.102) |
| EWT | us_basket | 83 | 90 | 0 | 64 | 50 | 41 | 0 | 28 | positive (2024-04-10 to 2026-04-14, p=1.34e-10) | none (2024-04-10 to 2026-04-14, p=0.111) |
| EWT | QQQ | 85 | 92 | 0 | 56 | 49 | 41 | 0 | 22 | positive (2024-04-10 to 2026-04-14, p=2.63e-09) | none (2024-04-10 to 2026-04-14, p=0.0909) |
| EWT | DIA | 83 | 84 | 0 | 53 | 50 | 41 | 0 | 27 | positive (2024-04-10 to 2026-04-14, p=3.5e-09) | none (2024-04-10 to 2026-04-14, p=0.208) |

## Notes

- `Foreign` means US cause at t0 versus the foreign index next-session open-to-close return.
- `Proxy` means US cause at t0 versus the tradable ETF next-session close-to-close return.
- This is research evidence only. It does not promote any pair to live trading.
- Daily US close/open is the research proxy for the pre-close event move.