# Signed Coupling Candidate Scan

Question: which Asia index/proxy pairs showed positive or negative signed coupling events from US index moves at t0?

Method: rolling HAC OLS regressions on daily OHLCV. A rolling window counts as positive or negative only when p <= 0.05 and beta/correlation have the same sign.

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Rolling window: 504 trading days
- Step: 21 trading days
- Clean overnight filter: on
- Cause symbols: `config/us_industry_causes.toml`
- Candidate analyses: 341

## Bottom Line

- Full-sample A-to-B and A-to-T direction agreements: 55
- Latest-window A-to-B and A-to-T direction agreements: 0
- India is included but flagged as alignment risk because same-day session timing needs stricter handling before promotion.

## Ranked Candidate Summary

| Rank | Market | Proxy | Cause | Sample | Foreign Full | Proxy Full | Foreign Events +/- | Proxy Events +/- | Latest Foreign | Latest Proxy | Full Agree | Latest Agree | Risk |
|---:|---|---|---|---:|---|---|---:|---:|---|---|---:|---:|---|
| 1 | ChinaHK | FXI | XLF | 4094 | negative (b=-0.0561, ic=-0.081, p=0.00572) | negative (b=-0.2057, ic=-0.152, p=2.39e-07) | 0/46 | 0/82 | none (2023-07-12 to 2026-03-23, p=0.853) | none (2023-07-12 to 2026-03-23, p=0.323) | True | False |  |
| 2 | Taiwan | EWT | XLF | 4810 | negative (b=-0.0630, ic=-0.091, p=0.000197) | negative (b=-0.1420, ic=-0.121, p=1.51e-06) | 47/90 | 0/81 | positive (2023-07-17 to 2026-04-28, p=0.00137) | none (2023-07-17 to 2026-04-28, p=0.14) | True | False |  |
| 3 | Taiwan | EWT | IHI | 3713 | negative (b=-0.0464, ic=-0.055, p=0.0494) | negative (b=-0.1893, ic=-0.128, p=1.17e-05) | 41/48 | 0/80 | positive (2023-06-08 to 2026-03-30, p=0.0196) | negative (2023-06-08 to 2026-03-30, p=0.0422) | True | False |  |
| 4 | Taiwan | EWT | XLI | 4810 | negative (b=-0.0671, ic=-0.073, p=0.0017) | negative (b=-0.1925, ic=-0.123, p=4.1e-08) | 69/81 | 0/75 | positive (2023-07-17 to 2026-04-28, p=1.34e-09) | none (2023-07-17 to 2026-04-28, p=0.149) | True | False |  |
| 5 | ChinaHK | FXI | IHI | 3792 | negative (b=-0.0595, ic=-0.059, p=0.0151) | negative (b=-0.2190, ic=-0.111, p=0.00011) | 0/41 | 0/75 | none (2023-07-26 to 2026-04-08, p=0.0536) | negative (2023-07-26 to 2026-04-08, p=0.00609) | True | False |  |
| 6 | ChinaHK | EWH | XLF | 5191 | negative (b=-0.0356, ic=-0.050, p=0.0386) | negative (b=-0.1228, ic=-0.117, p=8.51e-07) | 9/48 | 0/72 | none (2023-08-09 to 2026-04-22, p=0.73) | none (2023-08-09 to 2026-04-22, p=0.949) | True | False |  |
| 7 | ChinaHK | FXI | IYT | 4094 | negative (b=-0.0568, ic=-0.071, p=0.00293) | negative (b=-0.1679, ic=-0.107, p=6.46e-06) | 0/45 | 0/70 | none (2023-07-12 to 2026-03-23, p=0.229) | negative (2023-07-12 to 2026-03-23, p=0.0328) | True | False |  |
| 8 | ChinaHK | EWH | IGV | 4703 | negative (b=-0.0298, ic=-0.041, p=0.0361) | negative (b=-0.1071, ic=-0.102, p=5.25e-06) | 0/10 | 0/69 | none (2023-07-12 to 2026-03-23, p=0.192) | negative (2023-07-12 to 2026-03-23, p=0.0212) | True | False |  |
| 9 | Taiwan | EWT | IBB | 4694 | negative (b=-0.0465, ic=-0.071, p=0.000357) | negative (b=-0.0952, ic=-0.084, p=0.000172) | 41/84 | 0/68 | positive (2023-06-26 to 2026-04-09, p=0.00542) | negative (2023-06-26 to 2026-04-09, p=0.036) | True | False |  |
| 10 | Taiwan | EWT | IGV | 4613 | negative (b=-0.0427, ic=-0.062, p=0.0063) | negative (b=-0.1235, ic=-0.104, p=3.42e-06) | 55/70 | 0/68 | positive (2023-06-14 to 2026-04-06, p=0.0255) | negative (2023-06-14 to 2026-04-06, p=0.0219) | True | False |  |
| 11 | ChinaHK | EWH | XLI | 5191 | negative (b=-0.0432, ic=-0.045, p=0.0141) | negative (b=-0.1520, ic=-0.107, p=3.07e-07) | 8/56 | 0/65 | none (2023-08-09 to 2026-04-22, p=0.558) | none (2023-08-09 to 2026-04-22, p=0.609) | True | False |  |
| 12 | Korea | EWY | XLI | 4851 | negative (b=-0.1393, ic=-0.139, p=6.14e-10) | negative (b=-0.1730, ic=-0.095, p=8.15e-05) | 2/119 | 0/62 | none (2023-07-31 to 2026-04-29, p=0.19) | none (2023-07-31 to 2026-04-29, p=0.127) | True | False |  |
| 13 | ChinaHK | FXI | XLY | 4094 | negative (b=-0.0609, ic=-0.069, p=0.0107) | negative (b=-0.1801, ic=-0.104, p=0.00023) | 0/20 | 0/62 | none (2023-07-12 to 2026-03-23, p=0.19) | none (2023-07-12 to 2026-03-23, p=0.0516) | True | False |  |
| 14 | ChinaHK | FXI | IGV | 4094 | negative (b=-0.0419, ic=-0.053, p=0.015) | negative (b=-0.1565, ic=-0.101, p=3.93e-05) | 0/7 | 0/60 | none (2023-07-12 to 2026-03-23, p=0.192) | none (2023-07-12 to 2026-03-23, p=0.0549) | True | False |  |
| 15 | ChinaHK | FXI | SMH | 4094 | negative (b=-0.0377, ic=-0.055, p=0.0216) | negative (b=-0.1174, ic=-0.087, p=0.000624) | 0/4 | 0/60 | none (2023-07-12 to 2026-03-23, p=0.1) | negative (2023-07-12 to 2026-03-23, p=0.00734) | True | False |  |
| 16 | ChinaHK | FXI | XLI | 4094 | negative (b=-0.0685, ic=-0.069, p=0.00147) | negative (b=-0.2408, ic=-0.125, p=5.93e-07) | 0/45 | 0/58 | none (2023-07-12 to 2026-03-23, p=0.436) | none (2023-07-12 to 2026-03-23, p=0.106) | True | False |  |
| 17 | Taiwan | EWT | XLY | 4810 | negative (b=-0.0418, ic=-0.050, p=0.049) | negative (b=-0.1189, ic=-0.083, p=0.000651) | 73/83 | 0/56 | positive (2023-07-17 to 2026-04-28, p=9.45e-08) | none (2023-07-17 to 2026-04-28, p=0.0725) | True | False |  |
| 18 | ChinaHK | FXI | SOXX | 4094 | negative (b=-0.0329, ic=-0.050, p=0.0364) | negative (b=-0.1182, ic=-0.091, p=9.21e-05) | 0/2 | 0/56 | none (2023-07-12 to 2026-03-23, p=0.135) | negative (2023-07-12 to 2026-03-23, p=0.00591) | True | False |  |
| 19 | Korea | EWY | IHI | 3737 | negative (b=-0.1117, ic=-0.118, p=0.000226) | negative (b=-0.1828, ic=-0.100, p=0.00292) | 0/99 | 0/55 | none (2023-06-21 to 2026-03-24, p=0.198) | none (2023-06-21 to 2026-03-24, p=0.15) | True | False |  |
| 20 | ChinaHK | EWH | IHI | 3792 | negative (b=-0.0595, ic=-0.059, p=0.0151) | negative (b=-0.1340, ic=-0.095, p=0.00117) | 0/41 | 0/55 | none (2023-07-26 to 2026-04-08, p=0.0536) | none (2023-07-26 to 2026-04-08, p=0.23) | True | False |  |
| 21 | Korea | EWY | IBB | 4715 | negative (b=-0.0881, ic=-0.122, p=3.05e-10) | negative (b=-0.0832, ic=-0.062, p=0.00203) | 0/130 | 0/52 | none (2023-07-11 to 2026-04-09, p=0.117) | none (2023-07-11 to 2026-04-09, p=0.108) | True | False |  |
| 22 | ChinaHK | FXI | XLE | 4094 | negative (b=-0.0425, ic=-0.061, p=0.0334) | negative (b=-0.2028, ic=-0.150, p=7.07e-08) | 0/36 | 0/52 | none (2023-07-12 to 2026-03-23, p=0.236) | none (2023-07-12 to 2026-03-23, p=0.787) | True | False |  |
| 23 | Taiwan | EWT | XLP | 4810 | negative (b=-0.1012, ic=-0.080, p=0.000488) | negative (b=-0.1998, ic=-0.094, p=0.000283) | 14/76 | 0/51 | positive (2023-07-17 to 2026-04-28, p=0.0102) | none (2023-07-17 to 2026-04-28, p=0.72) | True | False |  |
| 24 | ChinaHK | EWH | IYT | 4240 | negative (b=-0.0573, ic=-0.071, p=0.00241) | negative (b=-0.1023, ic=-0.090, p=0.00026) | 0/47 | 0/51 | none (2023-07-13 to 2026-03-24, p=0.245) | none (2023-07-13 to 2026-03-24, p=0.536) | True | False |  |
| 25 | ChinaHK | FXI | ITA | 3792 | negative (b=-0.0578, ic=-0.064, p=0.0089) | negative (b=-0.1871, ic=-0.106, p=2.91e-05) | 3/29 | 0/49 | none (2023-07-26 to 2026-04-08, p=0.798) | none (2023-07-26 to 2026-04-08, p=0.899) | True | False |  |
| 26 | Korea | EWY | IGV | 4636 | negative (b=-0.1047, ic=-0.139, p=1.04e-08) | negative (b=-0.0955, ic=-0.069, p=0.00439) | 0/111 | 0/48 | none (2023-06-28 to 2026-03-31, p=0.873) | negative (2023-06-28 to 2026-03-31, p=0.0464) | True | False |  |
| 27 | ChinaHK | EWH | XLE | 5191 | negative (b=-0.0369, ic=-0.051, p=0.0322) | negative (b=-0.1152, ic=-0.109, p=4.19e-06) | 0/44 | 0/47 | none (2023-08-09 to 2026-04-22, p=0.223) | none (2023-08-09 to 2026-04-22, p=0.888) | True | False |  |
| 28 | ChinaHK | FXI | IBB | 4094 | negative (b=-0.0340, ic=-0.043, p=0.0297) | negative (b=-0.1486, ic=-0.097, p=8.18e-06) | 0/3 | 0/47 | none (2023-07-12 to 2026-03-23, p=0.554) | none (2023-07-12 to 2026-03-23, p=0.0882) | True | False |  |
| 29 | Korea | EWY | XLE | 4851 | negative (b=-0.0623, ic=-0.082, p=0.00378) | negative (b=-0.1302, ic=-0.094, p=0.00026) | 4/80 | 1/45 | positive (2023-07-31 to 2026-04-29, p=0.0234) | none (2023-07-31 to 2026-04-29, p=0.265) | True | False |  |
| 30 | Korea | EWY | ITA | 3737 | negative (b=-0.0969, ic=-0.114, p=0.000122) | negative (b=-0.1461, ic=-0.089, p=0.00212) | 1/69 | 0/46 | none (2023-06-21 to 2026-03-24, p=0.158) | none (2023-06-21 to 2026-03-24, p=0.556) | True | False |  |
| 31 | Korea | EWY | XLF | 4851 | negative (b=-0.1038, ic=-0.138, p=4.09e-08) | negative (b=-0.1360, ic=-0.100, p=0.000153) | 1/112 | 0/42 | none (2023-07-31 to 2026-04-29, p=0.558) | none (2023-07-31 to 2026-04-29, p=0.2) | True | False |  |
| 32 | Korea | KORU | IHI | 2429 | negative (b=-0.0715, ic=-0.080, p=0.0157) | negative (b=-0.4652, ic=-0.100, p=0.00108) | 0/58 | 0/38 | none (2023-07-05 to 2026-04-06, p=0.113) | none (2023-07-05 to 2026-04-06, p=0.164) | True | False |  |
| 33 | ChinaHK | ASHR | IHI | 2362 | negative (b=-0.0608, ic=-0.061, p=0.00732) | negative (b=-0.1541, ic=-0.091, p=3.55e-05) | 0/37 | 0/37 | none (2023-07-31 to 2026-04-13, p=0.0797) | none (2023-07-31 to 2026-04-13, p=0.152) | True | False |  |
| 34 | Korea | EWY | KBE | 3826 | negative (b=-0.0702, ic=-0.129, p=1.07e-05) | negative (b=-0.1034, ic=-0.098, p=0.000518) | 0/79 | 0/36 | none (2023-07-24 to 2026-04-22, p=0.933) | none (2023-07-24 to 2026-04-22, p=0.271) | True | False |  |
| 35 | ChinaHK | EWH | XLP | 5191 | negative (b=-0.0659, ic=-0.053, p=0.0164) | negative (b=-0.1219, ic=-0.066, p=0.00532) | 0/12 | 0/36 | none (2023-08-09 to 2026-04-22, p=0.513) | none (2023-08-09 to 2026-04-22, p=0.76) | True | False |  |
| 36 | Korea | EWY | KRE | 3713 | negative (b=-0.0565, ic=-0.103, p=0.000149) | negative (b=-0.0865, ic=-0.081, p=0.00336) | 0/66 | 0/35 | none (2023-06-27 to 2026-03-30, p=0.934) | none (2023-06-27 to 2026-03-30, p=0.311) | True | False |  |
| 37 | ChinaHK | FXI | XBI | 3840 | negative (b=-0.0247, ic=-0.040, p=0.0336) | negative (b=-0.0992, ic=-0.083, p=3.67e-05) | 0/0 | 0/35 | none (2023-07-17 to 2026-03-25, p=0.282) | none (2023-07-17 to 2026-03-25, p=0.0515) | True | False |  |
| 38 | Taiwan | EWT | SMH | 4810 | negative (b=-0.0302, ic=-0.054, p=0.0188) | negative (b=-0.0540, ic=-0.057, p=0.0117) | 74/63 | 0/34 | positive (2023-07-17 to 2026-04-28, p=9.4e-06) | negative (2023-07-17 to 2026-04-28, p=0.0281) | True | False |  |
| 39 | Korea | EWY | XLP | 4851 | negative (b=-0.1942, ic=-0.142, p=4.93e-09) | negative (b=-0.2176, ic=-0.088, p=0.00246) | 2/142 | 0/30 | none (2023-07-31 to 2026-04-29, p=0.0607) | none (2023-07-31 to 2026-04-29, p=0.919) | True | False |  |
| 40 | ChinaHK | ASHR | IYT | 2362 | negative (b=-0.0678, ic=-0.078, p=0.00742) | negative (b=-0.1326, ic=-0.090, p=0.00068) | 0/37 | 0/28 | none (2023-07-31 to 2026-04-13, p=0.241) | none (2023-07-31 to 2026-04-13, p=0.442) | True | False |  |
| 41 | ChinaHK | FXI | XLP | 4094 | negative (b=-0.0909, ic=-0.068, p=0.0141) | negative (b=-0.2431, ic=-0.093, p=0.00278) | 0/11 | 0/28 | none (2023-07-12 to 2026-03-23, p=0.507) | none (2023-07-12 to 2026-03-23, p=0.444) | True | False |  |
| 42 | ChinaHK | EWH | XBI | 3840 | negative (b=-0.0247, ic=-0.040, p=0.0336) | negative (b=-0.0600, ic=-0.070, p=0.00106) | 0/0 | 0/28 | none (2023-07-17 to 2026-03-25, p=0.282) | none (2023-07-17 to 2026-03-25, p=0.249) | True | False |  |
| 43 | Korea | EWY | IYT | 4184 | negative (b=-0.0847, ic=-0.108, p=1.25e-05) | negative (b=-0.1123, ic=-0.076, p=0.00326) | 1/91 | 0/27 | none (2023-07-20 to 2026-04-21, p=0.565) | none (2023-07-20 to 2026-04-21, p=0.265) | True | False |  |
| 44 | ChinaHK | EWH | ITA | 3792 | negative (b=-0.0578, ic=-0.064, p=0.0089) | negative (b=-0.1131, ic=-0.089, p=0.00134) | 3/29 | 0/27 | none (2023-07-26 to 2026-04-08, p=0.798) | none (2023-07-26 to 2026-04-08, p=0.71) | True | False |  |
| 45 | Korea | KORU | XLP | 2429 | negative (b=-0.1008, ic=-0.084, p=0.0312) | negative (b=-0.5184, ic=-0.082, p=0.0251) | 2/45 | 0/25 | positive (2023-07-05 to 2026-04-06, p=0.0212) | none (2023-07-05 to 2026-04-06, p=0.789) | True | False |  |
| 46 | Korea | EWY | XBI | 3785 | negative (b=-0.0453, ic=-0.078, p=0.000193) | negative (b=-0.0730, ic=-0.065, p=0.00285) | 2/82 | 0/24 | positive (2023-07-20 to 2026-04-21, p=0.0385) | none (2023-07-20 to 2026-04-21, p=0.211) | True | False |  |
| 47 | Korea | KORU | IBB | 2429 | negative (b=-0.0339, ic=-0.052, p=0.0441) | negative (b=-0.1907, ic=-0.056, p=0.0281) | 0/43 | 0/24 | none (2023-07-05 to 2026-04-06, p=0.104) | none (2023-07-05 to 2026-04-06, p=0.134) | True | False |  |
| 48 | Korea | KORU | IGV | 2429 | negative (b=-0.0459, ic=-0.068, p=0.0457) | negative (b=-0.2249, ic=-0.063, p=0.0212) | 0/42 | 0/24 | none (2023-07-05 to 2026-04-06, p=0.968) | none (2023-07-05 to 2026-04-06, p=0.0652) | True | False |  |
| 49 | ChinaHK | ASHR | XLI | 2362 | negative (b=-0.0527, ic=-0.048, p=0.0327) | negative (b=-0.1296, ic=-0.070, p=0.00204) | 0/20 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.504) | none (2023-07-31 to 2026-04-13, p=0.675) | True | False |  |
| 50 | Korea | EWY | XLY | 4851 | negative (b=-0.1253, ic=-0.136, p=1.03e-07) | negative (b=-0.1050, ic=-0.063, p=0.0136) | 0/137 | 0/19 | none (2023-07-31 to 2026-04-29, p=0.379) | none (2023-07-31 to 2026-04-29, p=0.0864) | True | False |  |
| 51 | ChinaHK | ASHR | XLP | 2362 | negative (b=-0.0768, ic=-0.057, p=0.0359) | negative (b=-0.1657, ic=-0.072, p=0.00196) | 0/5 | 0/19 | none (2023-07-31 to 2026-04-13, p=0.538) | none (2023-07-31 to 2026-04-13, p=0.716) | True | False |  |
| 52 | ChinaHK | ASHR | XLY | 2362 | negative (b=-0.0614, ic=-0.064, p=0.0101) | negative (b=-0.1066, ic=-0.066, p=0.00401) | 0/18 | 0/18 | none (2023-07-31 to 2026-04-13, p=0.257) | none (2023-07-31 to 2026-04-13, p=0.518) | True | False |  |
| 53 | Korea | EWY | XME | 3713 | negative (b=-0.0311, ic=-0.062, p=0.0476) | negative (b=-0.0738, ic=-0.076, p=0.0169) | 1/31 | 0/14 | none (2023-06-27 to 2026-03-30, p=0.552) | none (2023-06-27 to 2026-03-30, p=0.115) | True | False |  |
| 54 | Korea | EWY | SOXX | 4636 | negative (b=-0.0673, ic=-0.108, p=1.25e-06) | negative (b=-0.0549, ic=-0.048, p=0.0316) | 0/79 | 0/11 | none (2023-06-28 to 2026-03-31, p=0.218) | negative (2023-06-28 to 2026-03-31, p=0.0169) | True | False |  |
| 55 | Korea | EWY | MOO | 3489 | negative (b=-0.0590, ic=-0.071, p=0.036) | negative (b=-0.1192, ic=-0.074, p=0.0487) | 6/12 | 0/2 | positive (2023-07-25 to 2026-04-23, p=0.00124) | none (2023-07-25 to 2026-04-23, p=0.262) | True | False |  |
| 56 | Japan | EWJ | XLF | 5179 | positive (b=0.1088, ic=0.148, p=4.25e-08) | negative (b=-0.0844, ic=-0.093, p=0.000129) | 62/0 | 0/79 | positive (2023-08-03 to 2026-04-07, p=0.0162) | none (2023-08-03 to 2026-04-07, p=0.366) | False | False |  |
| 57 | Japan | DXJ | IHI | 3763 | positive (b=0.1261, ic=0.125, p=9.65e-05) | negative (b=-0.1157, ic=-0.090, p=0.0018) | 43/0 | 0/70 | none (2023-08-22 to 2026-04-22, p=0.207) | negative (2023-08-22 to 2026-04-22, p=0.0159) | False | False |  |
| 58 | ChinaHK | FXI | KBE | 3881 | none (b=-0.0246, ic=-0.043, p=0.105) | negative (b=-0.1425, ic=-0.127, p=4.31e-06) | 0/19 | 0/69 | none (2023-07-18 to 2026-03-26, p=0.43) | none (2023-07-18 to 2026-03-26, p=0.76) | False | False |  |
| 59 | Japan | EWJ | XLY | 5179 | positive (b=0.1400, ic=0.157, p=4.03e-09) | negative (b=-0.0799, ic=-0.073, p=0.0015) | 77/0 | 0/65 | positive (2023-08-03 to 2026-04-07, p=0.0114) | negative (2023-08-03 to 2026-04-07, p=0.0393) | False | False |  |
| 60 | ChinaHK | FXI | KRE | 3767 | none (b=-0.0145, ic=-0.025, p=0.284) | negative (b=-0.1174, ic=-0.102, p=0.000291) | 0/14 | 0/65 | none (2023-08-02 to 2026-04-15, p=0.34) | none (2023-08-02 to 2026-04-15, p=0.963) | False | False |  |
| 61 | Japan | EWJ | XLI | 5179 | positive (b=0.1338, ic=0.137, p=2.83e-07) | negative (b=-0.1045, ic=-0.087, p=0.000102) | 59/0 | 0/64 | positive (2023-08-03 to 2026-04-07, p=0.00148) | none (2023-08-03 to 2026-04-07, p=0.42) | False | False |  |
| 62 | ChinaHK | EWH | XLY | 5191 | none (b=-0.0324, ic=-0.037, p=0.093) | negative (b=-0.1092, ic=-0.085, p=0.000116) | 9/32 | 0/64 | none (2023-08-09 to 2026-04-22, p=0.279) | none (2023-08-09 to 2026-04-22, p=0.147) | False | False |  |
| 63 | Taiwan | EWT | ITA | 3713 | none (b=-0.0072, ic=-0.010, p=0.748) | negative (b=-0.1498, ic=-0.113, p=1.53e-05) | 70/36 | 0/58 | positive (2023-06-08 to 2026-03-30, p=5.03e-05) | none (2023-06-08 to 2026-03-30, p=0.437) | False | False |  |
| 64 | Japan | EWJ | IGV | 4696 | positive (b=0.1102, ic=0.146, p=5.74e-07) | negative (b=-0.0874, ic=-0.095, p=2.86e-05) | 64/0 | 0/56 | positive (2023-08-03 to 2026-04-07, p=0.0304) | negative (2023-08-03 to 2026-04-07, p=0.0367) | False | False |  |
| 65 | Taiwan | EWT | IYT | 4156 | none (b=-0.0221, ic=-0.032, p=0.257) | negative (b=-0.1284, ic=-0.107, p=7.73e-06) | 61/50 | 0/54 | positive (2023-06-06 to 2026-03-25, p=0.0046) | negative (2023-06-06 to 2026-03-25, p=0.049) | False | False |  |
| 66 | ChinaHK | EWH | KBE | 3881 | none (b=-0.0246, ic=-0.043, p=0.105) | negative (b=-0.0882, ic=-0.110, p=6.36e-05) | 0/19 | 1/52 | none (2023-07-18 to 2026-03-26, p=0.43) | none (2023-07-18 to 2026-03-26, p=0.61) | False | False |  |
| 67 | Taiwan | EWT | KBE | 3798 | none (b=-0.0268, ic=-0.055, p=0.0637) | negative (b=-0.0965, ic=-0.114, p=5.75e-05) | 34/50 | 0/52 | positive (2023-06-07 to 2026-03-26, p=0.0357) | none (2023-06-07 to 2026-03-26, p=0.262) | False | False |  |
| 68 | Taiwan | EWT | KRE | 3688 | none (b=-0.0185, ic=-0.038, p=0.139) | negative (b=-0.0805, ic=-0.094, p=0.00105) | 31/47 | 0/52 | positive (2023-06-15 to 2026-04-07, p=0.0194) | none (2023-06-15 to 2026-04-07, p=0.365) | False | False |  |
| 69 | ChinaHK | EWH | KRE | 3767 | none (b=-0.0145, ic=-0.025, p=0.284) | negative (b=-0.0731, ic=-0.089, p=0.000557) | 0/14 | 1/51 | none (2023-08-02 to 2026-04-15, p=0.34) | none (2023-08-02 to 2026-04-15, p=0.441) | False | False |  |
| 70 | ChinaHK | EWH | SMH | 4914 | none (b=-0.0126, ic=-0.022, p=0.25) | negative (b=-0.0735, ic=-0.089, p=2.65e-05) | 3/4 | 0/52 | none (2023-08-16 to 2026-04-29, p=0.125) | negative (2023-08-16 to 2026-04-29, p=0.00573) | False | False |  |
| 71 | ChinaHK | EWH | IBB | 4784 | none (b=-0.0181, ic=-0.026, p=0.136) | negative (b=-0.0745, ic=-0.074, p=0.000217) | 0/2 | 1/51 | none (2023-07-18 to 2026-03-26, p=0.537) | none (2023-07-18 to 2026-03-26, p=0.252) | False | False |  |
| 72 | ChinaHK | EWH | SOXX | 4704 | none (b=-0.0213, ic=-0.035, p=0.0938) | negative (b=-0.0771, ic=-0.088, p=2.31e-05) | 0/2 | 0/52 | none (2023-08-16 to 2026-04-29, p=0.172) | negative (2023-08-16 to 2026-04-29, p=0.00934) | False | False |  |
| 73 | Japan | DXJ | IGV | 3763 | positive (b=0.1529, ic=0.190, p=4.41e-08) | negative (b=-0.0820, ic=-0.080, p=0.00667) | 56/0 | 0/48 | positive (2023-08-22 to 2026-04-22, p=0.0188) | negative (2023-08-22 to 2026-04-22, p=0.0486) | False | False |  |
| 74 | India | EPI | XLP | 3390 | none (b=0.0695, ic=0.050, p=0.179) | negative (b=-0.1947, ic=-0.092, p=0.00745) | 13/13 | 0/48 | none (2023-07-20 to 2026-04-14, p=0.945) | none (2023-07-20 to 2026-04-14, p=0.0638) | False | False | alignment |
| 75 | India | EPI | ITA | 3390 | positive (b=0.0995, ic=0.108, p=0.0011) | negative (b=-0.1360, ic=-0.096, p=0.00196) | 13/3 | 0/48 | none (2023-07-20 to 2026-04-14, p=0.216) | none (2023-07-20 to 2026-04-14, p=0.225) | False | False | alignment |
| 76 | Taiwan | EWT | XLE | 4810 | none (b=-0.0298, ic=-0.043, p=0.0662) | negative (b=-0.1522, ic=-0.128, p=1.06e-07) | 48/51 | 0/47 | none (2023-07-17 to 2026-04-28, p=0.088) | none (2023-07-17 to 2026-04-28, p=0.172) | False | False |  |
| 77 | Japan | EWJ | KBE | 3872 | positive (b=0.0788, ic=0.132, p=4.02e-06) | negative (b=-0.0579, ic=-0.083, p=0.0034) | 39/0 | 0/47 | none (2023-08-15 to 2026-04-15, p=0.0568) | none (2023-08-15 to 2026-04-15, p=0.813) | False | False |  |
| 78 | Japan | EWJ | IBB | 4777 | positive (b=0.0769, ic=0.106, p=1.31e-05) | negative (b=-0.0626, ic=-0.071, p=0.000364) | 54/0 | 0/46 | none (2023-08-09 to 2026-04-13, p=0.0514) | none (2023-08-09 to 2026-04-13, p=0.108) | False | False |  |
| 79 | India | EPI | IGV | 3390 | positive (b=0.0641, ic=0.080, p=0.00178) | negative (b=-0.1354, ic=-0.110, p=0.000113) | 14/0 | 0/46 | none (2023-07-20 to 2026-04-14, p=0.608) | none (2023-07-20 to 2026-04-14, p=0.15) | False | False | alignment |
| 80 | Taiwan | EWT | OIH | 4687 | none (b=-0.0010, ic=-0.002, p=0.923) | negative (b=-0.0764, ic=-0.091, p=9.12e-05) | 50/37 | 0/44 | positive (2023-07-11 to 2026-04-22, p=0.00329) | none (2023-07-11 to 2026-04-22, p=0.23) | False | False |  |
| 81 | Japan | EWJ | IHI | 3786 | positive (b=0.1274, ic=0.126, p=7.71e-05) | negative (b=-0.1061, ic=-0.089, p=0.00252) | 45/0 | 0/44 | none (2023-08-17 to 2026-04-20, p=0.184) | negative (2023-08-17 to 2026-04-20, p=0.0422) | False | False |  |
| 82 | ChinaHK | FXI | XRT | 3767 | none (b=-0.0227, ic=-0.031, p=0.173) | negative (b=-0.0955, ic=-0.067, p=0.0107) | 0/25 | 0/43 | none (2023-08-02 to 2026-04-15, p=0.495) | negative (2023-08-02 to 2026-04-15, p=0.0448) | False | False |  |
| 83 | India | INDA | XLP | 2650 | none (b=-0.0758, ic=-0.065, p=0.109) | negative (b=-0.1792, ic=-0.094, p=0.00447) | 0/12 | 0/43 | none (2023-07-31 to 2026-04-22, p=0.959) | none (2023-07-31 to 2026-04-22, p=0.156) | False | False | alignment |
| 84 | Japan | EWJ | XLP | 5179 | none (b=0.0497, ic=0.039, p=0.137) | negative (b=-0.1036, ic=-0.066, p=0.00609) | 4/1 | 0/42 | none (2023-08-03 to 2026-04-07, p=0.512) | none (2023-08-03 to 2026-04-07, p=0.313) | False | False |  |
| 85 | Taiwan | EWT | FTXG | 1759 | none (b=0.0486, ic=0.051, p=0.173) | negative (b=-0.1573, ic=-0.104, p=0.00386) | 0/0 | 0/42 | none (2023-06-12 to 2026-03-31, p=0.0758) | none (2023-06-12 to 2026-03-31, p=0.384) | False | False |  |
| 86 | Japan | EWJ | XLE | 5179 | positive (b=0.0984, ic=0.133, p=6.21e-05) | negative (b=-0.0807, ic=-0.089, p=0.000111) | 88/4 | 0/41 | positive (2023-08-03 to 2026-04-07, p=0.0421) | none (2023-08-03 to 2026-04-07, p=0.472) | False | False |  |
| 87 | ChinaHK | EWH | OIH | 4777 | none (b=-0.0190, ic=-0.037, p=0.0939) | negative (b=-0.0689, ic=-0.093, p=3.92e-05) | 0/29 | 0/40 | none (2023-07-31 to 2026-04-13, p=0.512) | none (2023-07-31 to 2026-04-13, p=0.792) | False | False |  |
| 88 | India | EPI | KRE | 3390 | positive (b=0.0835, ic=0.140, p=5.82e-06) | negative (b=-0.0891, ic=-0.097, p=0.000908) | 13/11 | 0/40 | none (2023-07-20 to 2026-04-14, p=0.164) | none (2023-07-20 to 2026-04-14, p=0.586) | False | False | alignment |
| 89 | ChinaHK | FXI | XAR | 2759 | none (b=-0.0287, ic=-0.033, p=0.115) | negative (b=-0.0886, ic=-0.059, p=0.00552) | 0/16 | 0/40 | none (2023-08-02 to 2026-04-15, p=0.719) | none (2023-08-02 to 2026-04-15, p=0.833) | False | False |  |
| 90 | Japan | EWJ | SMH | 4909 | positive (b=0.0780, ic=0.133, p=1.21e-07) | negative (b=-0.0528, ic=-0.074, p=0.000594) | 81/0 | 0/39 | positive (2023-07-31 to 2026-03-31, p=0.000374) | none (2023-07-31 to 2026-03-31, p=0.0622) | False | False |  |
| 91 | Japan | EWJ | IYT | 4229 | positive (b=0.1404, ic=0.172, p=9.95e-10) | negative (b=-0.0722, ic=-0.074, p=0.00227) | 65/0 | 0/39 | positive (2023-08-15 to 2026-04-15, p=0.00329) | none (2023-08-15 to 2026-04-15, p=0.748) | False | False |  |
| 92 | ChinaHK | FXI | SKYY | 2805 | none (b=-0.0270, ic=-0.036, p=0.1) | negative (b=-0.0669, ic=-0.052, p=0.0218) | 0/13 | 0/38 | none (2023-07-26 to 2026-04-08, p=0.294) | negative (2023-07-26 to 2026-04-08, p=0.0356) | False | False |  |
| 93 | Taiwan | EWT | XAR | 2691 | positive (b=0.1082, ic=0.154, p=3.22e-07) | negative (b=-0.0782, ic=-0.068, p=0.014) | 66/0 | 0/37 | positive (2023-07-12 to 2026-04-23, p=3.5e-05) | none (2023-07-12 to 2026-04-23, p=0.267) | False | False |  |
| 94 | India | EPI | XLF | 3390 | positive (b=0.1053, ic=0.150, p=2.06e-05) | negative (b=-0.1443, ic=-0.134, p=2.22e-05) | 15/11 | 0/37 | none (2023-07-20 to 2026-04-14, p=0.905) | none (2023-07-20 to 2026-04-14, p=0.263) | False | False | alignment |
| 95 | ChinaHK | ASHR | XLE | 2362 | none (b=-0.0053, ic=-0.007, p=0.788) | negative (b=-0.0720, ic=-0.058, p=0.0105) | 0/13 | 0/37 | none (2023-07-31 to 2026-04-13, p=0.218) | none (2023-07-31 to 2026-04-13, p=0.317) | False | False |  |
| 96 | Taiwan | EWT | SOXX | 4614 | none (b=-0.0177, ic=-0.031, p=0.195) | negative (b=-0.0730, ic=-0.074, p=0.000707) | 78/54 | 0/36 | positive (2023-06-13 to 2026-04-01, p=5.28e-06) | negative (2023-06-13 to 2026-04-01, p=0.0111) | False | False |  |
| 97 | Japan | EWJ | OIH | 4770 | positive (b=0.0781, ic=0.145, p=3.61e-06) | negative (b=-0.0459, ic=-0.070, p=0.00143) | 89/0 | 0/36 | positive (2023-08-23 to 2026-04-23, p=0.0122) | none (2023-08-23 to 2026-04-23, p=0.581) | False | False |  |
| 98 | Japan | EWJ | XBI | 3832 | positive (b=0.0808, ic=0.130, p=1.97e-06) | negative (b=-0.0462, ic=-0.063, p=0.00448) | 56/0 | 0/36 | positive (2023-08-09 to 2026-04-13, p=0.0106) | none (2023-08-09 to 2026-04-13, p=0.176) | False | False |  |
| 99 | India | INDA | FTXG | 1784 | none (b=-0.0611, ic=-0.066, p=0.0929) | negative (b=-0.1673, ic=-0.117, p=0.00817) | 1/17 | 0/36 | none (2023-06-27 to 2026-03-18, p=0.57) | none (2023-06-27 to 2026-03-18, p=0.186) | False | False | alignment |
| 100 | Taiwan | EWT | XBI | 3761 | none (b=-0.0034, ic=-0.007, p=0.773) | negative (b=-0.0799, ic=-0.089, p=7.62e-05) | 38/50 | 0/35 | positive (2023-07-13 to 2026-04-27, p=0.00291) | none (2023-07-13 to 2026-04-27, p=0.0824) | False | False |  |
| 101 | Japan | EWJ | ITA | 3786 | positive (b=0.1603, ic=0.176, p=1.95e-08) | negative (b=-0.0730, ic=-0.068, p=0.0165) | 80/0 | 0/35 | positive (2023-08-17 to 2026-04-20, p=0.00241) | none (2023-08-17 to 2026-04-20, p=0.536) | False | False |  |
| 102 | Japan | EWJ | XME | 3760 | positive (b=0.0937, ic=0.173, p=1.66e-08) | negative (b=-0.0549, ic=-0.087, p=0.00233) | 52/0 | 0/35 | positive (2023-08-28 to 2026-04-29, p=0.00242) | none (2023-08-28 to 2026-04-29, p=0.429) | False | False |  |
| 103 | Korea | EWY | XAR | 2715 | none (b=-0.0214, ic=-0.028, p=0.298) | negative (b=-0.0769, ic=-0.056, p=0.0364) | 0/32 | 0/35 | none (2023-07-19 to 2026-04-20, p=0.124) | none (2023-07-19 to 2026-04-20, p=0.374) | False | False |  |
| 104 | India | EPI | KBE | 3390 | positive (b=0.0797, ic=0.138, p=1.13e-05) | negative (b=-0.1037, ic=-0.117, p=5.41e-05) | 14/10 | 0/34 | none (2023-07-20 to 2026-04-14, p=0.282) | none (2023-07-20 to 2026-04-14, p=0.918) | False | False | alignment |
| 105 | India | EPI | IYT | 3390 | positive (b=0.0985, ic=0.118, p=0.000315) | negative (b=-0.1290, ic=-0.101, p=0.0012) | 14/0 | 0/34 | none (2023-07-20 to 2026-04-14, p=0.781) | none (2023-07-20 to 2026-04-14, p=0.714) | False | False | alignment |
| 106 | India | INDA | ITA | 2650 | none (b=0.0181, ic=0.023, p=0.585) | none (b=-0.0869, ic=-0.067, p=0.15) | 0/3 | 0/34 | none (2023-07-31 to 2026-04-22, p=0.178) | none (2023-07-31 to 2026-04-22, p=0.326) | False | False | alignment |
| 107 | Japan | EWJ | SOXX | 4697 | positive (b=0.0991, ic=0.158, p=4.06e-09) | negative (b=-0.0573, ic=-0.075, p=0.000423) | 84/0 | 0/33 | positive (2023-08-02 to 2026-04-06, p=8.45e-05) | none (2023-08-02 to 2026-04-06, p=0.107) | False | False |  |
| 108 | Japan | EWJ | TAN | 3412 | positive (b=0.0857, ic=0.180, p=2e-09) | none (b=-0.0244, ic=-0.044, p=0.154) | 56/0 | 16/17 | positive (2023-08-09 to 2026-04-13, p=0.00376) | none (2023-08-09 to 2026-04-13, p=0.113) | False | False |  |
| 109 | ChinaHK | FXI | OIH | 4094 | none (b=-0.0240, ic=-0.046, p=0.0614) | negative (b=-0.1200, ic=-0.118, p=1.72e-06) | 0/26 | 0/33 | none (2023-07-12 to 2026-03-23, p=0.559) | none (2023-07-12 to 2026-03-23, p=0.363) | False | False |  |
| 110 | India | EPI | SOXX | 3390 | positive (b=0.0751, ic=0.111, p=3.75e-05) | negative (b=-0.0774, ic=-0.074, p=0.00439) | 21/0 | 0/33 | none (2023-07-20 to 2026-04-14, p=0.446) | none (2023-07-20 to 2026-04-14, p=0.915) | False | False | alignment |
| 111 | India | EPI | FTXG | 1784 | none (b=-0.0611, ic=-0.066, p=0.0929) | negative (b=-0.1502, ic=-0.109, p=0.00724) | 1/17 | 0/33 | none (2023-06-27 to 2026-03-18, p=0.57) | none (2023-06-27 to 2026-03-18, p=0.12) | False | False | alignment |
| 112 | India | INDA | XLF | 2650 | none (b=-0.0057, ic=-0.006, p=0.87) | negative (b=-0.1019, ic=-0.070, p=0.013) | 0/11 | 0/33 | none (2023-07-31 to 2026-04-22, p=0.79) | none (2023-07-31 to 2026-04-22, p=0.352) | False | False | alignment |
| 113 | ChinaHK | FXI | CARZ | 2835 | none (b=-0.0435, ic=-0.044, p=0.0606) | negative (b=-0.1280, ic=-0.075, p=0.00265) | 0/7 | 0/33 | none (2023-08-16 to 2026-04-29, p=0.362) | negative (2023-08-16 to 2026-04-29, p=0.0322) | False | False |  |
| 114 | Korea | EWY | SKYY | 2762 | negative (b=-0.0491, ic=-0.073, p=0.0311) | none (b=-0.0652, ic=-0.054, p=0.0595) | 0/45 | 0/32 | none (2023-07-11 to 2026-04-09, p=0.762) | none (2023-07-11 to 2026-04-09, p=0.0674) | False | False |  |
| 115 | Korea | EWY | OIH | 4708 | none (b=-0.0190, ic=-0.036, p=0.137) | negative (b=-0.0523, ic=-0.053, p=0.029) | 5/30 | 0/32 | positive (2023-07-24 to 2026-04-22, p=0.00942) | none (2023-07-24 to 2026-04-22, p=0.435) | False | False |  |
| 116 | India | EPI | XAR | 2712 | none (b=0.0162, ic=0.021, p=0.482) | none (b=-0.0656, ic=-0.053, p=0.0667) | 1/0 | 0/32 | none (2023-08-01 to 2026-04-23, p=0.201) | none (2023-08-01 to 2026-04-23, p=0.856) | False | False | alignment |
| 117 | India | INDA | XAR | 2650 | none (b=0.0175, ic=0.023, p=0.455) | none (b=-0.0675, ic=-0.054, p=0.0785) | 1/0 | 0/32 | none (2023-07-31 to 2026-04-22, p=0.22) | none (2023-07-31 to 2026-04-22, p=0.874) | False | False | alignment |
| 118 | India | EPI | XLE | 3390 | positive (b=0.0488, ic=0.067, p=0.0432) | negative (b=-0.1553, ic=-0.140, p=1.56e-06) | 14/0 | 0/31 | none (2023-07-20 to 2026-04-14, p=0.178) | none (2023-07-20 to 2026-04-14, p=0.671) | False | False | alignment |
| 119 | ChinaHK | ASHR | MOO | 2362 | none (b=-0.0349, ic=-0.028, p=0.3) | negative (b=-0.1630, ic=-0.077, p=0.00187) | 0/0 | 0/31 | none (2023-07-31 to 2026-04-13, p=0.656) | none (2023-07-31 to 2026-04-13, p=0.889) | False | False |  |
| 120 | Japan | DXJ | IBB | 3763 | positive (b=0.1127, ic=0.140, p=3.63e-06) | negative (b=-0.0708, ic=-0.069, p=0.00594) | 50/0 | 0/30 | none (2023-08-22 to 2026-04-22, p=0.053) | negative (2023-08-22 to 2026-04-22, p=0.0466) | False | False |  |
| 121 | India | EPI | IHI | 3390 | positive (b=0.1182, ic=0.117, p=0.000539) | negative (b=-0.1260, ic=-0.081, p=0.0126) | 13/0 | 0/30 | none (2023-07-20 to 2026-04-14, p=0.301) | none (2023-07-20 to 2026-04-14, p=0.177) | False | False | alignment |
| 122 | ChinaHK | EWH | SKYY | 2805 | none (b=-0.0270, ic=-0.036, p=0.1) | negative (b=-0.0459, ic=-0.050, p=0.0367) | 0/13 | 0/29 | none (2023-07-26 to 2026-04-08, p=0.294) | negative (2023-07-26 to 2026-04-08, p=0.0268) | False | False |  |
| 123 | India | INDA | KBE | 2650 | none (b=0.0125, ic=0.020, p=0.522) | none (b=-0.0551, ic=-0.054, p=0.0572) | 0/11 | 0/29 | none (2023-07-31 to 2026-04-22, p=0.206) | none (2023-07-31 to 2026-04-22, p=0.746) | False | False | alignment |
| 124 | India | INDA | KRE | 2650 | none (b=0.0109, ic=0.019, p=0.538) | none (b=-0.0462, ic=-0.048, p=0.0784) | 0/10 | 0/29 | none (2023-07-31 to 2026-04-22, p=0.119) | none (2023-07-31 to 2026-04-22, p=0.415) | False | False | alignment |
| 125 | Taiwan | EWT | CARZ | 2770 | positive (b=0.1139, ic=0.141, p=2.2e-05) | negative (b=-0.1143, ic=-0.086, p=0.00396) | 84/0 | 0/28 | positive (2023-06-06 to 2026-03-25, p=0.0267) | negative (2023-06-06 to 2026-03-25, p=0.0155) | False | False |  |
| 126 | India | EPI | XLY | 3390 | positive (b=0.1162, ic=0.128, p=0.000104) | negative (b=-0.1185, ic=-0.085, p=0.00473) | 20/0 | 0/28 | none (2023-07-20 to 2026-04-14, p=0.375) | none (2023-07-20 to 2026-04-14, p=0.0626) | False | False | alignment |
| 127 | India | EPI | IBB | 3390 | positive (b=0.0649, ic=0.082, p=0.0011) | negative (b=-0.1060, ic=-0.087, p=0.000401) | 15/0 | 0/28 | none (2023-07-20 to 2026-04-14, p=0.465) | none (2023-07-20 to 2026-04-14, p=0.149) | False | False | alignment |
| 128 | Japan | DXJ | SMH | 3763 | positive (b=0.1356, ic=0.192, p=4.2e-10) | none (b=-0.0445, ic=-0.050, p=0.0734) | 76/0 | 0/27 | positive (2023-08-22 to 2026-04-22, p=0.000229) | none (2023-08-22 to 2026-04-22, p=0.197) | False | False |  |
| 129 | Korea | KORU | SKYY | 2429 | none (b=-0.0476, ic=-0.071, p=0.0513) | none (b=-0.2058, ic=-0.058, p=0.0517) | 0/43 | 0/27 | none (2023-07-05 to 2026-04-06, p=0.809) | none (2023-07-05 to 2026-04-06, p=0.0554) | False | False |  |
| 130 | Japan | EWJ | KRE | 3760 | positive (b=0.0975, ic=0.164, p=1.83e-06) | negative (b=-0.0448, ic=-0.064, p=0.0259) | 37/0 | 0/27 | none (2023-08-28 to 2026-04-29, p=0.0625) | none (2023-08-28 to 2026-04-29, p=0.933) | False | False |  |
| 131 | ChinaHK | ASHR | PBJ | 2362 | none (b=-0.0616, ic=-0.049, p=0.0574) | negative (b=-0.1521, ic=-0.071, p=0.00206) | 0/11 | 0/27 | none (2023-07-31 to 2026-04-13, p=0.62) | none (2023-07-31 to 2026-04-13, p=0.727) | False | False |  |
| 132 | India | INDA | IHI | 2650 | none (b=0.0019, ic=0.002, p=0.945) | negative (b=-0.1172, ic=-0.082, p=0.00475) | 0/0 | 0/27 | none (2023-07-31 to 2026-04-22, p=0.258) | none (2023-07-31 to 2026-04-22, p=0.276) | False | False | alignment |
| 133 | ChinaHK | ASHR | XAR | 2362 | none (b=-0.0311, ic=-0.037, p=0.103) | negative (b=-0.0689, ic=-0.048, p=0.0257) | 0/14 | 0/26 | none (2023-07-31 to 2026-04-13, p=0.75) | none (2023-07-31 to 2026-04-13, p=0.0508) | False | False |  |
| 134 | Korea | KORU | ICLN | 2429 | none (b=-0.0023, ic=-0.003, p=0.913) | none (b=-0.0537, ic=-0.014, p=0.6) | 10/1 | 26/0 | positive (2023-07-05 to 2026-04-06, p=0.0177) | none (2023-07-05 to 2026-04-06, p=0.172) | False | False |  |
| 135 | Japan | EWJ | FTXG | 1802 | none (b=0.0163, ic=0.017, p=0.656) | negative (b=-0.1326, ic=-0.111, p=0.00102) | 1/0 | 0/26 | none (2023-07-27 to 2026-03-30, p=0.713) | none (2023-07-27 to 2026-03-30, p=0.162) | False | False |  |
| 136 | Japan | EWJ | ICLN | 3374 | positive (b=0.1301, ic=0.229, p=7.39e-11) | none (b=-0.0186, ic=-0.028, p=0.551) | 50/0 | 9/16 | positive (2023-08-02 to 2026-04-06, p=0.00103) | none (2023-08-02 to 2026-04-06, p=0.128) | False | False |  |
| 137 | Japan | DXJ | KRE | 3760 | positive (b=0.0975, ic=0.164, p=1.83e-06) | none (b=-0.0283, ic=-0.037, p=0.224) | 37/0 | 0/25 | none (2023-08-28 to 2026-04-29, p=0.0625) | none (2023-08-28 to 2026-04-29, p=0.561) | False | False |  |
| 138 | India | EPI | SMH | 3390 | positive (b=0.0824, ic=0.116, p=1.58e-05) | negative (b=-0.0648, ic=-0.059, p=0.0343) | 23/0 | 0/25 | none (2023-07-20 to 2026-04-14, p=0.806) | none (2023-07-20 to 2026-04-14, p=0.601) | False | False | alignment |
| 139 | India | EPI | XLI | 3390 | positive (b=0.1323, ic=0.130, p=9.29e-06) | negative (b=-0.1449, ic=-0.093, p=0.00103) | 15/0 | 0/25 | none (2023-07-20 to 2026-04-14, p=0.13) | none (2023-07-20 to 2026-04-14, p=0.501) | False | False | alignment |
| 140 | ChinaHK | ASHR | OIH | 2362 | none (b=-0.0061, ic=-0.012, p=0.627) | none (b=-0.0329, ic=-0.039, p=0.0765) | 0/5 | 0/25 | none (2023-07-31 to 2026-04-13, p=0.512) | none (2023-07-31 to 2026-04-13, p=0.438) | False | False |  |
| 141 | ChinaHK | FXI | MOO | 3535 | none (b=-0.0266, ic=-0.030, p=0.341) | negative (b=-0.1851, ic=-0.109, p=0.00253) | 2/0 | 0/25 | none (2023-08-03 to 2026-04-16, p=0.708) | none (2023-08-03 to 2026-04-16, p=0.27) | False | False |  |
| 142 | India | INDA | OIH | 2650 | none (b=0.0102, ic=0.023, p=0.463) | none (b=-0.0287, ic=-0.039, p=0.131) | 0/1 | 0/25 | none (2023-07-31 to 2026-04-22, p=0.536) | none (2023-07-31 to 2026-04-22, p=0.575) | False | False | alignment |
| 143 | Japan | DXJ | FTXG | 1802 | none (b=0.0163, ic=0.017, p=0.656) | negative (b=-0.1624, ic=-0.120, p=0.00273) | 1/0 | 0/25 | none (2023-07-27 to 2026-03-30, p=0.713) | none (2023-07-27 to 2026-03-30, p=0.214) | False | False |  |
| 144 | India | INDA | XLI | 2650 | none (b=0.0193, ic=0.020, p=0.575) | none (b=-0.0911, ic=-0.059, p=0.073) | 0/0 | 0/25 | none (2023-07-31 to 2026-04-22, p=0.104) | none (2023-07-31 to 2026-04-22, p=0.558) | False | False | alignment |
| 145 | Taiwan | EWT | XME | 3688 | none (b=0.0013, ic=0.003, p=0.921) | negative (b=-0.0853, ic=-0.110, p=0.000142) | 69/25 | 0/24 | positive (2023-06-15 to 2026-04-07, p=0.000104) | none (2023-06-15 to 2026-04-07, p=0.183) | False | False |  |
| 146 | Japan | DXJ | XRT | 3760 | positive (b=0.1400, ic=0.191, p=4.05e-09) | none (b=-0.0265, ic=-0.028, p=0.325) | 75/0 | 0/24 | positive (2023-08-28 to 2026-04-29, p=0.00742) | none (2023-08-28 to 2026-04-29, p=0.164) | False | False |  |
| 147 | Japan | EWJ | PBJ | 3950 | positive (b=0.1752, ic=0.148, p=2.02e-05) | none (b=-0.0668, ic=-0.048, p=0.164) | 38/0 | 0/24 | none (2023-08-24 to 2026-04-27, p=0.0929) | none (2023-08-24 to 2026-04-27, p=0.148) | False | False |  |
| 148 | ChinaHK | ASHR | XLF | 2362 | none (b=-0.0425, ic=-0.041, p=0.0773) | negative (b=-0.1026, ic=-0.059, p=0.00522) | 0/23 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.769) | none (2023-07-31 to 2026-04-13, p=0.325) | False | False |  |
| 149 | Korea | EWY | CARZ | 2793 | none (b=-0.0347, ic=-0.039, p=0.193) | negative (b=-0.1367, ic=-0.085, p=0.00257) | 0/20 | 0/24 | none (2023-07-31 to 2026-04-29, p=0.531) | negative (2023-07-31 to 2026-04-29, p=0.00323) | False | False |  |
| 150 | ChinaHK | ASHR | KBE | 2362 | none (b=-0.0029, ic=-0.004, p=0.858) | negative (b=-0.0660, ic=-0.055, p=0.0146) | 1/16 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.418) | none (2023-07-31 to 2026-04-13, p=0.621) | False | False |  |
| 151 | ChinaHK | ASHR | KRE | 2362 | none (b=0.0014, ic=0.002, p=0.925) | negative (b=-0.0521, ic=-0.047, p=0.0338) | 1/14 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.322) | none (2023-07-31 to 2026-04-13, p=0.522) | False | False |  |
| 152 | ChinaHK | FXI | XME | 3767 | none (b=-0.0180, ic=-0.034, p=0.22) | negative (b=-0.1151, ic=-0.111, p=0.000141) | 9/1 | 0/24 | none (2023-08-02 to 2026-04-15, p=0.932) | none (2023-08-02 to 2026-04-15, p=0.349) | False | False |  |
| 153 | ChinaHK | ASHR | SMH | 2362 | none (b=-0.0326, ic=-0.048, p=0.0582) | negative (b=-0.0674, ic=-0.059, p=0.0103) | 0/3 | 0/24 | none (2023-07-31 to 2026-04-13, p=0.112) | none (2023-07-31 to 2026-04-13, p=0.184) | False | False |  |
| 154 | India | INDA | XLE | 2650 | none (b=0.0075, ic=0.012, p=0.739) | negative (b=-0.0653, ic=-0.062, p=0.034) | 0/0 | 0/24 | none (2023-07-31 to 2026-04-22, p=0.154) | none (2023-07-31 to 2026-04-22, p=0.586) | False | False | alignment |
| 155 | India | INDA | IYT | 2650 | none (b=-0.0032, ic=-0.004, p=0.926) | none (b=-0.1171, ic=-0.095, p=0.057) | 0/0 | 0/24 | none (2023-07-31 to 2026-04-22, p=0.603) | none (2023-07-31 to 2026-04-22, p=0.627) | False | False | alignment |
| 156 | Japan | DXJ | XLF | 3763 | positive (b=0.1264, ic=0.179, p=1.76e-07) | none (b=-0.0534, ic=-0.060, p=0.0833) | 55/0 | 0/23 | positive (2023-08-22 to 2026-04-22, p=0.0107) | none (2023-08-22 to 2026-04-22, p=0.274) | False | False |  |
| 157 | Japan | DXJ | KBE | 3763 | positive (b=0.0800, ic=0.136, p=3e-06) | none (b=-0.0442, ic=-0.059, p=0.0547) | 35/0 | 0/23 | none (2023-08-22 to 2026-04-22, p=0.0562) | none (2023-08-22 to 2026-04-22, p=0.466) | False | False |  |
| 158 | ChinaHK | EWH | XME | 3767 | none (b=-0.0180, ic=-0.034, p=0.22) | negative (b=-0.0747, ic=-0.101, p=0.000924) | 9/1 | 0/23 | none (2023-08-02 to 2026-04-15, p=0.932) | none (2023-08-02 to 2026-04-15, p=0.323) | False | False |  |
| 159 | ChinaHK | ASHR | IGV | 2362 | none (b=-0.0338, ic=-0.044, p=0.0575) | negative (b=-0.0852, ic=-0.066, p=0.0054) | 0/2 | 0/23 | none (2023-07-31 to 2026-04-13, p=0.315) | none (2023-07-31 to 2026-04-13, p=0.255) | False | False |  |
| 160 | ChinaHK | ASHR | SOXX | 2362 | none (b=-0.0293, ic=-0.045, p=0.0839) | negative (b=-0.0646, ic=-0.059, p=0.0116) | 0/1 | 0/23 | none (2023-07-31 to 2026-04-13, p=0.155) | none (2023-07-31 to 2026-04-13, p=0.247) | False | False |  |
| 161 | ChinaHK | ASHR | COPX | 2362 | none (b=-0.0116, ic=-0.018, p=0.446) | negative (b=-0.0569, ic=-0.052, p=0.0283) | 0/1 | 0/23 | none (2023-07-31 to 2026-04-13, p=0.868) | none (2023-07-31 to 2026-04-13, p=0.754) | False | False |  |
| 162 | ChinaHK | EWH | FTXG | 1807 | none (b=-0.0264, ic=-0.023, p=0.367) | negative (b=-0.0867, ic=-0.065, p=0.0356) | 0/1 | 0/23 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.476) | False | False |  |
| 163 | India | INDA | PICK | 2650 | none (b=0.0142, ic=0.020, p=0.532) | negative (b=-0.0779, ic=-0.066, p=0.0256) | 0/0 | 0/23 | none (2023-07-31 to 2026-04-22, p=0.69) | none (2023-07-31 to 2026-04-22, p=0.437) | False | False | alignment |
| 164 | Japan | EWJ | XRT | 3760 | positive (b=0.1400, ic=0.191, p=4.05e-09) | none (b=-0.0352, ic=-0.041, p=0.153) | 75/0 | 0/22 | positive (2023-08-28 to 2026-04-29, p=0.00742) | none (2023-08-28 to 2026-04-29, p=0.196) | False | False |  |
| 165 | Japan | DXJ | XLY | 3763 | positive (b=0.1895, ic=0.211, p=2.75e-10) | none (b=-0.0453, ic=-0.040, p=0.202) | 74/0 | 0/22 | positive (2023-08-22 to 2026-04-22, p=0.00624) | none (2023-08-22 to 2026-04-22, p=0.075) | False | False |  |
| 166 | Japan | DXJ | PBJ | 3763 | positive (b=0.1793, ic=0.153, p=1.65e-05) | none (b=-0.0570, ic=-0.038, p=0.219) | 36/0 | 0/22 | none (2023-08-22 to 2026-04-22, p=0.1) | none (2023-08-22 to 2026-04-22, p=0.186) | False | False |  |
| 167 | ChinaHK | ASHR | SKYY | 2362 | none (b=-0.0346, ic=-0.046, p=0.0541) | negative (b=-0.0662, ic=-0.052, p=0.0138) | 0/13 | 0/22 | none (2023-07-31 to 2026-04-13, p=0.353) | none (2023-07-31 to 2026-04-13, p=0.271) | False | False |  |
| 168 | Japan | DXJ | XLP | 3763 | none (b=0.0731, ic=0.054, p=0.132) | negative (b=-0.1041, ic=-0.060, p=0.0445) | 5/0 | 0/22 | none (2023-08-22 to 2026-04-22, p=0.566) | none (2023-08-22 to 2026-04-22, p=0.232) | False | False |  |
| 169 | Japan | DXJ | SOXX | 3763 | positive (b=0.1342, ic=0.200, p=3.38e-10) | negative (b=-0.0474, ic=-0.055, p=0.0471) | 79/0 | 0/21 | positive (2023-08-22 to 2026-04-22, p=4.04e-05) | none (2023-08-22 to 2026-04-22, p=0.222) | False | False |  |
| 170 | India | EPI | OIH | 3390 | positive (b=0.0424, ic=0.079, p=0.00416) | negative (b=-0.0828, ic=-0.101, p=0.000309) | 20/0 | 0/21 | none (2023-07-20 to 2026-04-14, p=0.557) | none (2023-07-20 to 2026-04-14, p=0.71) | False | False | alignment |
| 171 | ChinaHK | ASHR | ITA | 2362 | none (b=-0.0405, ic=-0.045, p=0.123) | none (b=-0.0722, ic=-0.047, p=0.0511) | 0/9 | 4/17 | none (2023-07-31 to 2026-04-13, p=0.789) | positive (2023-07-31 to 2026-04-13, p=0.0232) | False | False |  |
| 172 | ChinaHK | EWH | TAN | 3422 | none (b=-0.0233, ic=-0.050, p=0.0792) | negative (b=-0.0524, ic=-0.083, p=0.0113) | 0/6 | 2/19 | none (2023-07-12 to 2026-03-23, p=0.616) | none (2023-07-12 to 2026-03-23, p=0.277) | False | False |  |
| 173 | ChinaHK | ASHR | CARZ | 2362 | none (b=-0.0464, ic=-0.048, p=0.0637) | negative (b=-0.1090, ic=-0.067, p=0.00988) | 0/5 | 0/21 | none (2023-07-31 to 2026-04-13, p=0.415) | none (2023-07-31 to 2026-04-13, p=0.408) | False | False |  |
| 174 | ChinaHK | ASHR | HACK | 2169 | none (b=-0.0245, ic=-0.029, p=0.206) | none (b=-0.0601, ic=-0.043, p=0.0557) | 0/3 | 0/21 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.468) | False | False |  |
| 175 | India | INDA | XLY | 2650 | none (b=0.0155, ic=0.018, p=0.524) | none (b=-0.0673, ic=-0.049, p=0.0813) | 0/0 | 0/21 | none (2023-07-31 to 2026-04-22, p=0.337) | none (2023-07-31 to 2026-04-22, p=0.0691) | False | False | alignment |
| 176 | Japan | DXJ | ITA | 3763 | positive (b=0.1590, ic=0.175, p=2.9e-08) | none (b=-0.0396, ic=-0.034, p=0.265) | 80/0 | 0/20 | positive (2023-08-22 to 2026-04-22, p=0.00261) | none (2023-08-22 to 2026-04-22, p=0.409) | False | False |  |
| 177 | Taiwan | EWT | SKYY | 2739 | positive (b=0.0739, ic=0.121, p=0.00016) | negative (b=-0.0763, ic=-0.076, p=0.00991) | 49/0 | 0/20 | positive (2023-06-28 to 2026-04-14, p=0.00476) | negative (2023-06-28 to 2026-04-14, p=0.0483) | False | False |  |
| 178 | ChinaHK | ASHR | TAN | 2362 | none (b=-0.0183, ic=-0.035, p=0.14) | none (b=-0.0387, ic=-0.044, p=0.0748) | 0/5 | 0/20 | none (2023-07-31 to 2026-04-13, p=0.741) | negative (2023-07-31 to 2026-04-13, p=0.016) | False | False |  |
| 179 | India | INDA | IBB | 2650 | none (b=-0.0130, ic=-0.020, p=0.448) | negative (b=-0.0681, ic=-0.066, p=0.0134) | 0/1 | 0/20 | none (2023-07-31 to 2026-04-22, p=0.438) | none (2023-07-31 to 2026-04-22, p=0.207) | False | False | alignment |
| 180 | India | INDA | IGV | 2650 | none (b=-0.0012, ic=-0.002, p=0.943) | negative (b=-0.0945, ic=-0.086, p=0.0228) | 0/0 | 0/20 | none (2023-07-31 to 2026-04-22, p=0.511) | none (2023-07-31 to 2026-04-22, p=0.0957) | False | False | alignment |
| 181 | Japan | EWJ | MOO | 3528 | positive (b=0.1544, ic=0.174, p=8.73e-08) | negative (b=-0.0896, ic=-0.086, p=0.0109) | 36/0 | 0/19 | positive (2023-08-29 to 2026-04-30, p=0.0244) | none (2023-08-29 to 2026-04-30, p=0.207) | False | False |  |
| 182 | Taiwan | EWT | XRT | 3688 | none (b=-0.0008, ic=-0.001, p=0.961) | negative (b=-0.0683, ic=-0.064, p=0.0169) | 54/35 | 0/18 | positive (2023-06-15 to 2026-04-07, p=0.00035) | none (2023-06-15 to 2026-04-07, p=0.0795) | False | False |  |
| 183 | Japan | DXJ | XLI | 3763 | positive (b=0.1771, ic=0.178, p=2.09e-07) | none (b=-0.0549, ic=-0.043, p=0.154) | 59/0 | 0/18 | positive (2023-08-22 to 2026-04-22, p=0.00116) | none (2023-08-22 to 2026-04-22, p=0.372) | False | False |  |
| 184 | Korea | EWY | HACK | 2134 | none (b=-0.0423, ic=-0.057, p=0.105) | none (b=-0.0786, ic=-0.060, p=0.0608) | 0/23 | 0/18 | none (2023-07-06 to 2026-04-07, p=0.655) | none (2023-07-06 to 2026-04-07, p=0.16) | False | False |  |
| 185 | ChinaHK | ASHR | PICK | 2362 | none (b=-0.0112, ic=-0.013, p=0.585) | negative (b=-0.0887, ic=-0.061, p=0.0104) | 0/8 | 0/18 | none (2023-07-31 to 2026-04-13, p=0.991) | none (2023-07-31 to 2026-04-13, p=0.652) | False | False |  |
| 186 | India | EPI | SKYY | 2757 | none (b=0.0111, ic=0.017, p=0.518) | none (b=-0.0448, ic=-0.041, p=0.114) | 0/0 | 0/18 | none (2023-07-26 to 2026-04-20, p=0.753) | none (2023-07-26 to 2026-04-20, p=0.435) | False | False | alignment |
| 187 | India | INDA | CARZ | 2650 | none (b=0.0216, ic=0.025, p=0.373) | none (b=-0.0900, ic=-0.064, p=0.0756) | 0/0 | 0/18 | none (2023-07-31 to 2026-04-22, p=0.194) | none (2023-07-31 to 2026-04-22, p=0.91) | False | False | alignment |
| 188 | Taiwan | EWT | MOO | 3463 | none (b=-0.0254, ic=-0.035, p=0.299) | negative (b=-0.1501, ic=-0.118, p=0.000482) | 74/20 | 0/17 | positive (2023-06-06 to 2026-03-25, p=0.000398) | none (2023-06-06 to 2026-03-25, p=0.151) | False | False |  |
| 189 | ChinaHK | ASHR | XRT | 2362 | none (b=-0.0357, ic=-0.048, p=0.0544) | negative (b=-0.0663, ic=-0.052, p=0.0159) | 0/24 | 0/17 | none (2023-07-31 to 2026-04-13, p=0.483) | none (2023-07-31 to 2026-04-13, p=0.275) | False | False |  |
| 190 | Korea | KORU | SMH | 2429 | none (b=-0.0270, ic=-0.045, p=0.125) | none (b=-0.1587, ic=-0.051, p=0.0812) | 0/17 | 7/10 | none (2023-07-05 to 2026-04-06, p=0.558) | negative (2023-07-05 to 2026-04-06, p=0.0201) | False | False |  |
| 191 | Taiwan | EWT | PICK | 2630 | positive (b=0.1048, ic=0.156, p=4.38e-07) | negative (b=-0.0856, ic=-0.079, p=0.0111) | 66/0 | 0/16 | positive (2023-07-10 to 2026-04-21, p=5.15e-06) | none (2023-07-10 to 2026-04-21, p=0.129) | False | False |  |
| 192 | Japan | DXJ | TAN | 3412 | positive (b=0.0857, ic=0.180, p=2e-09) | none (b=-0.0192, ic=-0.031, p=0.256) | 56/0 | 1/15 | positive (2023-08-09 to 2026-04-13, p=0.00376) | none (2023-08-09 to 2026-04-13, p=0.171) | False | False |  |
| 193 | Japan | DXJ | MOO | 3528 | positive (b=0.1544, ic=0.174, p=8.73e-08) | negative (b=-0.0643, ic=-0.057, p=0.0454) | 36/0 | 0/16 | positive (2023-08-29 to 2026-04-30, p=0.0244) | none (2023-08-29 to 2026-04-30, p=0.396) | False | False |  |
| 194 | ChinaHK | FXI | PBJ | 3959 | none (b=-0.0161, ic=-0.014, p=0.637) | none (b=-0.1369, ic=-0.061, p=0.067) | 0/14 | 0/16 | none (2023-07-27 to 2026-04-09, p=0.711) | none (2023-07-27 to 2026-04-09, p=0.641) | False | False |  |
| 195 | India | EPI | REMX | 2885 | none (b=0.0191, ic=0.032, p=0.275) | none (b=-0.0427, ic=-0.045, p=0.182) | 14/0 | 0/16 | none (2023-07-24 to 2026-04-15, p=0.535) | none (2023-07-24 to 2026-04-15, p=0.209) | False | False | alignment |
| 196 | India | INDA | REMX | 2650 | none (b=0.0146, ic=0.025, p=0.441) | none (b=-0.0569, ic=-0.059, p=0.157) | 11/0 | 0/16 | none (2023-07-31 to 2026-04-22, p=0.69) | none (2023-07-31 to 2026-04-22, p=0.228) | False | False | alignment |
| 197 | ChinaHK | ASHR | ICLN | 2362 | none (b=-0.0203, ic=-0.025, p=0.335) | none (b=-0.0523, ic=-0.038, p=0.116) | 0/6 | 0/16 | none (2023-07-31 to 2026-04-13, p=0.467) | none (2023-07-31 to 2026-04-13, p=0.356) | False | False |  |
| 198 | India | INDA | SMH | 2650 | none (b=0.0029, ic=0.005, p=0.855) | none (b=-0.0520, ic=-0.053, p=0.0727) | 4/0 | 0/16 | none (2023-07-31 to 2026-04-22, p=0.83) | none (2023-07-31 to 2026-04-22, p=0.388) | False | False | alignment |
| 199 | India | EPI | PICK | 2651 | none (b=0.0145, ic=0.020, p=0.525) | negative (b=-0.0676, ic=-0.058, p=0.049) | 0/0 | 0/16 | none (2023-07-27 to 2026-04-21, p=0.685) | none (2023-07-27 to 2026-04-21, p=0.503) | False | False | alignment |
| 200 | India | EPI | HACK | 2140 | none (b=0.0037, ic=0.005, p=0.876) | none (b=-0.0545, ic=-0.051, p=0.144) | 0/0 | 0/16 | none (2023-06-29 to 2026-03-19, p=0.661) | none (2023-06-29 to 2026-03-19, p=0.7) | False | False | alignment |
| 201 | Taiwan | EWT | TAN | 3354 | none (b=-0.0004, ic=-0.001, p=0.97) | negative (b=-0.0534, ic=-0.079, p=0.00746) | 63/12 | 5/10 | positive (2023-06-13 to 2026-04-01, p=0.000107) | none (2023-06-13 to 2026-04-01, p=0.233) | False | False |  |
| 202 | Japan | DXJ | ICLN | 3374 | positive (b=0.1301, ic=0.229, p=7.39e-11) | none (b=-0.0157, ic=-0.022, p=0.598) | 50/0 | 0/15 | positive (2023-08-02 to 2026-04-06, p=0.00103) | none (2023-08-02 to 2026-04-06, p=0.156) | False | False |  |
| 203 | Korea | EWY | XRT | 3713 | negative (b=-0.0442, ic=-0.065, p=0.0217) | none (b=-0.0438, ic=-0.033, p=0.246) | 3/44 | 0/15 | none (2023-06-27 to 2026-03-30, p=0.161) | none (2023-06-27 to 2026-03-30, p=0.231) | False | False |  |
| 204 | Korea | KORU | XBI | 2429 | none (b=-0.0178, ic=-0.038, p=0.104) | none (b=-0.1004, ic=-0.041, p=0.0876) | 2/37 | 0/15 | positive (2023-07-05 to 2026-04-06, p=0.0317) | none (2023-07-05 to 2026-04-06, p=0.268) | False | False |  |
| 205 | Japan | DXJ | CARZ | 2835 | positive (b=0.1248, ic=0.133, p=0.00103) | negative (b=-0.1128, ic=-0.085, p=0.0156) | 38/0 | 0/15 | positive (2023-08-29 to 2026-04-30, p=0.000169) | none (2023-08-29 to 2026-04-30, p=0.101) | False | False |  |
| 206 | ChinaHK | EWH | XRT | 3767 | none (b=-0.0227, ic=-0.031, p=0.173) | negative (b=-0.0629, ic=-0.062, p=0.0144) | 0/25 | 0/15 | none (2023-08-02 to 2026-04-15, p=0.495) | none (2023-08-02 to 2026-04-15, p=0.227) | False | False |  |
| 207 | India | EPI | MOO | 3390 | positive (b=0.1480, ic=0.161, p=9.16e-06) | negative (b=-0.1145, ic=-0.081, p=0.0242) | 19/0 | 0/15 | none (2023-07-20 to 2026-04-14, p=0.105) | none (2023-07-20 to 2026-04-14, p=0.38) | False | False | alignment |
| 208 | India | EPI | XBI | 3390 | positive (b=0.0557, ic=0.093, p=3e-05) | negative (b=-0.0493, ic=-0.054, p=0.0142) | 15/3 | 0/15 | none (2023-07-20 to 2026-04-14, p=0.0689) | none (2023-07-20 to 2026-04-14, p=0.0953) | False | False | alignment |
| 209 | India | INDA | SKYY | 2650 | none (b=0.0094, ic=0.014, p=0.596) | none (b=-0.0427, ic=-0.039, p=0.149) | 0/0 | 0/15 | none (2023-07-31 to 2026-04-22, p=0.763) | none (2023-07-31 to 2026-04-22, p=0.354) | False | False | alignment |
| 210 | Japan | DXJ | XBI | 3763 | positive (b=0.0804, ic=0.130, p=2.52e-06) | negative (b=-0.0473, ic=-0.060, p=0.00945) | 55/0 | 0/14 | positive (2023-08-22 to 2026-04-22, p=0.01) | none (2023-08-22 to 2026-04-22, p=0.103) | False | False |  |
| 211 | Korea | KORU | XAR | 2429 | none (b=-0.0192, ic=-0.026, p=0.358) | none (b=-0.1532, ic=-0.039, p=0.16) | 0/32 | 0/14 | none (2023-07-05 to 2026-04-06, p=0.118) | none (2023-07-05 to 2026-04-06, p=0.495) | False | False |  |
| 212 | India | EPI | PBJ | 3390 | positive (b=0.1107, ic=0.093, p=0.0128) | none (b=-0.1159, ic=-0.063, p=0.0715) | 19/4 | 0/14 | none (2023-07-20 to 2026-04-14, p=0.567) | none (2023-07-20 to 2026-04-14, p=0.12) | False | False | alignment |
| 213 | Korea | KORU | HACK | 2134 | none (b=-0.0423, ic=-0.057, p=0.105) | none (b=-0.1973, ic=-0.051, p=0.114) | 0/23 | 0/14 | none (2023-07-06 to 2026-04-07, p=0.655) | none (2023-07-06 to 2026-04-07, p=0.186) | False | False |  |
| 214 | Korea | FLKR | IGV | 1555 | none (b=-0.0442, ic=-0.066, p=0.101) | negative (b=-0.0809, ic=-0.072, p=0.0436) | 0/8 | 0/14 | none (2023-07-27 to 2026-04-28, p=0.838) | none (2023-07-27 to 2026-04-28, p=0.124) | False | False |  |
| 215 | India | INDA | COPX | 2650 | none (b=0.0286, ic=0.051, p=0.0607) | none (b=-0.0525, ic=-0.058, p=0.0878) | 6/0 | 0/14 | none (2023-07-31 to 2026-04-22, p=0.308) | none (2023-07-31 to 2026-04-22, p=0.722) | False | False | alignment |
| 216 | Korea | EWY | TAN | 3379 | negative (b=-0.0269, ic=-0.061, p=0.0256) | none (b=-0.0532, ic=-0.062, p=0.0578) | 11/20 | 9/4 | positive (2023-06-22 to 2026-03-25, p=0.0449) | none (2023-06-22 to 2026-03-25, p=0.188) | False | False |  |
| 217 | ChinaHK | ASHR | REMX | 2362 | none (b=-0.0282, ic=-0.041, p=0.175) | negative (b=-0.0702, ic=-0.061, p=0.0227) | 0/6 | 0/13 | none (2023-07-31 to 2026-04-13, p=0.544) | none (2023-07-31 to 2026-04-13, p=0.212) | False | False |  |
| 218 | ChinaHK | ASHR | FTXG | 1807 | none (b=-0.0264, ic=-0.023, p=0.367) | negative (b=-0.1096, ic=-0.067, p=0.0141) | 0/1 | 0/13 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.823) | False | False |  |
| 219 | ChinaHK | FXI | DRIV | 1516 | none (b=-0.0456, ic=-0.053, p=0.138) | none (b=-0.0842, ic=-0.060, p=0.0597) | 0/0 | 0/13 | none (2023-08-09 to 2026-04-22, p=0.507) | negative (2023-08-09 to 2026-04-22, p=0.0421) | False | False |  |
| 220 | Korea | EWY | SMH | 4840 | negative (b=-0.0653, ic=-0.108, p=3.32e-07) | none (b=-0.0261, ic=-0.024, p=0.301) | 0/99 | 0/12 | none (2023-07-12 to 2026-04-13, p=0.551) | negative (2023-07-12 to 2026-04-13, p=0.03) | False | False |  |
| 221 | Japan | DXJ | IYT | 3763 | positive (b=0.1478, ic=0.183, p=6.93e-10) | none (b=-0.0585, ic=-0.057, p=0.0552) | 58/0 | 0/12 | positive (2023-08-22 to 2026-04-22, p=0.0033) | none (2023-08-22 to 2026-04-22, p=0.643) | False | False |  |
| 222 | India | EPI | XRT | 3390 | positive (b=0.1278, ic=0.173, p=1.45e-08) | none (b=-0.0436, ic=-0.038, p=0.165) | 20/0 | 0/12 | none (2023-07-20 to 2026-04-14, p=0.42) | none (2023-07-20 to 2026-04-14, p=0.196) | False | False | alignment |
| 223 | Korea | KORU | SOXX | 2429 | none (b=-0.0202, ic=-0.035, p=0.257) | none (b=-0.1424, ic=-0.047, p=0.106) | 0/14 | 4/8 | none (2023-07-05 to 2026-04-06, p=0.301) | negative (2023-07-05 to 2026-04-06, p=0.0196) | False | False |  |
| 224 | India | INDA | XBI | 2650 | none (b=0.0033, ic=0.007, p=0.773) | none (b=-0.0298, ic=-0.040, p=0.0948) | 0/3 | 0/12 | none (2023-07-31 to 2026-04-22, p=0.0628) | none (2023-07-31 to 2026-04-22, p=0.159) | False | False | alignment |
| 225 | India | INDA | MOO | 2650 | none (b=0.0227, ic=0.021, p=0.528) | negative (b=-0.1215, ic=-0.070, p=0.0236) | 1/0 | 0/12 | none (2023-07-31 to 2026-04-22, p=0.0686) | none (2023-07-31 to 2026-04-22, p=0.439) | False | False | alignment |
| 226 | ChinaHK | ASHR | IBB | 2362 | none (b=-0.0229, ic=-0.031, p=0.179) | negative (b=-0.0688, ic=-0.055, p=0.0154) | 0/1 | 0/12 | none (2023-07-31 to 2026-04-13, p=0.623) | none (2023-07-31 to 2026-04-13, p=0.214) | False | False |  |
| 227 | Korea | KORU | XLY | 2429 | none (b=-0.0458, ic=-0.054, p=0.0685) | none (b=-0.2097, ic=-0.047, p=0.103) | 0/45 | 0/11 | none (2023-07-05 to 2026-04-06, p=0.426) | none (2023-07-05 to 2026-04-06, p=0.11) | False | False |  |
| 228 | Korea | KORU | XRT | 2429 | none (b=-0.0166, ic=-0.025, p=0.391) | none (b=-0.1182, ic=-0.034, p=0.218) | 4/30 | 0/11 | none (2023-07-05 to 2026-04-06, p=0.127) | none (2023-07-05 to 2026-04-06, p=0.317) | False | False |  |
| 229 | ChinaHK | EWH | ICLN | 3383 | none (b=-0.0262, ic=-0.047, p=0.258) | none (b=-0.0391, ic=-0.052, p=0.295) | 1/8 | 1/10 | none (2023-08-14 to 2026-04-27, p=0.592) | none (2023-08-14 to 2026-04-27, p=0.916) | False | False |  |
| 230 | India | INDA | ICLN | 2650 | none (b=0.0283, ic=0.042, p=0.177) | none (b=-0.0219, ic=-0.020, p=0.556) | 9/0 | 0/11 | none (2023-07-31 to 2026-04-22, p=0.104) | none (2023-07-31 to 2026-04-22, p=0.561) | False | False | alignment |
| 231 | ChinaHK | FXI | TAN | 3422 | none (b=-0.0233, ic=-0.050, p=0.0792) | negative (b=-0.0761, ic=-0.086, p=0.006) | 0/6 | 0/11 | none (2023-07-12 to 2026-03-23, p=0.616) | none (2023-07-12 to 2026-03-23, p=0.0769) | False | False |  |
| 232 | India | INDA | SOXX | 2650 | none (b=0.0077, ic=0.013, p=0.62) | none (b=-0.0524, ic=-0.056, p=0.0839) | 6/0 | 0/11 | none (2023-07-31 to 2026-04-22, p=0.45) | none (2023-07-31 to 2026-04-22, p=0.659) | False | False | alignment |
| 233 | ChinaHK | EWH | MOO | 3535 | none (b=-0.0266, ic=-0.030, p=0.341) | negative (b=-0.1204, ic=-0.099, p=0.00772) | 2/0 | 0/11 | none (2023-08-03 to 2026-04-16, p=0.708) | none (2023-08-03 to 2026-04-16, p=0.8) | False | False |  |
| 234 | Korea | FLKR | FTXG | 1555 | none (b=0.0112, ic=0.010, p=0.824) | negative (b=-0.1765, ic=-0.098, p=0.00992) | 2/0 | 0/11 | none (2023-07-27 to 2026-04-28, p=0.06) | none (2023-07-27 to 2026-04-28, p=0.373) | False | False |  |
| 235 | India | INDA | HACK | 2140 | none (b=0.0037, ic=0.005, p=0.876) | none (b=-0.0517, ic=-0.047, p=0.169) | 0/0 | 0/11 | none (2023-06-29 to 2026-03-19, p=0.661) | none (2023-06-29 to 2026-03-19, p=0.581) | False | False | alignment |
| 236 | Taiwan | EWT | HACK | 2113 | positive (b=0.0987, ic=0.148, p=3.4e-05) | negative (b=-0.0946, ic=-0.088, p=0.00939) | 52/0 | 0/10 | positive (2023-06-15 to 2026-04-07, p=0.0087) | negative (2023-06-15 to 2026-04-07, p=0.0322) | False | False |  |
| 237 | Korea | KORU | XLI | 2429 | negative (b=-0.0557, ic=-0.058, p=0.0457) | none (b=-0.2829, ic=-0.056, p=0.06) | 2/42 | 0/10 | none (2023-07-05 to 2026-04-06, p=0.187) | none (2023-07-05 to 2026-04-06, p=0.155) | False | False |  |
| 238 | India | EPI | ICLN | 3327 | positive (b=0.0921, ic=0.160, p=0.00539) | none (b=-0.0289, ic=-0.033, p=0.519) | 22/0 | 0/10 | none (2023-07-20 to 2026-04-14, p=0.147) | none (2023-07-20 to 2026-04-14, p=0.507) | False | False | alignment |
| 239 | Korea | KORU | CARZ | 2429 | none (b=-0.0337, ic=-0.040, p=0.226) | none (b=-0.2500, ic=-0.056, p=0.0511) | 0/16 | 0/10 | none (2023-07-05 to 2026-04-06, p=0.461) | negative (2023-07-05 to 2026-04-06, p=0.00453) | False | False |  |
| 240 | ChinaHK | EWH | PBJ | 3959 | none (b=-0.0161, ic=-0.014, p=0.637) | none (b=-0.0820, ic=-0.051, p=0.125) | 0/14 | 0/10 | none (2023-07-27 to 2026-04-09, p=0.711) | none (2023-07-27 to 2026-04-09, p=0.752) | False | False |  |
| 241 | Korea | FLKR | ICLN | 1555 | none (b=0.0028, ic=0.004, p=0.916) | none (b=-0.0542, ic=-0.043, p=0.241) | 12/0 | 10/0 | positive (2023-07-27 to 2026-04-28, p=0.026) | none (2023-07-27 to 2026-04-28, p=0.0702) | False | False |  |
| 242 | Korea | KORU | TAN | 2429 | none (b=-0.0020, ic=-0.004, p=0.839) | none (b=-0.0265, ic=-0.011, p=0.652) | 10/0 | 9/1 | positive (2023-07-05 to 2026-04-06, p=0.0255) | none (2023-07-05 to 2026-04-06, p=0.187) | False | False |  |
| 243 | ChinaHK | ASHR | XBI | 2362 | none (b=-0.0166, ic=-0.031, p=0.158) | none (b=-0.0365, ic=-0.041, p=0.0642) | 0/0 | 0/10 | none (2023-07-31 to 2026-04-13, p=0.401) | none (2023-07-31 to 2026-04-13, p=0.333) | False | False |  |
| 244 | Korea | EWY | ICLN | 3341 | none (b=-0.0085, ic=-0.016, p=0.797) | none (b=-0.0367, ic=-0.036, p=0.479) | 12/20 | 9/0 | positive (2023-07-26 to 2026-04-27, p=0.024) | none (2023-07-26 to 2026-04-27, p=0.0716) | False | False |  |
| 245 | Japan | DXJ | SKYY | 2804 | positive (b=0.0841, ic=0.118, p=0.000881) | negative (b=-0.0732, ic=-0.073, p=0.0142) | 32/0 | 0/9 | positive (2023-08-08 to 2026-04-09, p=0.00537) | none (2023-08-08 to 2026-04-09, p=0.0873) | False | False |  |
| 246 | Japan | EWJ | REMX | 2930 | positive (b=0.0528, ic=0.083, p=0.00512) | negative (b=-0.0537, ic=-0.070, p=0.0136) | 30/0 | 0/9 | positive (2023-08-08 to 2026-04-09, p=0.0166) | none (2023-08-08 to 2026-04-09, p=0.155) | False | False |  |
| 247 | Korea | KORU | XLE | 2429 | none (b=0.0117, ic=0.018, p=0.663) | none (b=-0.1209, ic=-0.035, p=0.232) | 4/20 | 0/9 | positive (2023-07-05 to 2026-04-06, p=0.0154) | none (2023-07-05 to 2026-04-06, p=0.185) | False | False |  |
| 248 | Korea | KORU | XLF | 2429 | none (b=-0.0346, ic=-0.038, p=0.234) | none (b=-0.2651, ic=-0.056, p=0.0628) | 0/21 | 0/9 | none (2023-07-05 to 2026-04-06, p=0.571) | none (2023-07-05 to 2026-04-06, p=0.163) | False | False |  |
| 249 | Korea | FLKR | TAN | 1555 | none (b=0.0009, ic=0.002, p=0.948) | none (b=-0.0261, ic=-0.031, p=0.348) | 12/0 | 9/0 | positive (2023-07-27 to 2026-04-28, p=0.0403) | none (2023-07-27 to 2026-04-28, p=0.0799) | False | False |  |
| 250 | India | EPI | CARZ | 2788 | none (b=0.0195, ic=0.022, p=0.415) | none (b=-0.0830, ic=-0.057, p=0.0539) | 0/0 | 0/9 | none (2023-07-10 to 2026-03-26, p=0.0872) | none (2023-07-10 to 2026-03-26, p=0.759) | False | False | alignment |
| 251 | Taiwan | EWT | PBJ | 3876 | none (b=-0.0290, ic=-0.030, p=0.356) | negative (b=-0.1164, ic=-0.068, p=0.0261) | 23/36 | 0/8 | positive (2023-06-20 to 2026-04-08, p=0.00483) | none (2023-06-20 to 2026-04-08, p=0.247) | False | False |  |
| 252 | Japan | DXJ | HACK | 2160 | positive (b=0.0946, ic=0.126, p=0.00323) | negative (b=-0.0761, ic=-0.071, p=0.0383) | 36/0 | 0/8 | positive (2023-07-26 to 2026-03-26, p=0.0145) | none (2023-07-26 to 2026-03-26, p=0.0751) | False | False |  |
| 253 | Korea | KORU | ITA | 2429 | none (b=-0.0256, ic=-0.032, p=0.285) | none (b=-0.1345, ic=-0.032, p=0.258) | 0/34 | 0/8 | none (2023-07-05 to 2026-04-06, p=0.184) | none (2023-07-05 to 2026-04-06, p=0.481) | False | False |  |
| 254 | Korea | KORU | KBE | 2429 | none (b=-0.0238, ic=-0.038, p=0.276) | none (b=-0.1603, ic=-0.048, p=0.103) | 0/25 | 0/8 | none (2023-07-05 to 2026-04-06, p=0.944) | none (2023-07-05 to 2026-04-06, p=0.275) | False | False |  |
| 255 | Korea | KORU | KRE | 2429 | none (b=-0.0273, ic=-0.047, p=0.126) | none (b=-0.1611, ic=-0.052, p=0.0717) | 0/21 | 0/8 | none (2023-07-05 to 2026-04-06, p=0.963) | none (2023-07-05 to 2026-04-06, p=0.35) | False | False |  |
| 256 | Korea | FLKR | XLP | 1555 | none (b=-0.0922, ic=-0.074, p=0.121) | none (b=-0.1594, ic=-0.076, p=0.0672) | 2/19 | 0/8 | none (2023-07-27 to 2026-04-28, p=0.0626) | none (2023-07-27 to 2026-04-28, p=0.938) | False | False |  |
| 257 | ChinaHK | FXI | HACK | 2169 | none (b=-0.0245, ic=-0.029, p=0.206) | none (b=-0.0558, ic=-0.040, p=0.089) | 0/3 | 0/8 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.419) | False | False |  |
| 258 | Korea | FLKR | CARZ | 1555 | none (b=-0.0343, ic=-0.039, p=0.319) | negative (b=-0.1297, ic=-0.088, p=0.0122) | 0/3 | 0/8 | none (2023-07-27 to 2026-04-28, p=0.523) | negative (2023-07-27 to 2026-04-28, p=0.00212) | False | False |  |
| 259 | Korea | EWY | PBJ | 3906 | negative (b=-0.0940, ic=-0.086, p=0.00423) | none (b=-0.0933, ic=-0.044, p=0.24) | 2/67 | 0/7 | none (2023-07-31 to 2026-04-29, p=0.0695) | none (2023-07-31 to 2026-04-29, p=0.329) | False | False |  |
| 260 | India | EPI | XME | 3390 | positive (b=0.0490, ic=0.090, p=0.00176) | negative (b=-0.0680, ic=-0.082, p=0.00406) | 18/0 | 0/7 | none (2023-07-20 to 2026-04-14, p=0.842) | none (2023-07-20 to 2026-04-14, p=0.514) | False | False | alignment |
| 261 | India | EPI | COPX | 2991 | positive (b=0.0371, ic=0.067, p=0.00711) | none (b=-0.0182, ic=-0.020, p=0.461) | 6/0 | 0/7 | none (2023-07-20 to 2026-04-14, p=0.333) | none (2023-07-20 to 2026-04-14, p=0.95) | False | False | alignment |
| 262 | India | INDA | PBJ | 2650 | none (b=-0.0510, ic=-0.047, p=0.266) | none (b=-0.1120, ic=-0.063, p=0.0561) | 0/3 | 0/7 | none (2023-07-31 to 2026-04-22, p=0.425) | none (2023-07-31 to 2026-04-22, p=0.241) | False | False | alignment |
| 263 | Taiwan | EWT | REMX | 2869 | positive (b=0.0694, ic=0.129, p=1.86e-05) | none (b=-0.0538, ic=-0.061, p=0.0577) | 53/0 | 0/6 | positive (2023-06-15 to 2026-04-07, p=0.000803) | none (2023-06-15 to 2026-04-07, p=0.188) | False | False |  |
| 264 | Japan | EWJ | SKYY | 2804 | positive (b=0.0841, ic=0.118, p=0.000881) | none (b=-0.0384, ic=-0.045, p=0.111) | 32/0 | 0/6 | positive (2023-08-08 to 2026-04-09, p=0.00537) | none (2023-08-08 to 2026-04-09, p=0.0963) | False | False |  |
| 265 | ChinaHK | ASHR | XME | 2362 | none (b=-0.0047, ic=-0.008, p=0.742) | none (b=-0.0359, ic=-0.036, p=0.125) | 0/2 | 0/6 | none (2023-07-31 to 2026-04-13, p=0.882) | none (2023-07-31 to 2026-04-13, p=0.545) | False | False |  |
| 266 | ChinaHK | FXI | COPX | 3037 | none (b=-0.0048, ic=-0.008, p=0.702) | none (b=-0.0289, ic=-0.027, p=0.231) | 1/0 | 0/6 | none (2023-07-25 to 2026-04-07, p=0.847) | none (2023-07-25 to 2026-04-07, p=0.168) | False | False |  |
| 267 | ChinaHK | FXI | FTXG | 1807 | none (b=-0.0264, ic=-0.023, p=0.367) | negative (b=-0.1079, ic=-0.056, p=0.0493) | 0/1 | 0/6 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.527) | False | False |  |
| 268 | Japan | DXJ | OIH | 3763 | positive (b=0.0960, ic=0.179, p=2.19e-06) | none (b=-0.0172, ic=-0.025, p=0.373) | 70/0 | 4/1 | positive (2023-08-22 to 2026-04-22, p=0.0132) | none (2023-08-22 to 2026-04-22, p=0.681) | False | False |  |
| 269 | Japan | EWJ | CARZ | 2835 | positive (b=0.1248, ic=0.133, p=0.00103) | negative (b=-0.0730, ic=-0.064, p=0.0306) | 38/0 | 0/5 | positive (2023-08-29 to 2026-04-30, p=0.000169) | none (2023-08-29 to 2026-04-30, p=0.14) | False | False |  |
| 270 | Korea | KORU | PBJ | 2429 | none (b=-0.0347, ic=-0.031, p=0.322) | negative (b=-0.3960, ic=-0.068, p=0.0379) | 2/34 | 0/5 | positive (2023-07-05 to 2026-04-06, p=0.0413) | none (2023-07-05 to 2026-04-06, p=0.443) | False | False |  |
| 271 | Korea | EWY | REMX | 2890 | none (b=-0.0289, ic=-0.048, p=0.141) | negative (b=-0.0681, ic=-0.063, p=0.0483) | 2/21 | 0/5 | none (2023-07-06 to 2026-04-07, p=0.323) | none (2023-07-06 to 2026-04-07, p=0.0746) | False | False |  |
| 272 | Japan | EWJ | COPX | 3031 | positive (b=0.0520, ic=0.086, p=0.002) | none (b=-0.0335, ic=-0.047, p=0.107) | 19/0 | 0/5 | positive (2023-08-16 to 2026-04-16, p=0.000584) | none (2023-08-16 to 2026-04-16, p=0.863) | False | False |  |
| 273 | ChinaHK | FXI | REMX | 2935 | none (b=-0.0115, ic=-0.018, p=0.513) | none (b=-0.0512, ic=-0.045, p=0.0783) | 1/7 | 0/5 | none (2023-07-19 to 2026-03-30, p=0.497) | none (2023-07-19 to 2026-03-30, p=0.0818) | False | False |  |
| 274 | India | INDA | XRT | 2650 | none (b=0.0209, ic=0.032, p=0.295) | none (b=-0.0333, ic=-0.031, p=0.289) | 0/0 | 0/5 | none (2023-07-31 to 2026-04-22, p=0.317) | none (2023-07-31 to 2026-04-22, p=0.269) | False | False | alignment |
| 275 | ChinaHK | ASHR | DRIV | 1516 | none (b=-0.0456, ic=-0.053, p=0.138) | none (b=-0.0605, ic=-0.050, p=0.0992) | 0/0 | 0/5 | none (2023-08-09 to 2026-04-22, p=0.507) | none (2023-08-09 to 2026-04-22, p=0.261) | False | False |  |
| 276 | Japan | DXJ | XAR | 2757 | positive (b=0.1061, ic=0.127, p=7.18e-05) | none (b=-0.0385, ic=-0.033, p=0.266) | 49/0 | 0/4 | positive (2023-08-17 to 2026-04-20, p=0.00491) | none (2023-08-17 to 2026-04-20, p=0.269) | False | False |  |
| 277 | ChinaHK | FXI | ICLN | 3383 | none (b=-0.0262, ic=-0.047, p=0.258) | none (b=-0.0613, ic=-0.058, p=0.225) | 1/8 | 0/4 | none (2023-08-14 to 2026-04-27, p=0.592) | none (2023-08-14 to 2026-04-27, p=0.63) | False | False |  |
| 278 | Korea | EWY | FTXG | 1777 | none (b=0.0099, ic=0.009, p=0.838) | negative (b=-0.1562, ic=-0.084, p=0.025) | 2/1 | 0/4 | positive (2023-07-06 to 2026-04-07, p=0.0489) | none (2023-07-06 to 2026-04-07, p=0.309) | False | False |  |
| 279 | Korea | KORU | FTXG | 1777 | none (b=0.0099, ic=0.009, p=0.838) | negative (b=-0.4369, ic=-0.079, p=0.025) | 2/1 | 0/4 | positive (2023-07-06 to 2026-04-07, p=0.0489) | none (2023-07-06 to 2026-04-07, p=0.33) | False | False |  |
| 280 | Korea | KORU | COPX | 2429 | none (b=-0.0028, ic=-0.005, p=0.865) | none (b=-0.0802, ic=-0.027, p=0.368) | 0/0 | 4/0 | none (2023-07-05 to 2026-04-06, p=0.26) | none (2023-07-05 to 2026-04-06, p=0.234) | False | False |  |
| 281 | Japan | DXJ | XLE | 3763 | positive (b=0.1333, ic=0.185, p=1.32e-05) | none (b=-0.0439, ic=-0.048, p=0.146) | 69/0 | 0/3 | none (2023-08-22 to 2026-04-22, p=0.0559) | none (2023-08-22 to 2026-04-22, p=0.619) | False | False |  |
| 282 | Japan | EWJ | XAR | 2757 | positive (b=0.1061, ic=0.127, p=7.18e-05) | none (b=-0.0181, ic=-0.018, p=0.5) | 49/0 | 0/3 | positive (2023-08-17 to 2026-04-20, p=0.00491) | none (2023-08-17 to 2026-04-20, p=0.407) | False | False |  |
| 283 | Japan | DXJ | REMX | 2930 | positive (b=0.0528, ic=0.083, p=0.00512) | negative (b=-0.0563, ic=-0.063, p=0.0424) | 30/0 | 0/3 | positive (2023-08-08 to 2026-04-09, p=0.0166) | none (2023-08-08 to 2026-04-09, p=0.315) | False | False |  |
| 284 | Japan | DXJ | COPX | 3031 | positive (b=0.0520, ic=0.086, p=0.002) | none (b=-0.0354, ic=-0.042, p=0.18) | 19/0 | 0/3 | positive (2023-08-16 to 2026-04-16, p=0.000584) | none (2023-08-16 to 2026-04-16, p=0.774) | False | False |  |
| 285 | ChinaHK | EWH | XAR | 2759 | none (b=-0.0287, ic=-0.033, p=0.115) | none (b=-0.0231, ic=-0.022, p=0.371) | 0/16 | 0/3 | none (2023-08-02 to 2026-04-15, p=0.719) | none (2023-08-02 to 2026-04-15, p=0.804) | False | False |  |
| 286 | ChinaHK | FXI | PICK | 2695 | none (b=-0.0136, ic=-0.017, p=0.454) | negative (b=-0.0806, ic=-0.057, p=0.00866) | 0/10 | 0/3 | none (2023-08-03 to 2026-04-16, p=0.97) | none (2023-08-03 to 2026-04-16, p=0.249) | False | False |  |
| 287 | Korea | KORU | MOO | 2429 | none (b=0.0007, ic=0.001, p=0.983) | none (b=-0.2328, ic=-0.040, p=0.151) | 5/4 | 2/1 | positive (2023-07-05 to 2026-04-06, p=0.000574) | none (2023-07-05 to 2026-04-06, p=0.322) | False | False |  |
| 288 | Japan | DXJ | XME | 3760 | positive (b=0.0937, ic=0.173, p=1.66e-08) | none (b=-0.0233, ic=-0.034, p=0.206) | 52/0 | 0/2 | positive (2023-08-28 to 2026-04-29, p=0.00242) | none (2023-08-28 to 2026-04-29, p=0.627) | False | False |  |
| 289 | Taiwan | EWT | DRIV | 1477 | positive (b=0.1556, ic=0.227, p=4.21e-09) | none (b=-0.0701, ic=-0.065, p=0.153) | 42/0 | 0/2 | positive (2023-07-05 to 2026-04-16, p=5.53e-09) | none (2023-07-05 to 2026-04-16, p=0.052) | False | False |  |
| 290 | Japan | EWJ | HACK | 2160 | positive (b=0.0946, ic=0.126, p=0.00323) | none (b=-0.0311, ic=-0.034, p=0.276) | 36/0 | 0/2 | positive (2023-07-26 to 2026-03-26, p=0.0145) | none (2023-07-26 to 2026-03-26, p=0.0636) | False | False |  |
| 291 | Korea | KORU | OIH | 2429 | none (b=0.0172, ic=0.039, p=0.254) | none (b=-0.0036, ic=-0.002, p=0.957) | 5/14 | 0/2 | positive (2023-07-05 to 2026-04-06, p=0.00895) | none (2023-07-05 to 2026-04-06, p=0.365) | False | False |  |
| 292 | Korea | KORU | XME | 2429 | none (b=0.0022, ic=0.004, p=0.907) | none (b=-0.1010, ic=-0.037, p=0.196) | 1/12 | 2/0 | none (2023-07-05 to 2026-04-06, p=0.449) | none (2023-07-05 to 2026-04-06, p=0.157) | False | False |  |
| 293 | Korea | FLKR | SMH | 1555 | none (b=-0.0274, ic=-0.046, p=0.182) | none (b=-0.0695, ic=-0.070, p=0.0504) | 0/12 | 0/2 | none (2023-07-27 to 2026-04-28, p=0.491) | negative (2023-07-27 to 2026-04-28, p=0.0335) | False | False |  |
| 294 | Korea | FLKR | SOXX | 1555 | none (b=-0.0191, ic=-0.033, p=0.359) | none (b=-0.0661, ic=-0.069, p=0.0618) | 0/11 | 0/2 | none (2023-07-27 to 2026-04-28, p=0.27) | negative (2023-07-27 to 2026-04-28, p=0.0394) | False | False |  |
| 295 | ChinaHK | EWH | REMX | 2935 | none (b=-0.0115, ic=-0.018, p=0.513) | none (b=-0.0224, ic=-0.028, p=0.341) | 1/7 | 0/2 | none (2023-07-19 to 2026-03-30, p=0.497) | none (2023-07-19 to 2026-03-30, p=0.177) | False | False |  |
| 296 | Korea | FLKR | IBB | 1555 | none (b=-0.0332, ic=-0.043, p=0.211) | none (b=-0.0837, ic=-0.065, p=0.0556) | 0/4 | 0/2 | none (2023-07-27 to 2026-04-28, p=0.139) | none (2023-07-27 to 2026-04-28, p=0.0867) | False | False |  |
| 297 | ChinaHK | EWH | HACK | 2169 | none (b=-0.0245, ic=-0.029, p=0.206) | none (b=-0.0395, ic=-0.040, p=0.116) | 0/3 | 0/2 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.161) | False | False |  |
| 298 | Taiwan | EWT | ICLN | 3315 | none (b=-0.0117, ic=-0.025, p=0.428) | none (b=-0.0310, ic=-0.038, p=0.457) | 68/21 | 0/1 | positive (2023-06-07 to 2026-03-26, p=1.2e-05) | none (2023-06-07 to 2026-03-26, p=0.219) | False | False |  |
| 299 | Japan | EWJ | DRIV | 1513 | positive (b=0.1566, ic=0.224, p=1.98e-05) | none (b=-0.0297, ic=-0.033, p=0.451) | 47/0 | 0/1 | positive (2023-08-28 to 2026-04-29, p=0.000107) | none (2023-08-28 to 2026-04-29, p=0.131) | False | False |  |
| 300 | Korea | KORU | IYT | 2429 | negative (b=-0.0504, ic=-0.066, p=0.0475) | none (b=-0.1927, ic=-0.048, p=0.0938) | 0/38 | 0/1 | none (2023-07-05 to 2026-04-06, p=0.58) | none (2023-07-05 to 2026-04-06, p=0.266) | False | False |  |
| 301 | Korea | EWY | PICK | 2651 | none (b=0.0053, ic=0.007, p=0.81) | none (b=-0.0706, ic=-0.054, p=0.052) | 2/21 | 0/1 | none (2023-07-20 to 2026-04-21, p=0.276) | none (2023-07-20 to 2026-04-21, p=0.0939) | False | False |  |
| 302 | India | EPI | TAN | 3365 | positive (b=0.0593, ic=0.125, p=7.37e-06) | none (b=-0.0183, ic=-0.025, p=0.38) | 22/0 | 0/1 | none (2023-07-27 to 2026-04-21, p=0.103) | none (2023-07-27 to 2026-04-21, p=0.489) | False | False | alignment |
| 303 | ChinaHK | EWH | PICK | 2695 | none (b=-0.0136, ic=-0.017, p=0.454) | none (b=-0.0231, ic=-0.023, p=0.333) | 0/10 | 0/1 | none (2023-08-03 to 2026-04-16, p=0.97) | none (2023-08-03 to 2026-04-16, p=0.847) | False | False |  |
| 304 | ChinaHK | EWH | CARZ | 2835 | none (b=-0.0435, ic=-0.044, p=0.0606) | none (b=-0.0616, ic=-0.051, p=0.0707) | 0/7 | 0/1 | none (2023-08-16 to 2026-04-29, p=0.362) | none (2023-08-16 to 2026-04-29, p=0.238) | False | False |  |
| 305 | Korea | FLKR | SKYY | 1555 | none (b=-0.0466, ic=-0.070, p=0.105) | none (b=-0.0572, ic=-0.051, p=0.162) | 0/5 | 0/1 | none (2023-07-27 to 2026-04-28, p=0.603) | none (2023-07-27 to 2026-04-28, p=0.143) | False | False |  |
| 306 | Taiwan | EWT | COPX | 2974 | positive (b=0.0699, ic=0.139, p=1.56e-07) | none (b=-0.0348, ic=-0.042, p=0.137) | 71/0 | 0/0 | positive (2023-06-15 to 2026-04-07, p=1.2e-05) | none (2023-06-15 to 2026-04-07, p=0.262) | False | False |  |
| 307 | Japan | DXJ | DRIV | 1513 | positive (b=0.1566, ic=0.224, p=1.98e-05) | none (b=-0.0566, ic=-0.056, p=0.278) | 47/0 | 0/0 | positive (2023-08-28 to 2026-04-29, p=0.000107) | none (2023-08-28 to 2026-04-29, p=0.169) | False | False |  |
| 308 | Japan | EWJ | PICK | 2693 | positive (b=0.0721, ic=0.089, p=0.00529) | none (b=-0.0480, ic=-0.051, p=0.0831) | 34/0 | 0/0 | positive (2023-08-21 to 2026-04-21, p=0.000931) | none (2023-08-21 to 2026-04-21, p=0.585) | False | False |  |
| 309 | Japan | DXJ | PICK | 2693 | positive (b=0.0721, ic=0.089, p=0.00529) | none (b=-0.0474, ic=-0.042, p=0.192) | 34/0 | 0/0 | positive (2023-08-21 to 2026-04-21, p=0.000931) | none (2023-08-21 to 2026-04-21, p=0.664) | False | False |  |
| 310 | Korea | KORU | REMX | 2429 | none (b=-0.0279, ic=-0.046, p=0.221) | none (b=-0.1676, ic=-0.053, p=0.0812) | 1/22 | 0/0 | none (2023-07-05 to 2026-04-06, p=0.32) | none (2023-07-05 to 2026-04-06, p=0.0922) | False | False |  |
| 311 | Korea | KORU | PICK | 2429 | none (b=0.0042, ic=0.006, p=0.863) | none (b=-0.1565, ic=-0.039, p=0.178) | 2/20 | 0/0 | none (2023-07-05 to 2026-04-06, p=0.228) | none (2023-07-05 to 2026-04-06, p=0.208) | False | False |  |
| 312 | Korea | FLKR | IHI | 1555 | none (b=-0.0652, ic=-0.071, p=0.0756) | negative (b=-0.1249, ic=-0.081, p=0.0313) | 0/20 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.174) | none (2023-07-27 to 2026-04-28, p=0.103) | False | False |  |
| 313 | Korea | FLKR | XLY | 1555 | none (b=-0.0361, ic=-0.043, p=0.211) | none (b=-0.0510, ic=-0.036, p=0.321) | 0/9 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.382) | none (2023-07-27 to 2026-04-28, p=0.0846) | False | False |  |
| 314 | Korea | FLKR | REMX | 1555 | none (b=-0.0282, ic=-0.046, p=0.313) | none (b=-0.0770, ic=-0.074, p=0.0622) | 3/5 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.32) | none (2023-07-27 to 2026-04-28, p=0.105) | False | False |  |
| 315 | Korea | FLKR | MOO | 1555 | none (b=0.0164, ic=0.014, p=0.666) | none (b=-0.0975, ic=-0.051, p=0.148) | 7/0 | 0/0 | positive (2023-07-27 to 2026-04-28, p=0.000994) | none (2023-07-27 to 2026-04-28, p=0.31) | False | False |  |
| 316 | Korea | FLKR | XLI | 1555 | none (b=-0.0498, ic=-0.051, p=0.142) | none (b=-0.0841, ic=-0.051, p=0.175) | 2/5 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.227) | none (2023-07-27 to 2026-04-28, p=0.146) | False | False |  |
| 317 | Korea | FLKR | XBI | 1555 | none (b=-0.0149, ic=-0.027, p=0.358) | none (b=-0.0446, ic=-0.049, p=0.114) | 2/3 | 0/0 | positive (2023-07-27 to 2026-04-28, p=0.0378) | none (2023-07-27 to 2026-04-28, p=0.203) | False | False |  |
| 318 | Korea | FLKR | OIH | 1555 | none (b=0.0273, ic=0.060, p=0.135) | none (b=0.0022, ic=0.003, p=0.933) | 4/0 | 0/0 | positive (2023-07-27 to 2026-04-28, p=0.00897) | none (2023-07-27 to 2026-04-28, p=0.495) | False | False |  |
| 319 | Korea | FLKR | HACK | 1555 | none (b=-0.0376, ic=-0.049, p=0.234) | none (b=-0.0518, ic=-0.040, p=0.292) | 0/3 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.518) | none (2023-07-27 to 2026-04-28, p=0.349) | False | False |  |
| 320 | Korea | FLKR | XLE | 1555 | none (b=0.0262, ic=0.039, p=0.433) | none (b=-0.0522, ic=-0.046, p=0.194) | 3/0 | 0/0 | positive (2023-07-27 to 2026-04-28, p=0.019) | none (2023-07-27 to 2026-04-28, p=0.226) | False | False |  |
| 321 | Korea | FLKR | IYT | 1555 | none (b=-0.0440, ic=-0.056, p=0.168) | none (b=-0.0800, ic=-0.060, p=0.147) | 1/2 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.58) | none (2023-07-27 to 2026-04-28, p=0.402) | False | False |  |
| 322 | Korea | FLKR | XRT | 1555 | none (b=-0.0076, ic=-0.011, p=0.744) | none (b=-0.0419, ic=-0.037, p=0.29) | 3/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.128) | none (2023-07-27 to 2026-04-28, p=0.233) | False | False |  |
| 323 | Korea | FLKR | PBJ | 1555 | none (b=-0.0089, ic=-0.007, p=0.849) | negative (b=-0.1563, ic=-0.078, p=0.0464) | 2/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.0795) | none (2023-07-27 to 2026-04-28, p=0.348) | False | False |  |
| 324 | Korea | FLKR | PICK | 1555 | none (b=0.0251, ic=0.028, p=0.501) | none (b=-0.0750, ic=-0.051, p=0.21) | 2/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.234) | none (2023-07-27 to 2026-04-28, p=0.0905) | False | False |  |
| 325 | Korea | EWY | DRIV | 1496 | none (b=-0.0096, ic=-0.012, p=0.717) | none (b=-0.0639, ic=-0.047, p=0.236) | 2/0 | 0/0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0627) | False | False |  |
| 326 | Korea | FLKR | DRIV | 1496 | none (b=-0.0096, ic=-0.012, p=0.717) | none (b=-0.0526, ic=-0.040, p=0.301) | 2/0 | 0/0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0782) | False | False |  |
| 327 | Korea | KORU | DRIV | 1496 | none (b=-0.0096, ic=-0.012, p=0.717) | none (b=-0.2651, ic=-0.067, p=0.0772) | 2/0 | 0/0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0839) | False | False |  |
| 328 | ChinaHK | EWH | COPX | 3037 | none (b=-0.0048, ic=-0.008, p=0.702) | none (b=-0.0044, ic=-0.006, p=0.824) | 1/0 | 0/0 | none (2023-07-25 to 2026-04-07, p=0.847) | none (2023-07-25 to 2026-04-07, p=0.606) | False | False |  |
| 329 | India | INDA | TAN | 2650 | positive (b=0.0206, ic=0.049, p=0.0413) | none (b=0.0112, ic=0.016, p=0.494) | 1/0 | 0/0 | none (2023-07-31 to 2026-04-22, p=0.105) | none (2023-07-31 to 2026-04-22, p=0.533) | False | False | alignment |
| 330 | Korea | FLKR | XME | 1555 | none (b=0.0147, ic=0.025, p=0.592) | none (b=-0.0610, ic=-0.062, p=0.069) | 1/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.388) | none (2023-07-27 to 2026-04-28, p=0.0799) | False | False |  |
| 331 | Korea | FLKR | XAR | 1555 | none (b=-0.0090, ic=-0.012, p=0.718) | none (b=-0.0336, ic=-0.026, p=0.448) | 1/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.132) | none (2023-07-27 to 2026-04-28, p=0.288) | False | False |  |
| 332 | Korea | FLKR | XLF | 1555 | none (b=-0.0234, ic=-0.025, p=0.511) | none (b=-0.0759, ic=-0.048, p=0.182) | 1/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.595) | none (2023-07-27 to 2026-04-28, p=0.203) | False | False |  |
| 333 | Korea | EWY | COPX | 2991 | none (b=-0.0131, ic=-0.023, p=0.363) | none (b=-0.0421, ic=-0.041, p=0.15) | 0/0 | 0/0 | none (2023-07-13 to 2026-04-14, p=0.281) | none (2023-07-13 to 2026-04-14, p=0.209) | False | False |  |
| 334 | India | INDA | XME | 2650 | none (b=0.0032, ic=0.006, p=0.844) | none (b=-0.0238, ic=-0.029, p=0.225) | 0/0 | 0/0 | none (2023-07-31 to 2026-04-22, p=0.901) | none (2023-07-31 to 2026-04-22, p=0.237) | False | False | alignment |
| 335 | Korea | FLKR | COPX | 1555 | none (b=0.0008, ic=0.001, p=0.975) | none (b=-0.0755, ic=-0.068, p=0.0873) | 0/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.283) | none (2023-07-27 to 2026-04-28, p=0.14) | False | False |  |
| 336 | Korea | FLKR | ITA | 1555 | none (b=-0.0176, ic=-0.022, p=0.534) | none (b=-0.0470, ic=-0.035, p=0.36) | 0/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.225) | none (2023-07-27 to 2026-04-28, p=0.247) | False | False |  |
| 337 | Korea | FLKR | KRE | 1555 | none (b=-0.0234, ic=-0.039, p=0.278) | none (b=-0.0542, ic=-0.054, p=0.127) | 0/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.985) | none (2023-07-27 to 2026-04-28, p=0.319) | False | False |  |
| 338 | Korea | FLKR | KBE | 1555 | none (b=-0.0184, ic=-0.029, p=0.487) | none (b=-0.0600, ic=-0.056, p=0.124) | 0/0 | 0/0 | none (2023-07-27 to 2026-04-28, p=0.978) | none (2023-07-27 to 2026-04-28, p=0.259) | False | False |  |
| 339 | ChinaHK | EWH | DRIV | 1516 | none (b=-0.0456, ic=-0.053, p=0.138) | none (b=-0.0349, ic=-0.035, p=0.309) | 0/0 | 0/0 | none (2023-08-09 to 2026-04-22, p=0.507) | none (2023-08-09 to 2026-04-22, p=0.166) | False | False |  |
| 340 | India | INDA | DRIV | 1497 | none (b=-0.0025, ic=-0.004, p=0.956) | none (b=-0.0392, ic=-0.036, p=0.493) | 0/0 | 0/0 | none (2023-07-26 to 2026-04-20, p=0.76) | none (2023-07-26 to 2026-04-20, p=0.231) | False | False | alignment |
| 341 | India | EPI | DRIV | 1497 | none (b=-0.0025, ic=-0.004, p=0.956) | none (b=-0.0431, ic=-0.041, p=0.389) | 0/0 | 0/0 | none (2023-07-26 to 2026-04-20, p=0.76) | none (2023-07-26 to 2026-04-20, p=0.276) | False | False | alignment |

## By Market

### ChinaHK

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| FXI | XLF | 0 | 46 | 0 | 82 | 0 | 22 | 0 | 27 | none (2023-07-12 to 2026-03-23, p=0.853) | none (2023-07-12 to 2026-03-23, p=0.323) |
| FXI | IHI | 0 | 41 | 0 | 75 | 0 | 20 | 0 | 30 | none (2023-07-26 to 2026-04-08, p=0.0536) | negative (2023-07-26 to 2026-04-08, p=0.00609) |
| EWH | XLF | 9 | 48 | 0 | 72 | 9 | 24 | 0 | 28 | none (2023-08-09 to 2026-04-22, p=0.73) | none (2023-08-09 to 2026-04-22, p=0.949) |
| FXI | IYT | 0 | 45 | 0 | 70 | 0 | 36 | 0 | 30 | none (2023-07-12 to 2026-03-23, p=0.229) | negative (2023-07-12 to 2026-03-23, p=0.0328) |
| EWH | IGV | 0 | 10 | 0 | 69 | 0 | 4 | 0 | 25 | none (2023-07-12 to 2026-03-23, p=0.192) | negative (2023-07-12 to 2026-03-23, p=0.0212) |
| EWH | XLI | 8 | 56 | 0 | 65 | 7 | 24 | 0 | 32 | none (2023-08-09 to 2026-04-22, p=0.558) | none (2023-08-09 to 2026-04-22, p=0.609) |
| FXI | XLY | 0 | 20 | 0 | 62 | 0 | 11 | 0 | 26 | none (2023-07-12 to 2026-03-23, p=0.19) | none (2023-07-12 to 2026-03-23, p=0.0516) |
| FXI | IGV | 0 | 7 | 0 | 60 | 0 | 4 | 0 | 25 | none (2023-07-12 to 2026-03-23, p=0.192) | none (2023-07-12 to 2026-03-23, p=0.0549) |
| FXI | SMH | 0 | 4 | 0 | 60 | 0 | 3 | 0 | 25 | none (2023-07-12 to 2026-03-23, p=0.1) | negative (2023-07-12 to 2026-03-23, p=0.00734) |
| FXI | XLI | 0 | 45 | 0 | 58 | 0 | 22 | 0 | 30 | none (2023-07-12 to 2026-03-23, p=0.436) | none (2023-07-12 to 2026-03-23, p=0.106) |
| FXI | SOXX | 0 | 2 | 0 | 56 | 0 | 2 | 0 | 25 | none (2023-07-12 to 2026-03-23, p=0.135) | negative (2023-07-12 to 2026-03-23, p=0.00591) |
| EWH | IHI | 0 | 41 | 0 | 55 | 0 | 20 | 0 | 23 | none (2023-07-26 to 2026-04-08, p=0.0536) | none (2023-07-26 to 2026-04-08, p=0.23) |
| FXI | XLE | 0 | 36 | 0 | 52 | 0 | 23 | 0 | 31 | none (2023-07-12 to 2026-03-23, p=0.236) | none (2023-07-12 to 2026-03-23, p=0.787) |
| EWH | IYT | 0 | 47 | 0 | 51 | 0 | 37 | 0 | 25 | none (2023-07-13 to 2026-03-24, p=0.245) | none (2023-07-13 to 2026-03-24, p=0.536) |
| FXI | ITA | 3 | 29 | 0 | 49 | 3 | 18 | 0 | 26 | none (2023-07-26 to 2026-04-08, p=0.798) | none (2023-07-26 to 2026-04-08, p=0.899) |
| EWH | XLE | 0 | 44 | 0 | 47 | 0 | 24 | 0 | 31 | none (2023-08-09 to 2026-04-22, p=0.223) | none (2023-08-09 to 2026-04-22, p=0.888) |
| FXI | IBB | 0 | 3 | 0 | 47 | 0 | 1 | 0 | 29 | none (2023-07-12 to 2026-03-23, p=0.554) | none (2023-07-12 to 2026-03-23, p=0.0882) |
| ASHR | IHI | 0 | 37 | 0 | 37 | 0 | 15 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.0797) | none (2023-07-31 to 2026-04-13, p=0.152) |
| EWH | XLP | 0 | 12 | 0 | 36 | 0 | 2 | 0 | 11 | none (2023-08-09 to 2026-04-22, p=0.513) | none (2023-08-09 to 2026-04-22, p=0.76) |
| FXI | XBI | 0 | 0 | 0 | 35 | 0 | 0 | 0 | 26 | none (2023-07-17 to 2026-03-25, p=0.282) | none (2023-07-17 to 2026-03-25, p=0.0515) |
| ASHR | IYT | 0 | 37 | 0 | 28 | 0 | 37 | 0 | 27 | none (2023-07-31 to 2026-04-13, p=0.241) | none (2023-07-31 to 2026-04-13, p=0.442) |
| FXI | XLP | 0 | 11 | 0 | 28 | 0 | 2 | 0 | 16 | none (2023-07-12 to 2026-03-23, p=0.507) | none (2023-07-12 to 2026-03-23, p=0.444) |
| EWH | XBI | 0 | 0 | 0 | 28 | 0 | 0 | 0 | 26 | none (2023-07-17 to 2026-03-25, p=0.282) | none (2023-07-17 to 2026-03-25, p=0.249) |
| EWH | ITA | 3 | 29 | 0 | 27 | 3 | 18 | 0 | 25 | none (2023-07-26 to 2026-04-08, p=0.798) | none (2023-07-26 to 2026-04-08, p=0.71) |
| ASHR | XLI | 0 | 20 | 0 | 24 | 0 | 12 | 0 | 18 | none (2023-07-31 to 2026-04-13, p=0.504) | none (2023-07-31 to 2026-04-13, p=0.675) |
| ASHR | XLP | 0 | 5 | 0 | 19 | 0 | 3 | 0 | 15 | none (2023-07-31 to 2026-04-13, p=0.538) | none (2023-07-31 to 2026-04-13, p=0.716) |
| ASHR | XLY | 0 | 18 | 0 | 18 | 0 | 11 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.257) | none (2023-07-31 to 2026-04-13, p=0.518) |
| FXI | KBE | 0 | 19 | 0 | 69 | 0 | 5 | 0 | 38 | none (2023-07-18 to 2026-03-26, p=0.43) | none (2023-07-18 to 2026-03-26, p=0.76) |
| FXI | KRE | 0 | 14 | 0 | 65 | 0 | 5 | 0 | 36 | none (2023-08-02 to 2026-04-15, p=0.34) | none (2023-08-02 to 2026-04-15, p=0.963) |
| EWH | XLY | 9 | 32 | 0 | 64 | 9 | 11 | 0 | 26 | none (2023-08-09 to 2026-04-22, p=0.279) | none (2023-08-09 to 2026-04-22, p=0.147) |
| EWH | KBE | 0 | 19 | 1 | 52 | 0 | 5 | 1 | 26 | none (2023-07-18 to 2026-03-26, p=0.43) | none (2023-07-18 to 2026-03-26, p=0.61) |
| EWH | KRE | 0 | 14 | 1 | 51 | 0 | 5 | 1 | 27 | none (2023-08-02 to 2026-04-15, p=0.34) | none (2023-08-02 to 2026-04-15, p=0.441) |
| EWH | SMH | 3 | 4 | 0 | 52 | 3 | 3 | 0 | 24 | none (2023-08-16 to 2026-04-29, p=0.125) | negative (2023-08-16 to 2026-04-29, p=0.00573) |
| EWH | IBB | 0 | 2 | 1 | 51 | 0 | 2 | 1 | 30 | none (2023-07-18 to 2026-03-26, p=0.537) | none (2023-07-18 to 2026-03-26, p=0.252) |
| EWH | SOXX | 0 | 2 | 0 | 52 | 0 | 2 | 0 | 24 | none (2023-08-16 to 2026-04-29, p=0.172) | negative (2023-08-16 to 2026-04-29, p=0.00934) |
| FXI | XRT | 0 | 25 | 0 | 43 | 0 | 11 | 0 | 17 | none (2023-08-02 to 2026-04-15, p=0.495) | negative (2023-08-02 to 2026-04-15, p=0.0448) |
| EWH | OIH | 0 | 29 | 0 | 40 | 0 | 23 | 0 | 31 | none (2023-07-31 to 2026-04-13, p=0.512) | none (2023-07-31 to 2026-04-13, p=0.792) |
| FXI | XAR | 0 | 16 | 0 | 40 | 0 | 14 | 0 | 31 | none (2023-08-02 to 2026-04-15, p=0.719) | none (2023-08-02 to 2026-04-15, p=0.833) |
| FXI | SKYY | 0 | 13 | 0 | 38 | 0 | 7 | 0 | 24 | none (2023-07-26 to 2026-04-08, p=0.294) | negative (2023-07-26 to 2026-04-08, p=0.0356) |
| ASHR | XLE | 0 | 13 | 0 | 37 | 0 | 12 | 0 | 31 | none (2023-07-31 to 2026-04-13, p=0.218) | none (2023-07-31 to 2026-04-13, p=0.317) |
| FXI | OIH | 0 | 26 | 0 | 33 | 0 | 22 | 0 | 32 | none (2023-07-12 to 2026-03-23, p=0.559) | none (2023-07-12 to 2026-03-23, p=0.363) |
| FXI | CARZ | 0 | 7 | 0 | 33 | 0 | 3 | 0 | 19 | none (2023-08-16 to 2026-04-29, p=0.362) | negative (2023-08-16 to 2026-04-29, p=0.0322) |
| ASHR | MOO | 0 | 0 | 0 | 31 | 0 | 0 | 0 | 24 | none (2023-07-31 to 2026-04-13, p=0.656) | none (2023-07-31 to 2026-04-13, p=0.889) |
| EWH | SKYY | 0 | 13 | 0 | 29 | 0 | 7 | 0 | 17 | none (2023-07-26 to 2026-04-08, p=0.294) | negative (2023-07-26 to 2026-04-08, p=0.0268) |
| ASHR | PBJ | 0 | 11 | 0 | 27 | 0 | 3 | 0 | 13 | none (2023-07-31 to 2026-04-13, p=0.62) | none (2023-07-31 to 2026-04-13, p=0.727) |
| ASHR | XAR | 0 | 14 | 0 | 26 | 0 | 12 | 0 | 15 | none (2023-07-31 to 2026-04-13, p=0.75) | none (2023-07-31 to 2026-04-13, p=0.0508) |
| ASHR | OIH | 0 | 5 | 0 | 25 | 0 | 4 | 0 | 25 | none (2023-07-31 to 2026-04-13, p=0.512) | none (2023-07-31 to 2026-04-13, p=0.438) |
| FXI | MOO | 2 | 0 | 0 | 25 | 2 | 0 | 0 | 13 | none (2023-08-03 to 2026-04-16, p=0.708) | none (2023-08-03 to 2026-04-16, p=0.27) |
| ASHR | XLF | 0 | 23 | 0 | 24 | 0 | 17 | 0 | 24 | none (2023-07-31 to 2026-04-13, p=0.769) | none (2023-07-31 to 2026-04-13, p=0.325) |
| ASHR | KBE | 1 | 16 | 0 | 24 | 1 | 5 | 0 | 24 | none (2023-07-31 to 2026-04-13, p=0.418) | none (2023-07-31 to 2026-04-13, p=0.621) |
| ASHR | KRE | 1 | 14 | 0 | 24 | 1 | 5 | 0 | 24 | none (2023-07-31 to 2026-04-13, p=0.322) | none (2023-07-31 to 2026-04-13, p=0.522) |
| FXI | XME | 9 | 1 | 0 | 24 | 5 | 1 | 0 | 23 | none (2023-08-02 to 2026-04-15, p=0.932) | none (2023-08-02 to 2026-04-15, p=0.349) |
| ASHR | SMH | 0 | 3 | 0 | 24 | 0 | 2 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.112) | none (2023-07-31 to 2026-04-13, p=0.184) |
| EWH | XME | 9 | 1 | 0 | 23 | 5 | 1 | 0 | 23 | none (2023-08-02 to 2026-04-15, p=0.932) | none (2023-08-02 to 2026-04-15, p=0.323) |
| ASHR | IGV | 0 | 2 | 0 | 23 | 0 | 1 | 0 | 17 | none (2023-07-31 to 2026-04-13, p=0.315) | none (2023-07-31 to 2026-04-13, p=0.255) |
| ASHR | SOXX | 0 | 1 | 0 | 23 | 0 | 1 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.155) | none (2023-07-31 to 2026-04-13, p=0.247) |
| ASHR | COPX | 0 | 1 | 0 | 23 | 0 | 1 | 0 | 18 | none (2023-07-31 to 2026-04-13, p=0.868) | none (2023-07-31 to 2026-04-13, p=0.754) |
| EWH | FTXG | 0 | 1 | 0 | 23 | 0 | 1 | 0 | 19 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.476) |
| ASHR | SKYY | 0 | 13 | 0 | 22 | 0 | 6 | 0 | 16 | none (2023-07-31 to 2026-04-13, p=0.353) | none (2023-07-31 to 2026-04-13, p=0.271) |
| ASHR | ITA | 0 | 9 | 4 | 17 | 0 | 7 | 4 | 11 | none (2023-07-31 to 2026-04-13, p=0.789) | positive (2023-07-31 to 2026-04-13, p=0.0232) |
| EWH | TAN | 0 | 6 | 2 | 19 | 0 | 4 | 2 | 11 | none (2023-07-12 to 2026-03-23, p=0.616) | none (2023-07-12 to 2026-03-23, p=0.277) |
| ASHR | CARZ | 0 | 5 | 0 | 21 | 0 | 3 | 0 | 17 | none (2023-07-31 to 2026-04-13, p=0.415) | none (2023-07-31 to 2026-04-13, p=0.408) |
| ASHR | HACK | 0 | 3 | 0 | 21 | 0 | 3 | 0 | 14 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.468) |
| ASHR | TAN | 0 | 5 | 0 | 20 | 0 | 5 | 0 | 8 | none (2023-07-31 to 2026-04-13, p=0.741) | negative (2023-07-31 to 2026-04-13, p=0.016) |
| ASHR | PICK | 0 | 8 | 0 | 18 | 0 | 4 | 0 | 14 | none (2023-07-31 to 2026-04-13, p=0.991) | none (2023-07-31 to 2026-04-13, p=0.652) |
| ASHR | XRT | 0 | 24 | 0 | 17 | 0 | 12 | 0 | 14 | none (2023-07-31 to 2026-04-13, p=0.483) | none (2023-07-31 to 2026-04-13, p=0.275) |
| FXI | PBJ | 0 | 14 | 0 | 16 | 0 | 4 | 0 | 6 | none (2023-07-27 to 2026-04-09, p=0.711) | none (2023-07-27 to 2026-04-09, p=0.641) |
| ASHR | ICLN | 0 | 6 | 0 | 16 | 0 | 4 | 0 | 8 | none (2023-07-31 to 2026-04-13, p=0.467) | none (2023-07-31 to 2026-04-13, p=0.356) |
| EWH | XRT | 0 | 25 | 0 | 15 | 0 | 11 | 0 | 11 | none (2023-08-02 to 2026-04-15, p=0.495) | none (2023-08-02 to 2026-04-15, p=0.227) |
| ASHR | REMX | 0 | 6 | 0 | 13 | 0 | 4 | 0 | 9 | none (2023-07-31 to 2026-04-13, p=0.544) | none (2023-07-31 to 2026-04-13, p=0.212) |
| ASHR | FTXG | 0 | 1 | 0 | 13 | 0 | 1 | 0 | 4 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.823) |
| FXI | DRIV | 0 | 0 | 0 | 13 | 0 | 0 | 0 | 13 | none (2023-08-09 to 2026-04-22, p=0.507) | negative (2023-08-09 to 2026-04-22, p=0.0421) |
| ASHR | IBB | 0 | 1 | 0 | 12 | 0 | 1 | 0 | 12 | none (2023-07-31 to 2026-04-13, p=0.623) | none (2023-07-31 to 2026-04-13, p=0.214) |
| EWH | ICLN | 1 | 8 | 1 | 10 | 1 | 5 | 1 | 10 | none (2023-08-14 to 2026-04-27, p=0.592) | none (2023-08-14 to 2026-04-27, p=0.916) |
| FXI | TAN | 0 | 6 | 0 | 11 | 0 | 4 | 0 | 8 | none (2023-07-12 to 2026-03-23, p=0.616) | none (2023-07-12 to 2026-03-23, p=0.0769) |
| EWH | MOO | 2 | 0 | 0 | 11 | 2 | 0 | 0 | 6 | none (2023-08-03 to 2026-04-16, p=0.708) | none (2023-08-03 to 2026-04-16, p=0.8) |
| EWH | PBJ | 0 | 14 | 0 | 10 | 0 | 4 | 0 | 4 | none (2023-07-27 to 2026-04-09, p=0.711) | none (2023-07-27 to 2026-04-09, p=0.752) |
| ASHR | XBI | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 9 | none (2023-07-31 to 2026-04-13, p=0.401) | none (2023-07-31 to 2026-04-13, p=0.333) |
| FXI | HACK | 0 | 3 | 0 | 8 | 0 | 3 | 0 | 5 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.419) |
| ASHR | XME | 0 | 2 | 0 | 6 | 0 | 1 | 0 | 6 | none (2023-07-31 to 2026-04-13, p=0.882) | none (2023-07-31 to 2026-04-13, p=0.545) |
| FXI | COPX | 1 | 0 | 0 | 6 | 1 | 0 | 0 | 6 | none (2023-07-25 to 2026-04-07, p=0.847) | none (2023-07-25 to 2026-04-07, p=0.168) |
| FXI | FTXG | 0 | 1 | 0 | 6 | 0 | 1 | 0 | 3 | none (2023-08-15 to 2026-04-28, p=0.962) | none (2023-08-15 to 2026-04-28, p=0.527) |
| FXI | REMX | 1 | 7 | 0 | 5 | 1 | 5 | 0 | 4 | none (2023-07-19 to 2026-03-30, p=0.497) | none (2023-07-19 to 2026-03-30, p=0.0818) |
| ASHR | DRIV | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 3 | none (2023-08-09 to 2026-04-22, p=0.507) | none (2023-08-09 to 2026-04-22, p=0.261) |
| FXI | ICLN | 1 | 8 | 0 | 4 | 1 | 5 | 0 | 2 | none (2023-08-14 to 2026-04-27, p=0.592) | none (2023-08-14 to 2026-04-27, p=0.63) |
| EWH | XAR | 0 | 16 | 0 | 3 | 0 | 14 | 0 | 2 | none (2023-08-02 to 2026-04-15, p=0.719) | none (2023-08-02 to 2026-04-15, p=0.804) |
| FXI | PICK | 0 | 10 | 0 | 3 | 0 | 4 | 0 | 1 | none (2023-08-03 to 2026-04-16, p=0.97) | none (2023-08-03 to 2026-04-16, p=0.249) |
| EWH | REMX | 1 | 7 | 0 | 2 | 1 | 5 | 0 | 2 | none (2023-07-19 to 2026-03-30, p=0.497) | none (2023-07-19 to 2026-03-30, p=0.177) |
| EWH | HACK | 0 | 3 | 0 | 2 | 0 | 3 | 0 | 2 | none (2023-08-07 to 2026-04-20, p=0.87) | none (2023-08-07 to 2026-04-20, p=0.161) |
| EWH | PICK | 0 | 10 | 0 | 1 | 0 | 4 | 0 | 1 | none (2023-08-03 to 2026-04-16, p=0.97) | none (2023-08-03 to 2026-04-16, p=0.847) |
| EWH | CARZ | 0 | 7 | 0 | 1 | 0 | 3 | 0 | 1 | none (2023-08-16 to 2026-04-29, p=0.362) | none (2023-08-16 to 2026-04-29, p=0.238) |
| EWH | COPX | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | none (2023-07-25 to 2026-04-07, p=0.847) | none (2023-07-25 to 2026-04-07, p=0.606) |
| EWH | DRIV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-08-09 to 2026-04-22, p=0.507) | none (2023-08-09 to 2026-04-22, p=0.166) |

### India

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EPI | XLP | 13 | 13 | 0 | 48 | 13 | 7 | 0 | 27 | none (2023-07-20 to 2026-04-14, p=0.945) | none (2023-07-20 to 2026-04-14, p=0.0638) |
| EPI | ITA | 13 | 3 | 0 | 48 | 13 | 3 | 0 | 34 | none (2023-07-20 to 2026-04-14, p=0.216) | none (2023-07-20 to 2026-04-14, p=0.225) |
| EPI | IGV | 14 | 0 | 0 | 46 | 14 | 0 | 0 | 18 | none (2023-07-20 to 2026-04-14, p=0.608) | none (2023-07-20 to 2026-04-14, p=0.15) |
| INDA | XLP | 0 | 12 | 0 | 43 | 0 | 6 | 0 | 29 | none (2023-07-31 to 2026-04-22, p=0.959) | none (2023-07-31 to 2026-04-22, p=0.156) |
| EPI | KRE | 13 | 11 | 0 | 40 | 13 | 11 | 0 | 27 | none (2023-07-20 to 2026-04-14, p=0.164) | none (2023-07-20 to 2026-04-14, p=0.586) |
| EPI | XLF | 15 | 11 | 0 | 37 | 15 | 11 | 0 | 24 | none (2023-07-20 to 2026-04-14, p=0.905) | none (2023-07-20 to 2026-04-14, p=0.263) |
| INDA | FTXG | 1 | 17 | 0 | 36 | 1 | 9 | 0 | 26 | none (2023-06-27 to 2026-03-18, p=0.57) | none (2023-06-27 to 2026-03-18, p=0.186) |
| EPI | KBE | 14 | 10 | 0 | 34 | 14 | 10 | 0 | 24 | none (2023-07-20 to 2026-04-14, p=0.282) | none (2023-07-20 to 2026-04-14, p=0.918) |
| EPI | IYT | 14 | 0 | 0 | 34 | 14 | 0 | 0 | 24 | none (2023-07-20 to 2026-04-14, p=0.781) | none (2023-07-20 to 2026-04-14, p=0.714) |
| INDA | ITA | 0 | 3 | 0 | 34 | 0 | 3 | 0 | 34 | none (2023-07-31 to 2026-04-22, p=0.178) | none (2023-07-31 to 2026-04-22, p=0.326) |
| EPI | SOXX | 21 | 0 | 0 | 33 | 15 | 0 | 0 | 20 | none (2023-07-20 to 2026-04-14, p=0.446) | none (2023-07-20 to 2026-04-14, p=0.915) |
| EPI | FTXG | 1 | 17 | 0 | 33 | 1 | 9 | 0 | 23 | none (2023-06-27 to 2026-03-18, p=0.57) | none (2023-06-27 to 2026-03-18, p=0.12) |
| INDA | XLF | 0 | 11 | 0 | 33 | 0 | 11 | 0 | 33 | none (2023-07-31 to 2026-04-22, p=0.79) | none (2023-07-31 to 2026-04-22, p=0.352) |
| EPI | XAR | 1 | 0 | 0 | 32 | 1 | 0 | 0 | 31 | none (2023-08-01 to 2026-04-23, p=0.201) | none (2023-08-01 to 2026-04-23, p=0.856) |
| INDA | XAR | 1 | 0 | 0 | 32 | 1 | 0 | 0 | 29 | none (2023-07-31 to 2026-04-22, p=0.22) | none (2023-07-31 to 2026-04-22, p=0.874) |
| EPI | XLE | 14 | 0 | 0 | 31 | 8 | 0 | 0 | 22 | none (2023-07-20 to 2026-04-14, p=0.178) | none (2023-07-20 to 2026-04-14, p=0.671) |
| EPI | IHI | 13 | 0 | 0 | 30 | 13 | 0 | 0 | 26 | none (2023-07-20 to 2026-04-14, p=0.301) | none (2023-07-20 to 2026-04-14, p=0.177) |
| INDA | KBE | 0 | 11 | 0 | 29 | 0 | 11 | 0 | 29 | none (2023-07-31 to 2026-04-22, p=0.206) | none (2023-07-31 to 2026-04-22, p=0.746) |
| INDA | KRE | 0 | 10 | 0 | 29 | 0 | 10 | 0 | 29 | none (2023-07-31 to 2026-04-22, p=0.119) | none (2023-07-31 to 2026-04-22, p=0.415) |
| EPI | XLY | 20 | 0 | 0 | 28 | 20 | 0 | 0 | 11 | none (2023-07-20 to 2026-04-14, p=0.375) | none (2023-07-20 to 2026-04-14, p=0.0626) |
| EPI | IBB | 15 | 0 | 0 | 28 | 15 | 0 | 0 | 9 | none (2023-07-20 to 2026-04-14, p=0.465) | none (2023-07-20 to 2026-04-14, p=0.149) |
| INDA | IHI | 0 | 0 | 0 | 27 | 0 | 0 | 0 | 24 | none (2023-07-31 to 2026-04-22, p=0.258) | none (2023-07-31 to 2026-04-22, p=0.276) |
| EPI | SMH | 23 | 0 | 0 | 25 | 18 | 0 | 0 | 21 | none (2023-07-20 to 2026-04-14, p=0.806) | none (2023-07-20 to 2026-04-14, p=0.601) |
| EPI | XLI | 15 | 0 | 0 | 25 | 15 | 0 | 0 | 16 | none (2023-07-20 to 2026-04-14, p=0.13) | none (2023-07-20 to 2026-04-14, p=0.501) |
| INDA | OIH | 0 | 1 | 0 | 25 | 0 | 1 | 0 | 9 | none (2023-07-31 to 2026-04-22, p=0.536) | none (2023-07-31 to 2026-04-22, p=0.575) |
| INDA | XLI | 0 | 0 | 0 | 25 | 0 | 0 | 0 | 23 | none (2023-07-31 to 2026-04-22, p=0.104) | none (2023-07-31 to 2026-04-22, p=0.558) |
| INDA | XLE | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 22 | none (2023-07-31 to 2026-04-22, p=0.154) | none (2023-07-31 to 2026-04-22, p=0.586) |
| INDA | IYT | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 11 | none (2023-07-31 to 2026-04-22, p=0.603) | none (2023-07-31 to 2026-04-22, p=0.627) |
| INDA | PICK | 0 | 0 | 0 | 23 | 0 | 0 | 0 | 13 | none (2023-07-31 to 2026-04-22, p=0.69) | none (2023-07-31 to 2026-04-22, p=0.437) |
| EPI | OIH | 20 | 0 | 0 | 21 | 20 | 0 | 0 | 9 | none (2023-07-20 to 2026-04-14, p=0.557) | none (2023-07-20 to 2026-04-14, p=0.71) |
| INDA | XLY | 0 | 0 | 0 | 21 | 0 | 0 | 0 | 10 | none (2023-07-31 to 2026-04-22, p=0.337) | none (2023-07-31 to 2026-04-22, p=0.0691) |
| INDA | IBB | 0 | 1 | 0 | 20 | 0 | 1 | 0 | 13 | none (2023-07-31 to 2026-04-22, p=0.438) | none (2023-07-31 to 2026-04-22, p=0.207) |
| INDA | IGV | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 7 | none (2023-07-31 to 2026-04-22, p=0.511) | none (2023-07-31 to 2026-04-22, p=0.0957) |
| EPI | SKYY | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 16 | none (2023-07-26 to 2026-04-20, p=0.753) | none (2023-07-26 to 2026-04-20, p=0.435) |
| INDA | CARZ | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 7 | none (2023-07-31 to 2026-04-22, p=0.194) | none (2023-07-31 to 2026-04-22, p=0.91) |
| EPI | REMX | 14 | 0 | 0 | 16 | 8 | 0 | 0 | 16 | none (2023-07-24 to 2026-04-15, p=0.535) | none (2023-07-24 to 2026-04-15, p=0.209) |
| INDA | REMX | 11 | 0 | 0 | 16 | 5 | 0 | 0 | 11 | none (2023-07-31 to 2026-04-22, p=0.69) | none (2023-07-31 to 2026-04-22, p=0.228) |
| INDA | SMH | 4 | 0 | 0 | 16 | 4 | 0 | 0 | 14 | none (2023-07-31 to 2026-04-22, p=0.83) | none (2023-07-31 to 2026-04-22, p=0.388) |
| EPI | PICK | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 7 | none (2023-07-27 to 2026-04-21, p=0.685) | none (2023-07-27 to 2026-04-21, p=0.503) |
| EPI | HACK | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 16 | none (2023-06-29 to 2026-03-19, p=0.661) | none (2023-06-29 to 2026-03-19, p=0.7) |
| EPI | MOO | 19 | 0 | 0 | 15 | 16 | 0 | 0 | 13 | none (2023-07-20 to 2026-04-14, p=0.105) | none (2023-07-20 to 2026-04-14, p=0.38) |
| EPI | XBI | 15 | 3 | 0 | 15 | 15 | 3 | 0 | 8 | none (2023-07-20 to 2026-04-14, p=0.0689) | none (2023-07-20 to 2026-04-14, p=0.0953) |
| INDA | SKYY | 0 | 0 | 0 | 15 | 0 | 0 | 0 | 6 | none (2023-07-31 to 2026-04-22, p=0.763) | none (2023-07-31 to 2026-04-22, p=0.354) |
| EPI | PBJ | 19 | 4 | 0 | 14 | 18 | 4 | 0 | 6 | none (2023-07-20 to 2026-04-14, p=0.567) | none (2023-07-20 to 2026-04-14, p=0.12) |
| INDA | COPX | 6 | 0 | 0 | 14 | 5 | 0 | 0 | 13 | none (2023-07-31 to 2026-04-22, p=0.308) | none (2023-07-31 to 2026-04-22, p=0.722) |
| EPI | XRT | 20 | 0 | 0 | 12 | 20 | 0 | 0 | 10 | none (2023-07-20 to 2026-04-14, p=0.42) | none (2023-07-20 to 2026-04-14, p=0.196) |
| INDA | XBI | 0 | 3 | 0 | 12 | 0 | 2 | 0 | 7 | none (2023-07-31 to 2026-04-22, p=0.0628) | none (2023-07-31 to 2026-04-22, p=0.159) |
| INDA | MOO | 1 | 0 | 0 | 12 | 1 | 0 | 0 | 12 | none (2023-07-31 to 2026-04-22, p=0.0686) | none (2023-07-31 to 2026-04-22, p=0.439) |
| INDA | ICLN | 9 | 0 | 0 | 11 | 2 | 0 | 0 | 10 | none (2023-07-31 to 2026-04-22, p=0.104) | none (2023-07-31 to 2026-04-22, p=0.561) |
| INDA | SOXX | 6 | 0 | 0 | 11 | 5 | 0 | 0 | 5 | none (2023-07-31 to 2026-04-22, p=0.45) | none (2023-07-31 to 2026-04-22, p=0.659) |
| INDA | HACK | 0 | 0 | 0 | 11 | 0 | 0 | 0 | 6 | none (2023-06-29 to 2026-03-19, p=0.661) | none (2023-06-29 to 2026-03-19, p=0.581) |
| EPI | ICLN | 22 | 0 | 0 | 10 | 12 | 0 | 0 | 10 | none (2023-07-20 to 2026-04-14, p=0.147) | none (2023-07-20 to 2026-04-14, p=0.507) |
| EPI | CARZ | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 5 | none (2023-07-10 to 2026-03-26, p=0.0872) | none (2023-07-10 to 2026-03-26, p=0.759) |
| EPI | XME | 18 | 0 | 0 | 7 | 18 | 0 | 0 | 7 | none (2023-07-20 to 2026-04-14, p=0.842) | none (2023-07-20 to 2026-04-14, p=0.514) |
| EPI | COPX | 6 | 0 | 0 | 7 | 4 | 0 | 0 | 7 | none (2023-07-20 to 2026-04-14, p=0.333) | none (2023-07-20 to 2026-04-14, p=0.95) |
| INDA | PBJ | 0 | 3 | 0 | 7 | 0 | 3 | 0 | 2 | none (2023-07-31 to 2026-04-22, p=0.425) | none (2023-07-31 to 2026-04-22, p=0.241) |
| INDA | XRT | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 2 | none (2023-07-31 to 2026-04-22, p=0.317) | none (2023-07-31 to 2026-04-22, p=0.269) |
| EPI | TAN | 22 | 0 | 0 | 1 | 19 | 0 | 0 | 1 | none (2023-07-27 to 2026-04-21, p=0.103) | none (2023-07-27 to 2026-04-21, p=0.489) |
| INDA | TAN | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | none (2023-07-31 to 2026-04-22, p=0.105) | none (2023-07-31 to 2026-04-22, p=0.533) |
| INDA | XME | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-31 to 2026-04-22, p=0.901) | none (2023-07-31 to 2026-04-22, p=0.237) |
| INDA | DRIV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-26 to 2026-04-20, p=0.76) | none (2023-07-26 to 2026-04-20, p=0.231) |
| EPI | DRIV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-26 to 2026-04-20, p=0.76) | none (2023-07-26 to 2026-04-20, p=0.276) |

### Japan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWJ | XLF | 62 | 0 | 0 | 79 | 27 | 0 | 0 | 24 | positive (2023-08-03 to 2026-04-07, p=0.0162) | none (2023-08-03 to 2026-04-07, p=0.366) |
| DXJ | IHI | 43 | 0 | 0 | 70 | 23 | 0 | 0 | 25 | none (2023-08-22 to 2026-04-22, p=0.207) | negative (2023-08-22 to 2026-04-22, p=0.0159) |
| EWJ | XLY | 77 | 0 | 0 | 65 | 31 | 0 | 0 | 24 | positive (2023-08-03 to 2026-04-07, p=0.0114) | negative (2023-08-03 to 2026-04-07, p=0.0393) |
| EWJ | XLI | 59 | 0 | 0 | 64 | 27 | 0 | 0 | 26 | positive (2023-08-03 to 2026-04-07, p=0.00148) | none (2023-08-03 to 2026-04-07, p=0.42) |
| EWJ | IGV | 64 | 0 | 0 | 56 | 33 | 0 | 0 | 19 | positive (2023-08-03 to 2026-04-07, p=0.0304) | negative (2023-08-03 to 2026-04-07, p=0.0367) |
| DXJ | IGV | 56 | 0 | 0 | 48 | 31 | 0 | 0 | 22 | positive (2023-08-22 to 2026-04-22, p=0.0188) | negative (2023-08-22 to 2026-04-22, p=0.0486) |
| EWJ | KBE | 39 | 0 | 0 | 47 | 28 | 0 | 0 | 21 | none (2023-08-15 to 2026-04-15, p=0.0568) | none (2023-08-15 to 2026-04-15, p=0.813) |
| EWJ | IBB | 54 | 0 | 0 | 46 | 26 | 0 | 0 | 41 | none (2023-08-09 to 2026-04-13, p=0.0514) | none (2023-08-09 to 2026-04-13, p=0.108) |
| EWJ | IHI | 45 | 0 | 0 | 44 | 25 | 0 | 0 | 21 | none (2023-08-17 to 2026-04-20, p=0.184) | negative (2023-08-17 to 2026-04-20, p=0.0422) |
| EWJ | XLP | 4 | 1 | 0 | 42 | 2 | 1 | 0 | 18 | none (2023-08-03 to 2026-04-07, p=0.512) | none (2023-08-03 to 2026-04-07, p=0.313) |
| EWJ | XLE | 88 | 4 | 0 | 41 | 27 | 4 | 0 | 26 | positive (2023-08-03 to 2026-04-07, p=0.0421) | none (2023-08-03 to 2026-04-07, p=0.472) |
| EWJ | SMH | 81 | 0 | 0 | 39 | 35 | 0 | 0 | 15 | positive (2023-07-31 to 2026-03-31, p=0.000374) | none (2023-07-31 to 2026-03-31, p=0.0622) |
| EWJ | IYT | 65 | 0 | 0 | 39 | 32 | 0 | 0 | 23 | positive (2023-08-15 to 2026-04-15, p=0.00329) | none (2023-08-15 to 2026-04-15, p=0.748) |
| EWJ | OIH | 89 | 0 | 0 | 36 | 44 | 0 | 0 | 25 | positive (2023-08-23 to 2026-04-23, p=0.0122) | none (2023-08-23 to 2026-04-23, p=0.581) |
| EWJ | XBI | 56 | 0 | 0 | 36 | 26 | 0 | 0 | 21 | positive (2023-08-09 to 2026-04-13, p=0.0106) | none (2023-08-09 to 2026-04-13, p=0.176) |
| EWJ | ITA | 80 | 0 | 0 | 35 | 39 | 0 | 0 | 18 | positive (2023-08-17 to 2026-04-20, p=0.00241) | none (2023-08-17 to 2026-04-20, p=0.536) |
| EWJ | XME | 52 | 0 | 0 | 35 | 26 | 0 | 0 | 25 | positive (2023-08-28 to 2026-04-29, p=0.00242) | none (2023-08-28 to 2026-04-29, p=0.429) |
| EWJ | SOXX | 84 | 0 | 0 | 33 | 34 | 0 | 0 | 12 | positive (2023-08-02 to 2026-04-06, p=8.45e-05) | none (2023-08-02 to 2026-04-06, p=0.107) |
| EWJ | TAN | 56 | 0 | 16 | 17 | 38 | 0 | 16 | 16 | positive (2023-08-09 to 2026-04-13, p=0.00376) | none (2023-08-09 to 2026-04-13, p=0.113) |
| DXJ | IBB | 50 | 0 | 0 | 30 | 24 | 0 | 0 | 15 | none (2023-08-22 to 2026-04-22, p=0.053) | negative (2023-08-22 to 2026-04-22, p=0.0466) |
| DXJ | SMH | 76 | 0 | 0 | 27 | 34 | 0 | 0 | 22 | positive (2023-08-22 to 2026-04-22, p=0.000229) | none (2023-08-22 to 2026-04-22, p=0.197) |
| EWJ | KRE | 37 | 0 | 0 | 27 | 25 | 0 | 0 | 25 | none (2023-08-28 to 2026-04-29, p=0.0625) | none (2023-08-28 to 2026-04-29, p=0.933) |
| EWJ | FTXG | 1 | 0 | 0 | 26 | 1 | 0 | 0 | 25 | none (2023-07-27 to 2026-03-30, p=0.713) | none (2023-07-27 to 2026-03-30, p=0.162) |
| EWJ | ICLN | 50 | 0 | 9 | 16 | 37 | 0 | 5 | 15 | positive (2023-08-02 to 2026-04-06, p=0.00103) | none (2023-08-02 to 2026-04-06, p=0.128) |
| DXJ | KRE | 37 | 0 | 0 | 25 | 25 | 0 | 0 | 25 | none (2023-08-28 to 2026-04-29, p=0.0625) | none (2023-08-28 to 2026-04-29, p=0.561) |
| DXJ | FTXG | 1 | 0 | 0 | 25 | 1 | 0 | 0 | 25 | none (2023-07-27 to 2026-03-30, p=0.713) | none (2023-07-27 to 2026-03-30, p=0.214) |
| DXJ | XRT | 75 | 0 | 0 | 24 | 39 | 0 | 0 | 15 | positive (2023-08-28 to 2026-04-29, p=0.00742) | none (2023-08-28 to 2026-04-29, p=0.164) |
| EWJ | PBJ | 38 | 0 | 0 | 24 | 26 | 0 | 0 | 23 | none (2023-08-24 to 2026-04-27, p=0.0929) | none (2023-08-24 to 2026-04-27, p=0.148) |
| DXJ | XLF | 55 | 0 | 0 | 23 | 25 | 0 | 0 | 21 | positive (2023-08-22 to 2026-04-22, p=0.0107) | none (2023-08-22 to 2026-04-22, p=0.274) |
| DXJ | KBE | 35 | 0 | 0 | 23 | 25 | 0 | 0 | 21 | none (2023-08-22 to 2026-04-22, p=0.0562) | none (2023-08-22 to 2026-04-22, p=0.466) |
| EWJ | XRT | 75 | 0 | 0 | 22 | 39 | 0 | 0 | 15 | positive (2023-08-28 to 2026-04-29, p=0.00742) | none (2023-08-28 to 2026-04-29, p=0.196) |
| DXJ | XLY | 74 | 0 | 0 | 22 | 41 | 0 | 0 | 18 | positive (2023-08-22 to 2026-04-22, p=0.00624) | none (2023-08-22 to 2026-04-22, p=0.075) |
| DXJ | PBJ | 36 | 0 | 0 | 22 | 24 | 0 | 0 | 22 | none (2023-08-22 to 2026-04-22, p=0.1) | none (2023-08-22 to 2026-04-22, p=0.186) |
| DXJ | XLP | 5 | 0 | 0 | 22 | 3 | 0 | 0 | 17 | none (2023-08-22 to 2026-04-22, p=0.566) | none (2023-08-22 to 2026-04-22, p=0.232) |
| DXJ | SOXX | 79 | 0 | 0 | 21 | 34 | 0 | 0 | 14 | positive (2023-08-22 to 2026-04-22, p=4.04e-05) | none (2023-08-22 to 2026-04-22, p=0.222) |
| DXJ | ITA | 80 | 0 | 0 | 20 | 38 | 0 | 0 | 17 | positive (2023-08-22 to 2026-04-22, p=0.00261) | none (2023-08-22 to 2026-04-22, p=0.409) |
| EWJ | MOO | 36 | 0 | 0 | 19 | 16 | 0 | 0 | 14 | positive (2023-08-29 to 2026-04-30, p=0.0244) | none (2023-08-29 to 2026-04-30, p=0.207) |
| DXJ | XLI | 59 | 0 | 0 | 18 | 25 | 0 | 0 | 18 | positive (2023-08-22 to 2026-04-22, p=0.00116) | none (2023-08-22 to 2026-04-22, p=0.372) |
| DXJ | TAN | 56 | 0 | 1 | 15 | 38 | 0 | 1 | 15 | positive (2023-08-09 to 2026-04-13, p=0.00376) | none (2023-08-09 to 2026-04-13, p=0.171) |
| DXJ | MOO | 36 | 0 | 0 | 16 | 16 | 0 | 0 | 5 | positive (2023-08-29 to 2026-04-30, p=0.0244) | none (2023-08-29 to 2026-04-30, p=0.396) |
| DXJ | ICLN | 50 | 0 | 0 | 15 | 37 | 0 | 0 | 15 | positive (2023-08-02 to 2026-04-06, p=0.00103) | none (2023-08-02 to 2026-04-06, p=0.156) |
| DXJ | CARZ | 38 | 0 | 0 | 15 | 38 | 0 | 0 | 12 | positive (2023-08-29 to 2026-04-30, p=0.000169) | none (2023-08-29 to 2026-04-30, p=0.101) |
| DXJ | XBI | 55 | 0 | 0 | 14 | 26 | 0 | 0 | 6 | positive (2023-08-22 to 2026-04-22, p=0.01) | none (2023-08-22 to 2026-04-22, p=0.103) |
| DXJ | IYT | 58 | 0 | 0 | 12 | 27 | 0 | 0 | 7 | positive (2023-08-22 to 2026-04-22, p=0.0033) | none (2023-08-22 to 2026-04-22, p=0.643) |
| DXJ | SKYY | 32 | 0 | 0 | 9 | 32 | 0 | 0 | 5 | positive (2023-08-08 to 2026-04-09, p=0.00537) | none (2023-08-08 to 2026-04-09, p=0.0873) |
| EWJ | REMX | 30 | 0 | 0 | 9 | 20 | 0 | 0 | 5 | positive (2023-08-08 to 2026-04-09, p=0.0166) | none (2023-08-08 to 2026-04-09, p=0.155) |
| DXJ | HACK | 36 | 0 | 0 | 8 | 36 | 0 | 0 | 5 | positive (2023-07-26 to 2026-03-26, p=0.0145) | none (2023-07-26 to 2026-03-26, p=0.0751) |
| EWJ | SKYY | 32 | 0 | 0 | 6 | 32 | 0 | 0 | 6 | positive (2023-08-08 to 2026-04-09, p=0.00537) | none (2023-08-08 to 2026-04-09, p=0.0963) |
| DXJ | OIH | 70 | 0 | 4 | 1 | 37 | 0 | 4 | 1 | positive (2023-08-22 to 2026-04-22, p=0.0132) | none (2023-08-22 to 2026-04-22, p=0.681) |
| EWJ | CARZ | 38 | 0 | 0 | 5 | 38 | 0 | 0 | 2 | positive (2023-08-29 to 2026-04-30, p=0.000169) | none (2023-08-29 to 2026-04-30, p=0.14) |
| EWJ | COPX | 19 | 0 | 0 | 5 | 10 | 0 | 0 | 5 | positive (2023-08-16 to 2026-04-16, p=0.000584) | none (2023-08-16 to 2026-04-16, p=0.863) |
| DXJ | XAR | 49 | 0 | 0 | 4 | 39 | 0 | 0 | 3 | positive (2023-08-17 to 2026-04-20, p=0.00491) | none (2023-08-17 to 2026-04-20, p=0.269) |
| DXJ | XLE | 69 | 0 | 0 | 3 | 25 | 0 | 0 | 2 | none (2023-08-22 to 2026-04-22, p=0.0559) | none (2023-08-22 to 2026-04-22, p=0.619) |
| EWJ | XAR | 49 | 0 | 0 | 3 | 39 | 0 | 0 | 3 | positive (2023-08-17 to 2026-04-20, p=0.00491) | none (2023-08-17 to 2026-04-20, p=0.407) |
| DXJ | REMX | 30 | 0 | 0 | 3 | 20 | 0 | 0 | 3 | positive (2023-08-08 to 2026-04-09, p=0.0166) | none (2023-08-08 to 2026-04-09, p=0.315) |
| DXJ | COPX | 19 | 0 | 0 | 3 | 10 | 0 | 0 | 2 | positive (2023-08-16 to 2026-04-16, p=0.000584) | none (2023-08-16 to 2026-04-16, p=0.774) |
| DXJ | XME | 52 | 0 | 0 | 2 | 26 | 0 | 0 | 2 | positive (2023-08-28 to 2026-04-29, p=0.00242) | none (2023-08-28 to 2026-04-29, p=0.627) |
| EWJ | HACK | 36 | 0 | 0 | 2 | 36 | 0 | 0 | 2 | positive (2023-07-26 to 2026-03-26, p=0.0145) | none (2023-07-26 to 2026-03-26, p=0.0636) |
| EWJ | DRIV | 47 | 0 | 0 | 1 | 47 | 0 | 0 | 1 | positive (2023-08-28 to 2026-04-29, p=0.000107) | none (2023-08-28 to 2026-04-29, p=0.131) |
| DXJ | DRIV | 47 | 0 | 0 | 0 | 47 | 0 | 0 | 0 | positive (2023-08-28 to 2026-04-29, p=0.000107) | none (2023-08-28 to 2026-04-29, p=0.169) |
| EWJ | PICK | 34 | 0 | 0 | 0 | 19 | 0 | 0 | 0 | positive (2023-08-21 to 2026-04-21, p=0.000931) | none (2023-08-21 to 2026-04-21, p=0.585) |
| DXJ | PICK | 34 | 0 | 0 | 0 | 19 | 0 | 0 | 0 | positive (2023-08-21 to 2026-04-21, p=0.000931) | none (2023-08-21 to 2026-04-21, p=0.664) |

### Korea

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWY | XLI | 2 | 119 | 0 | 62 | 2 | 36 | 0 | 20 | none (2023-07-31 to 2026-04-29, p=0.19) | none (2023-07-31 to 2026-04-29, p=0.127) |
| EWY | IHI | 0 | 99 | 0 | 55 | 0 | 27 | 0 | 29 | none (2023-06-21 to 2026-03-24, p=0.198) | none (2023-06-21 to 2026-03-24, p=0.15) |
| EWY | IBB | 0 | 130 | 0 | 52 | 0 | 36 | 0 | 28 | none (2023-07-11 to 2026-04-09, p=0.117) | none (2023-07-11 to 2026-04-09, p=0.108) |
| EWY | IGV | 0 | 111 | 0 | 48 | 0 | 36 | 0 | 28 | none (2023-06-28 to 2026-03-31, p=0.873) | negative (2023-06-28 to 2026-03-31, p=0.0464) |
| EWY | XLE | 4 | 80 | 1 | 45 | 3 | 32 | 1 | 29 | positive (2023-07-31 to 2026-04-29, p=0.0234) | none (2023-07-31 to 2026-04-29, p=0.265) |
| EWY | ITA | 1 | 69 | 0 | 46 | 1 | 35 | 0 | 21 | none (2023-06-21 to 2026-03-24, p=0.158) | none (2023-06-21 to 2026-03-24, p=0.556) |
| EWY | XLF | 1 | 112 | 0 | 42 | 1 | 45 | 0 | 26 | none (2023-07-31 to 2026-04-29, p=0.558) | none (2023-07-31 to 2026-04-29, p=0.2) |
| KORU | IHI | 0 | 58 | 0 | 38 | 0 | 28 | 0 | 18 | none (2023-07-05 to 2026-04-06, p=0.113) | none (2023-07-05 to 2026-04-06, p=0.164) |
| EWY | KBE | 0 | 79 | 0 | 36 | 0 | 52 | 0 | 25 | none (2023-07-24 to 2026-04-22, p=0.933) | none (2023-07-24 to 2026-04-22, p=0.271) |
| EWY | KRE | 0 | 66 | 0 | 35 | 0 | 27 | 0 | 11 | none (2023-06-27 to 2026-03-30, p=0.934) | none (2023-06-27 to 2026-03-30, p=0.311) |
| EWY | XLP | 2 | 142 | 0 | 30 | 2 | 51 | 0 | 24 | none (2023-07-31 to 2026-04-29, p=0.0607) | none (2023-07-31 to 2026-04-29, p=0.919) |
| EWY | IYT | 1 | 91 | 0 | 27 | 1 | 35 | 0 | 22 | none (2023-07-20 to 2026-04-21, p=0.565) | none (2023-07-20 to 2026-04-21, p=0.265) |
| KORU | XLP | 2 | 45 | 0 | 25 | 2 | 23 | 0 | 25 | positive (2023-07-05 to 2026-04-06, p=0.0212) | none (2023-07-05 to 2026-04-06, p=0.789) |
| EWY | XBI | 2 | 82 | 0 | 24 | 1 | 25 | 0 | 14 | positive (2023-07-20 to 2026-04-21, p=0.0385) | none (2023-07-20 to 2026-04-21, p=0.211) |
| KORU | IBB | 0 | 43 | 0 | 24 | 0 | 43 | 0 | 24 | none (2023-07-05 to 2026-04-06, p=0.104) | none (2023-07-05 to 2026-04-06, p=0.134) |
| KORU | IGV | 0 | 42 | 0 | 24 | 0 | 20 | 0 | 13 | none (2023-07-05 to 2026-04-06, p=0.968) | none (2023-07-05 to 2026-04-06, p=0.0652) |
| EWY | XLY | 0 | 137 | 0 | 19 | 0 | 40 | 0 | 12 | none (2023-07-31 to 2026-04-29, p=0.379) | none (2023-07-31 to 2026-04-29, p=0.0864) |
| EWY | XME | 1 | 31 | 0 | 14 | 1 | 16 | 0 | 13 | none (2023-06-27 to 2026-03-30, p=0.552) | none (2023-06-27 to 2026-03-30, p=0.115) |
| EWY | SOXX | 0 | 79 | 0 | 11 | 0 | 32 | 0 | 9 | none (2023-06-28 to 2026-03-31, p=0.218) | negative (2023-06-28 to 2026-03-31, p=0.0169) |
| EWY | MOO | 6 | 12 | 0 | 2 | 5 | 3 | 0 | 1 | positive (2023-07-25 to 2026-04-23, p=0.00124) | none (2023-07-25 to 2026-04-23, p=0.262) |
| EWY | XAR | 0 | 32 | 0 | 35 | 0 | 20 | 0 | 32 | none (2023-07-19 to 2026-04-20, p=0.124) | none (2023-07-19 to 2026-04-20, p=0.374) |
| EWY | SKYY | 0 | 45 | 0 | 32 | 0 | 44 | 0 | 32 | none (2023-07-11 to 2026-04-09, p=0.762) | none (2023-07-11 to 2026-04-09, p=0.0674) |
| EWY | OIH | 5 | 30 | 0 | 32 | 3 | 12 | 0 | 24 | positive (2023-07-24 to 2026-04-22, p=0.00942) | none (2023-07-24 to 2026-04-22, p=0.435) |
| KORU | SKYY | 0 | 43 | 0 | 27 | 0 | 23 | 0 | 13 | none (2023-07-05 to 2026-04-06, p=0.809) | none (2023-07-05 to 2026-04-06, p=0.0554) |
| KORU | ICLN | 10 | 1 | 26 | 0 | 10 | 1 | 17 | 0 | positive (2023-07-05 to 2026-04-06, p=0.0177) | none (2023-07-05 to 2026-04-06, p=0.172) |
| EWY | CARZ | 0 | 20 | 0 | 24 | 0 | 8 | 0 | 18 | none (2023-07-31 to 2026-04-29, p=0.531) | negative (2023-07-31 to 2026-04-29, p=0.00323) |
| EWY | HACK | 0 | 23 | 0 | 18 | 0 | 22 | 0 | 18 | none (2023-07-06 to 2026-04-07, p=0.655) | none (2023-07-06 to 2026-04-07, p=0.16) |
| KORU | SMH | 0 | 17 | 7 | 10 | 0 | 12 | 7 | 8 | none (2023-07-05 to 2026-04-06, p=0.558) | negative (2023-07-05 to 2026-04-06, p=0.0201) |
| EWY | XRT | 3 | 44 | 0 | 15 | 3 | 15 | 0 | 11 | none (2023-06-27 to 2026-03-30, p=0.161) | none (2023-06-27 to 2026-03-30, p=0.231) |
| KORU | XBI | 2 | 37 | 0 | 15 | 2 | 30 | 0 | 10 | positive (2023-07-05 to 2026-04-06, p=0.0317) | none (2023-07-05 to 2026-04-06, p=0.268) |
| KORU | XAR | 0 | 32 | 0 | 14 | 0 | 19 | 0 | 11 | none (2023-07-05 to 2026-04-06, p=0.118) | none (2023-07-05 to 2026-04-06, p=0.495) |
| KORU | HACK | 0 | 23 | 0 | 14 | 0 | 22 | 0 | 11 | none (2023-07-06 to 2026-04-07, p=0.655) | none (2023-07-06 to 2026-04-07, p=0.186) |
| FLKR | IGV | 0 | 8 | 0 | 14 | 0 | 5 | 0 | 13 | none (2023-07-27 to 2026-04-28, p=0.838) | none (2023-07-27 to 2026-04-28, p=0.124) |
| EWY | TAN | 11 | 20 | 9 | 4 | 11 | 14 | 9 | 2 | positive (2023-06-22 to 2026-03-25, p=0.0449) | none (2023-06-22 to 2026-03-25, p=0.188) |
| EWY | SMH | 0 | 99 | 0 | 12 | 0 | 51 | 0 | 9 | none (2023-07-12 to 2026-04-13, p=0.551) | negative (2023-07-12 to 2026-04-13, p=0.03) |
| KORU | SOXX | 0 | 14 | 4 | 8 | 0 | 10 | 3 | 4 | none (2023-07-05 to 2026-04-06, p=0.301) | negative (2023-07-05 to 2026-04-06, p=0.0196) |
| KORU | XLY | 0 | 45 | 0 | 11 | 0 | 25 | 0 | 11 | none (2023-07-05 to 2026-04-06, p=0.426) | none (2023-07-05 to 2026-04-06, p=0.11) |
| KORU | XRT | 4 | 30 | 0 | 11 | 4 | 11 | 0 | 11 | none (2023-07-05 to 2026-04-06, p=0.127) | none (2023-07-05 to 2026-04-06, p=0.317) |
| FLKR | FTXG | 2 | 0 | 0 | 11 | 2 | 0 | 0 | 8 | none (2023-07-27 to 2026-04-28, p=0.06) | none (2023-07-27 to 2026-04-28, p=0.373) |
| KORU | XLI | 2 | 42 | 0 | 10 | 2 | 20 | 0 | 8 | none (2023-07-05 to 2026-04-06, p=0.187) | none (2023-07-05 to 2026-04-06, p=0.155) |
| KORU | CARZ | 0 | 16 | 0 | 10 | 0 | 7 | 0 | 4 | none (2023-07-05 to 2026-04-06, p=0.461) | negative (2023-07-05 to 2026-04-06, p=0.00453) |
| FLKR | ICLN | 12 | 0 | 10 | 0 | 12 | 0 | 9 | 0 | positive (2023-07-27 to 2026-04-28, p=0.026) | none (2023-07-27 to 2026-04-28, p=0.0702) |
| KORU | TAN | 10 | 0 | 9 | 1 | 10 | 0 | 8 | 1 | positive (2023-07-05 to 2026-04-06, p=0.0255) | none (2023-07-05 to 2026-04-06, p=0.187) |
| EWY | ICLN | 12 | 20 | 9 | 0 | 12 | 19 | 8 | 0 | positive (2023-07-26 to 2026-04-27, p=0.024) | none (2023-07-26 to 2026-04-27, p=0.0716) |
| KORU | XLE | 4 | 20 | 0 | 9 | 3 | 20 | 0 | 8 | positive (2023-07-05 to 2026-04-06, p=0.0154) | none (2023-07-05 to 2026-04-06, p=0.185) |
| KORU | XLF | 0 | 21 | 0 | 9 | 0 | 18 | 0 | 4 | none (2023-07-05 to 2026-04-06, p=0.571) | none (2023-07-05 to 2026-04-06, p=0.163) |
| FLKR | TAN | 12 | 0 | 9 | 0 | 12 | 0 | 9 | 0 | positive (2023-07-27 to 2026-04-28, p=0.0403) | none (2023-07-27 to 2026-04-28, p=0.0799) |
| KORU | ITA | 0 | 34 | 0 | 8 | 0 | 22 | 0 | 5 | none (2023-07-05 to 2026-04-06, p=0.184) | none (2023-07-05 to 2026-04-06, p=0.481) |
| KORU | KBE | 0 | 25 | 0 | 8 | 0 | 12 | 0 | 4 | none (2023-07-05 to 2026-04-06, p=0.944) | none (2023-07-05 to 2026-04-06, p=0.275) |
| KORU | KRE | 0 | 21 | 0 | 8 | 0 | 8 | 0 | 6 | none (2023-07-05 to 2026-04-06, p=0.963) | none (2023-07-05 to 2026-04-06, p=0.35) |
| FLKR | XLP | 2 | 19 | 0 | 8 | 2 | 15 | 0 | 4 | none (2023-07-27 to 2026-04-28, p=0.0626) | none (2023-07-27 to 2026-04-28, p=0.938) |
| FLKR | CARZ | 0 | 3 | 0 | 8 | 0 | 3 | 0 | 3 | none (2023-07-27 to 2026-04-28, p=0.523) | negative (2023-07-27 to 2026-04-28, p=0.00212) |
| EWY | PBJ | 2 | 67 | 0 | 7 | 2 | 27 | 0 | 5 | none (2023-07-31 to 2026-04-29, p=0.0695) | none (2023-07-31 to 2026-04-29, p=0.329) |
| KORU | PBJ | 2 | 34 | 0 | 5 | 2 | 25 | 0 | 4 | positive (2023-07-05 to 2026-04-06, p=0.0413) | none (2023-07-05 to 2026-04-06, p=0.443) |
| EWY | REMX | 2 | 21 | 0 | 5 | 1 | 9 | 0 | 5 | none (2023-07-06 to 2026-04-07, p=0.323) | none (2023-07-06 to 2026-04-07, p=0.0746) |
| EWY | FTXG | 2 | 1 | 0 | 4 | 2 | 1 | 0 | 4 | positive (2023-07-06 to 2026-04-07, p=0.0489) | none (2023-07-06 to 2026-04-07, p=0.309) |
| KORU | FTXG | 2 | 1 | 0 | 4 | 2 | 1 | 0 | 4 | positive (2023-07-06 to 2026-04-07, p=0.0489) | none (2023-07-06 to 2026-04-07, p=0.33) |
| KORU | COPX | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | none (2023-07-05 to 2026-04-06, p=0.26) | none (2023-07-05 to 2026-04-06, p=0.234) |
| KORU | MOO | 5 | 4 | 2 | 1 | 5 | 2 | 2 | 1 | positive (2023-07-05 to 2026-04-06, p=0.000574) | none (2023-07-05 to 2026-04-06, p=0.322) |
| KORU | OIH | 5 | 14 | 0 | 2 | 3 | 11 | 0 | 2 | positive (2023-07-05 to 2026-04-06, p=0.00895) | none (2023-07-05 to 2026-04-06, p=0.365) |
| KORU | XME | 1 | 12 | 2 | 0 | 1 | 8 | 1 | 0 | none (2023-07-05 to 2026-04-06, p=0.449) | none (2023-07-05 to 2026-04-06, p=0.157) |
| FLKR | SMH | 0 | 12 | 0 | 2 | 0 | 12 | 0 | 2 | none (2023-07-27 to 2026-04-28, p=0.491) | negative (2023-07-27 to 2026-04-28, p=0.0335) |
| FLKR | SOXX | 0 | 11 | 0 | 2 | 0 | 10 | 0 | 2 | none (2023-07-27 to 2026-04-28, p=0.27) | negative (2023-07-27 to 2026-04-28, p=0.0394) |
| FLKR | IBB | 0 | 4 | 0 | 2 | 0 | 4 | 0 | 2 | none (2023-07-27 to 2026-04-28, p=0.139) | none (2023-07-27 to 2026-04-28, p=0.0867) |
| KORU | IYT | 0 | 38 | 0 | 1 | 0 | 24 | 0 | 1 | none (2023-07-05 to 2026-04-06, p=0.58) | none (2023-07-05 to 2026-04-06, p=0.266) |
| EWY | PICK | 2 | 21 | 0 | 1 | 2 | 14 | 0 | 1 | none (2023-07-20 to 2026-04-21, p=0.276) | none (2023-07-20 to 2026-04-21, p=0.0939) |
| FLKR | SKYY | 0 | 5 | 0 | 1 | 0 | 5 | 0 | 1 | none (2023-07-27 to 2026-04-28, p=0.603) | none (2023-07-27 to 2026-04-28, p=0.143) |
| KORU | REMX | 1 | 22 | 0 | 0 | 1 | 9 | 0 | 0 | none (2023-07-05 to 2026-04-06, p=0.32) | none (2023-07-05 to 2026-04-06, p=0.0922) |
| KORU | PICK | 2 | 20 | 0 | 0 | 2 | 11 | 0 | 0 | none (2023-07-05 to 2026-04-06, p=0.228) | none (2023-07-05 to 2026-04-06, p=0.208) |
| FLKR | IHI | 0 | 20 | 0 | 0 | 0 | 20 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.174) | none (2023-07-27 to 2026-04-28, p=0.103) |
| FLKR | XLY | 0 | 9 | 0 | 0 | 0 | 6 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.382) | none (2023-07-27 to 2026-04-28, p=0.0846) |
| FLKR | REMX | 3 | 5 | 0 | 0 | 1 | 5 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.32) | none (2023-07-27 to 2026-04-28, p=0.105) |
| FLKR | MOO | 7 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | positive (2023-07-27 to 2026-04-28, p=0.000994) | none (2023-07-27 to 2026-04-28, p=0.31) |
| FLKR | XLI | 2 | 5 | 0 | 0 | 2 | 5 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.227) | none (2023-07-27 to 2026-04-28, p=0.146) |
| FLKR | XBI | 2 | 3 | 0 | 0 | 1 | 3 | 0 | 0 | positive (2023-07-27 to 2026-04-28, p=0.0378) | none (2023-07-27 to 2026-04-28, p=0.203) |
| FLKR | OIH | 4 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | positive (2023-07-27 to 2026-04-28, p=0.00897) | none (2023-07-27 to 2026-04-28, p=0.495) |
| FLKR | HACK | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.518) | none (2023-07-27 to 2026-04-28, p=0.349) |
| FLKR | XLE | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | positive (2023-07-27 to 2026-04-28, p=0.019) | none (2023-07-27 to 2026-04-28, p=0.226) |
| FLKR | IYT | 1 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.58) | none (2023-07-27 to 2026-04-28, p=0.402) |
| FLKR | XRT | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.128) | none (2023-07-27 to 2026-04-28, p=0.233) |
| FLKR | PBJ | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.0795) | none (2023-07-27 to 2026-04-28, p=0.348) |
| FLKR | PICK | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.234) | none (2023-07-27 to 2026-04-28, p=0.0905) |
| EWY | DRIV | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0627) |
| FLKR | DRIV | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0782) |
| KORU | DRIV | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | none (2023-07-20 to 2026-04-21, p=0.117) | none (2023-07-20 to 2026-04-21, p=0.0839) |
| FLKR | XME | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.388) | none (2023-07-27 to 2026-04-28, p=0.0799) |
| FLKR | XAR | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.132) | none (2023-07-27 to 2026-04-28, p=0.288) |
| FLKR | XLF | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.595) | none (2023-07-27 to 2026-04-28, p=0.203) |
| EWY | COPX | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-13 to 2026-04-14, p=0.281) | none (2023-07-13 to 2026-04-14, p=0.209) |
| FLKR | COPX | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.283) | none (2023-07-27 to 2026-04-28, p=0.14) |
| FLKR | ITA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.225) | none (2023-07-27 to 2026-04-28, p=0.247) |
| FLKR | KRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.985) | none (2023-07-27 to 2026-04-28, p=0.319) |
| FLKR | KBE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none (2023-07-27 to 2026-04-28, p=0.978) | none (2023-07-27 to 2026-04-28, p=0.259) |

### Taiwan

| Proxy | Cause | Foreign + | Foreign - | Proxy + | Proxy - | Longest Foreign + | Longest Foreign - | Longest Proxy + | Longest Proxy - | Latest Foreign | Latest Proxy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| EWT | XLF | 47 | 90 | 0 | 81 | 37 | 46 | 0 | 38 | positive (2023-07-17 to 2026-04-28, p=0.00137) | none (2023-07-17 to 2026-04-28, p=0.14) |
| EWT | IHI | 41 | 48 | 0 | 80 | 29 | 48 | 0 | 26 | positive (2023-06-08 to 2026-03-30, p=0.0196) | negative (2023-06-08 to 2026-03-30, p=0.0422) |
| EWT | XLI | 69 | 81 | 0 | 75 | 37 | 40 | 0 | 27 | positive (2023-07-17 to 2026-04-28, p=1.34e-09) | none (2023-07-17 to 2026-04-28, p=0.149) |
| EWT | IBB | 41 | 84 | 0 | 68 | 29 | 32 | 0 | 29 | positive (2023-06-26 to 2026-04-09, p=0.00542) | negative (2023-06-26 to 2026-04-09, p=0.036) |
| EWT | IGV | 55 | 70 | 0 | 68 | 30 | 40 | 0 | 26 | positive (2023-06-14 to 2026-04-06, p=0.0255) | negative (2023-06-14 to 2026-04-06, p=0.0219) |
| EWT | XLY | 73 | 83 | 0 | 56 | 72 | 40 | 0 | 25 | positive (2023-07-17 to 2026-04-28, p=9.45e-08) | none (2023-07-17 to 2026-04-28, p=0.0725) |
| EWT | XLP | 14 | 76 | 0 | 51 | 6 | 47 | 0 | 25 | positive (2023-07-17 to 2026-04-28, p=0.0102) | none (2023-07-17 to 2026-04-28, p=0.72) |
| EWT | SMH | 74 | 63 | 0 | 34 | 37 | 31 | 0 | 16 | positive (2023-07-17 to 2026-04-28, p=9.4e-06) | negative (2023-07-17 to 2026-04-28, p=0.0281) |
| EWT | ITA | 70 | 36 | 0 | 58 | 69 | 36 | 0 | 33 | positive (2023-06-08 to 2026-03-30, p=5.03e-05) | none (2023-06-08 to 2026-03-30, p=0.437) |
| EWT | IYT | 61 | 50 | 0 | 54 | 36 | 44 | 0 | 26 | positive (2023-06-06 to 2026-03-25, p=0.0046) | negative (2023-06-06 to 2026-03-25, p=0.049) |
| EWT | KBE | 34 | 50 | 0 | 52 | 34 | 50 | 0 | 26 | positive (2023-06-07 to 2026-03-26, p=0.0357) | none (2023-06-07 to 2026-03-26, p=0.262) |
| EWT | KRE | 31 | 47 | 0 | 52 | 30 | 47 | 0 | 26 | positive (2023-06-15 to 2026-04-07, p=0.0194) | none (2023-06-15 to 2026-04-07, p=0.365) |
| EWT | XLE | 48 | 51 | 0 | 47 | 39 | 29 | 0 | 31 | none (2023-07-17 to 2026-04-28, p=0.088) | none (2023-07-17 to 2026-04-28, p=0.172) |
| EWT | OIH | 50 | 37 | 0 | 44 | 31 | 22 | 0 | 31 | positive (2023-07-11 to 2026-04-22, p=0.00329) | none (2023-07-11 to 2026-04-22, p=0.23) |
| EWT | FTXG | 0 | 0 | 0 | 42 | 0 | 0 | 0 | 41 | none (2023-06-12 to 2026-03-31, p=0.0758) | none (2023-06-12 to 2026-03-31, p=0.384) |
| EWT | XAR | 66 | 0 | 0 | 37 | 66 | 0 | 0 | 37 | positive (2023-07-12 to 2026-04-23, p=3.5e-05) | none (2023-07-12 to 2026-04-23, p=0.267) |
| EWT | SOXX | 78 | 54 | 0 | 36 | 41 | 32 | 0 | 22 | positive (2023-06-13 to 2026-04-01, p=5.28e-06) | negative (2023-06-13 to 2026-04-01, p=0.0111) |
| EWT | XBI | 38 | 50 | 0 | 35 | 22 | 50 | 0 | 26 | positive (2023-07-13 to 2026-04-27, p=0.00291) | none (2023-07-13 to 2026-04-27, p=0.0824) |
| EWT | CARZ | 84 | 0 | 0 | 28 | 37 | 0 | 0 | 27 | positive (2023-06-06 to 2026-03-25, p=0.0267) | negative (2023-06-06 to 2026-03-25, p=0.0155) |
| EWT | XME | 69 | 25 | 0 | 24 | 33 | 22 | 0 | 22 | positive (2023-06-15 to 2026-04-07, p=0.000104) | none (2023-06-15 to 2026-04-07, p=0.183) |
| EWT | SKYY | 49 | 0 | 0 | 20 | 30 | 0 | 0 | 10 | positive (2023-06-28 to 2026-04-14, p=0.00476) | negative (2023-06-28 to 2026-04-14, p=0.0483) |
| EWT | XRT | 54 | 35 | 0 | 18 | 54 | 35 | 0 | 11 | positive (2023-06-15 to 2026-04-07, p=0.00035) | none (2023-06-15 to 2026-04-07, p=0.0795) |
| EWT | MOO | 74 | 20 | 0 | 17 | 65 | 11 | 0 | 5 | positive (2023-06-06 to 2026-03-25, p=0.000398) | none (2023-06-06 to 2026-03-25, p=0.151) |
| EWT | PICK | 66 | 0 | 0 | 16 | 64 | 0 | 0 | 11 | positive (2023-07-10 to 2026-04-21, p=5.15e-06) | none (2023-07-10 to 2026-04-21, p=0.129) |
| EWT | TAN | 63 | 12 | 5 | 10 | 41 | 12 | 3 | 10 | positive (2023-06-13 to 2026-04-01, p=0.000107) | none (2023-06-13 to 2026-04-01, p=0.233) |
| EWT | HACK | 52 | 0 | 0 | 10 | 30 | 0 | 0 | 4 | positive (2023-06-15 to 2026-04-07, p=0.0087) | negative (2023-06-15 to 2026-04-07, p=0.0322) |
| EWT | PBJ | 23 | 36 | 0 | 8 | 8 | 36 | 0 | 3 | positive (2023-06-20 to 2026-04-08, p=0.00483) | none (2023-06-20 to 2026-04-08, p=0.247) |
| EWT | REMX | 53 | 0 | 0 | 6 | 30 | 0 | 0 | 6 | positive (2023-06-15 to 2026-04-07, p=0.000803) | none (2023-06-15 to 2026-04-07, p=0.188) |
| EWT | DRIV | 42 | 0 | 0 | 2 | 37 | 0 | 0 | 2 | positive (2023-07-05 to 2026-04-16, p=5.53e-09) | none (2023-07-05 to 2026-04-16, p=0.052) |
| EWT | ICLN | 68 | 21 | 0 | 1 | 47 | 21 | 0 | 1 | positive (2023-06-07 to 2026-03-26, p=1.2e-05) | none (2023-06-07 to 2026-03-26, p=0.219) |
| EWT | COPX | 71 | 0 | 0 | 0 | 64 | 0 | 0 | 0 | positive (2023-06-15 to 2026-04-07, p=1.2e-05) | none (2023-06-15 to 2026-04-07, p=0.262) |

## Notes

- `Foreign` means US cause at t0 versus the foreign index next-session open-to-close return.
- `Proxy` means US cause at t0 versus the tradable ETF next-session close-to-close return.
- This is research evidence only. It does not promote any pair to live trading.
- Daily US close/open is the research proxy for the pre-close event move.