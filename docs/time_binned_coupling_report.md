# Time-Binned Coupling Report

Question: was 2019-2022 a real signed coupling regime, and could it have been detected without hindsight?

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Focus period: 2019-01-01 to 2022-12-31
- Clean overnight filter: on
- Candidate analyses: 44

## Bottom Line

- 2019-2022 foreign/proxy signed agreements: 4
- 2019-2021 detect then 2022 confirm agreements: 0
- A high score is research priority only; current promotion still needs recent signed foreign/proxy agreement.

## 2019-2022 Ranked Candidates

| Rank | Market | Proxy | Cause | Score | Foreign 2019-2022 | Proxy 2019-2022 | Foreign Interaction | Proxy Interaction | Detect/Test | Risk |
|---:|---|---|---|---:|---|---|---|---|---|---|
| 1 | Korea | EWY | us_basket | 6.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | negative (b=-0.1845, ic=-0.108, p=0.0427, n=756) | none (delta=0.0381, p=0.538, focus n=756) | none (delta=-0.0201, p=0.85, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 2 | Korea | EWY | QQQ | 6.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | negative (b=-0.1426, ic=-0.104, p=0.0444, n=756) | none (delta=-0.0182, p=0.716, focus n=756) | none (delta=-0.0935, p=0.247, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 3 | Korea | EWY | SPY | 6.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | negative (b=-0.1920, ic=-0.108, p=0.0372, n=756) | none (delta=0.0499, p=0.456, focus n=756) | none (delta=0.0387, p=0.726, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 4 | Korea | KORU | SPY | 6.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | negative (b=-0.5408, ic=-0.103, p=0.0415, n=756) | none (delta=-0.0928, p=0.218, focus n=756) | none (delta=-0.0380, p=0.91, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 5 | Taiwan | EWT | DIA | 3.50 | positive (b=0.1263, ic=0.139, p=0.000673, n=745) | negative (b=-0.1802, ic=-0.122, p=0.0343, n=745) | positive (delta=0.2646, p=9.06e-08, focus n=745) | none (delta=0.0984, p=0.325, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 6 | Taiwan | EWT | us_basket | 2.75 | positive (b=0.1084, ic=0.128, p=0.00155, n=745) | negative (b=-0.1737, ic=-0.126, p=0.0174, n=745) | positive (delta=0.2206, p=7.06e-07, focus n=745) | none (delta=0.0401, p=0.643, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 7 | Taiwan | EWT | QQQ | 2.75 | positive (b=0.0742, ic=0.109, p=0.0085, n=745) | negative (b=-0.1267, ic=-0.115, p=0.0232, n=745) | positive (delta=0.1406, p=4.3e-05, focus n=745) | none (delta=-0.0207, p=0.751, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 8 | Taiwan | EWT | SPY | 2.75 | positive (b=0.1094, ic=0.123, p=0.0028, n=745) | negative (b=-0.1830, ic=-0.128, p=0.0128, n=745) | positive (delta=0.2323, p=1.5e-06, focus n=745) | none (delta=0.0817, p=0.356, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 9 | Japan | DXJ | us_basket | 1.75 | none (b=0.0954, ic=0.113, p=0.0549, n=751) | negative (b=-0.1402, ic=-0.108, p=0.0347, n=751) | negative (delta=-0.1853, p=0.0124, focus n=751) | none (delta=-0.0397, p=0.656, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 10 | Japan | DXJ | QQQ | 1.75 | none (b=0.0651, ic=0.095, p=0.0602, n=751) | negative (b=-0.1138, ic=-0.108, p=0.0271, n=751) | negative (delta=-0.1619, p=0.00279, focus n=751) | none (delta=-0.0260, p=0.704, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 11 | Japan | DXJ | SPY | 1.75 | none (b=0.0946, ic=0.108, p=0.0674, n=751) | negative (b=-0.1348, ic=-0.100, p=0.0373, n=751) | negative (delta=-0.1863, p=0.0151, focus n=751) | none (delta=-0.0216, p=0.81, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 12 | ChinaHK | FXI | SPY | 1.75 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | negative (b=-0.1902, ic=-0.097, p=0.0277, n=762) | none (delta=0.0494, p=0.423, focus n=762) | positive (delta=0.2282, p=0.0401, focus n=762) | F none->none; P negative->none; agree=False |  |
| 13 | India | EPI | QQQ | 1.75 | none (b=-0.0279, ic=-0.034, p=0.496, n=754) | negative (b=-0.1607, ic=-0.132, p=0.0348, n=754) | negative (delta=-0.1926, p=0.000243, focus n=754) | none (delta=0.0002, p=0.998, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 14 | Korea | EWY | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.1804, ic=-0.099, p=0.0877, n=756) | none (delta=0.1086, p=0.0991, focus n=756) | none (delta=0.0805, p=0.514, focus n=756) | F none->none; P none->none; agree=False |  |
| 15 | Korea | FLKR | us_basket | 1.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | none (b=-0.1284, ic=-0.078, p=0.136, n=756) | none (delta=-0.1104, p=0.176, focus n=756) | none (delta=0.0509, p=0.686, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 16 | Korea | FLKR | QQQ | 1.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | none (b=-0.0976, ic=-0.074, p=0.125, n=756) | none (delta=-0.0893, p=0.17, focus n=756) | none (delta=0.0533, p=0.572, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 17 | Korea | FLKR | SPY | 1.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | none (b=-0.1388, ic=-0.081, p=0.123, n=756) | none (delta=-0.1260, p=0.142, focus n=756) | none (delta=0.0477, p=0.718, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 18 | Korea | FLKR | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.1231, ic=-0.070, p=0.23, n=756) | none (delta=-0.0884, p=0.3, focus n=756) | none (delta=0.0350, p=0.813, focus n=756) | F none->none; P none->none; agree=False |  |
| 19 | Korea | KORU | us_basket | 1.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | none (b=-0.4697, ic=-0.094, p=0.0518, n=756) | none (delta=-0.0831, p=0.241, focus n=756) | none (delta=0.0134, p=0.966, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 20 | Korea | KORU | QQQ | 1.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | none (b=-0.3437, ic=-0.085, p=0.058, n=756) | none (delta=-0.0730, p=0.202, focus n=756) | none (delta=0.0346, p=0.886, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 21 | Korea | KORU | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.4386, ic=-0.081, p=0.116, n=756) | none (delta=-0.0575, p=0.43, focus n=756) | none (delta=0.0357, p=0.921, focus n=756) | F none->none; P none->none; agree=False |  |
| 22 | ChinaHK | FXI | us_basket | 1.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | negative (b=-0.1823, ic=-0.097, p=0.0354, n=762) | none (delta=0.0369, p=0.536, focus n=762) | none (delta=0.1983, p=0.0743, focus n=762) | F none->none; P negative->none; agree=False |  |
| 23 | ChinaHK | FXI | DIA | 1.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | negative (b=-0.2101, ic=-0.104, p=0.0241, n=762) | none (delta=0.0716, p=0.278, focus n=762) | none (delta=0.2206, p=0.064, focus n=762) | F none->none; P negative->none; agree=False |  |
| 24 | ChinaHK | EWH | us_basket | 1.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | negative (b=-0.1526, ic=-0.117, p=0.0211, n=762) | none (delta=-0.0836, p=0.136, focus n=762) | none (delta=0.0543, p=0.508, focus n=762) | F none->none; P negative->none; agree=False |  |
| 25 | ChinaHK | EWH | QQQ | 1.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | negative (b=-0.1239, ic=-0.118, p=0.0179, n=762) | none (delta=-0.0713, p=0.083, focus n=762) | none (delta=-0.0364, p=0.533, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 26 | ChinaHK | EWH | SPY | 1.00 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | negative (b=-0.1485, ic=-0.109, p=0.0221, n=762) | none (delta=-0.0627, p=0.289, focus n=762) | none (delta=0.1008, p=0.228, focus n=762) | F none->none; P negative->none; agree=False |  |
| 27 | ChinaHK | ASHR | us_basket | 1.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | negative (b=-0.1867, ic=-0.122, p=0.0067, n=762) | none (delta=0.0096, p=0.874, focus n=762) | none (delta=-0.0352, p=0.711, focus n=762) | F none->none; P negative->none; agree=False |  |
| 28 | ChinaHK | ASHR | QQQ | 1.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | negative (b=-0.1232, ic=-0.100, p=0.0272, n=762) | none (delta=0.0015, p=0.975, focus n=762) | none (delta=-0.0063, p=0.934, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 29 | ChinaHK | ASHR | SPY | 1.00 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | negative (b=-0.1908, ic=-0.120, p=0.0046, n=762) | none (delta=0.0154, p=0.805, focus n=762) | none (delta=-0.0372, p=0.698, focus n=762) | F none->none; P negative->none; agree=False |  |
| 30 | ChinaHK | ASHR | DIA | 1.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | negative (b=-0.2240, ic=-0.137, p=0.00308, n=762) | none (delta=0.0160, p=0.814, focus n=762) | none (delta=-0.0682, p=0.509, focus n=762) | F none->none; P negative->none; agree=False |  |
| 31 | India | INDA | QQQ | 1.00 | none (b=-0.0279, ic=-0.034, p=0.496, n=754) | negative (b=-0.1680, ic=-0.129, p=0.0462, n=754) | none (delta=-0.0345, p=0.453, focus n=754) | none (delta=-0.0907, p=0.322, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 32 | Japan | DXJ | DIA | 0.75 | none (b=0.1139, ic=0.126, p=0.0592, n=751) | none (b=-0.1401, ic=-0.101, p=0.0864, n=751) | negative (delta=-0.1733, p=0.0477, focus n=751) | none (delta=-0.0617, p=0.562, focus n=751) | F none->positive; P none->none; agree=False |  |
| 33 | India | EPI | us_basket | 0.75 | none (b=-0.0310, ic=-0.030, p=0.652, n=754) | none (b=-0.1941, ic=-0.128, p=0.0571, n=754) | negative (delta=-0.2163, p=0.00665, focus n=754) | none (delta=0.0704, p=0.548, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 34 | India | EPI | SPY | 0.75 | none (b=-0.0412, ic=-0.038, p=0.585, n=754) | none (b=-0.1887, ic=-0.119, p=0.0631, n=754) | negative (delta=-0.2146, p=0.0125, focus n=754) | none (delta=0.1125, p=0.337, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 35 | Japan | EWJ | us_basket | 0.00 | none (b=0.0954, ic=0.113, p=0.0549, n=751) | none (b=-0.0679, ic=-0.059, p=0.213, n=751) | none (delta=-0.0876, p=0.142, focus n=751) | none (delta=0.0825, p=0.19, focus n=751) | F none->positive; P none->none; agree=False |  |
| 36 | Japan | EWJ | QQQ | 0.00 | none (b=0.0651, ic=0.095, p=0.0602, n=751) | none (b=-0.0581, ic=-0.063, p=0.164, n=751) | none (delta=-0.0453, p=0.27, focus n=751) | none (delta=0.0197, p=0.674, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 37 | Japan | EWJ | SPY | 0.00 | none (b=0.0946, ic=0.108, p=0.0674, n=751) | none (b=-0.0642, ic=-0.054, p=0.241, n=751) | none (delta=-0.1091, p=0.0859, focus n=751) | none (delta=0.1102, p=0.09, focus n=751) | F none->positive; P none->none; agree=False |  |
| 38 | Japan | EWJ | DIA | 0.00 | none (b=0.1139, ic=0.126, p=0.0592, n=751) | none (b=-0.0637, ic=-0.052, p=0.339, n=751) | none (delta=-0.0698, p=0.349, focus n=751) | none (delta=0.1303, p=0.0949, focus n=751) | F none->positive; P none->none; agree=False |  |
| 39 | ChinaHK | FXI | QQQ | 0.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | none (b=-0.1229, ic=-0.081, p=0.0799, n=762) | none (delta=0.0013, p=0.977, focus n=762) | none (delta=0.1294, p=0.155, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 40 | ChinaHK | EWH | DIA | 0.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | none (b=-0.1497, ic=-0.107, p=0.0519, n=762) | none (delta=-0.0139, p=0.821, focus n=762) | none (delta=0.0851, p=0.34, focus n=762) | F none->none; P none->none; agree=False |  |
| 41 | India | INDA | us_basket | 0.00 | none (b=-0.0310, ic=-0.030, p=0.652, n=754) | none (b=-0.2103, ic=-0.130, p=0.0622, n=754) | none (delta=-0.0359, p=0.627, focus n=754) | none (delta=-0.0759, p=0.536, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 42 | India | INDA | SPY | 0.00 | none (b=-0.0412, ic=-0.038, p=0.585, n=754) | none (b=-0.2045, ic=-0.121, p=0.0621, n=754) | none (delta=-0.0425, p=0.598, focus n=754) | none (delta=-0.0519, p=0.668, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 43 | India | INDA | DIA | 0.00 | none (b=-0.0140, ic=-0.013, p=0.882, n=754) | none (b=-0.2136, ic=-0.123, p=0.127, n=754) | none (delta=-0.0179, p=0.857, focus n=754) | none (delta=-0.0483, p=0.748, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 44 | India | EPI | DIA | 0.00 | none (b=-0.0140, ic=-0.013, p=0.882, n=754) | none (b=-0.1872, ic=-0.115, p=0.133, n=754) | none (delta=-0.1950, p=0.0621, focus n=754) | none (delta=0.1210, p=0.38, focus n=754) | F none->none; P none->none; agree=False | alignment |

## Bin Details

### ChinaHK

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| FXI | SPY | foreign | negative (b=-0.146, p=0.0029) | none (b=-0.058, p=0.359) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| FXI | SPY | proxy | negative (b=-0.508, p=1.52e-07) | negative (b=-0.205, p=0.0203) | negative (b=-0.277, p=0.00591) | negative (b=-0.190, p=0.0277) | negative (b=-0.218, p=0.0103) |
| FXI | us_basket | foreign | negative (b=-0.130, p=0.00658) | none (b=-0.035, p=0.581) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| FXI | us_basket | proxy | negative (b=-0.468, p=3.14e-06) | none (b=-0.157, p=0.0775) | negative (b=-0.256, p=0.00678) | negative (b=-0.182, p=0.0354) | negative (b=-0.219, p=0.00819) |
| FXI | DIA | foreign | negative (b=-0.177, p=0.000584) | none (b=-0.059, p=0.385) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| FXI | DIA | proxy | negative (b=-0.530, p=4.1e-07) | negative (b=-0.214, p=0.0229) | negative (b=-0.283, p=0.00631) | negative (b=-0.210, p=0.0241) | negative (b=-0.201, p=0.0427) |
| EWH | us_basket | foreign | none (b=0.025, p=0.416) | none (b=-0.035, p=0.581) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| EWH | us_basket | proxy | negative (b=-0.232, p=4.77e-05) | none (b=0.008, p=0.908) | none (b=-0.101, p=0.116) | negative (b=-0.153, p=0.0211) | none (b=-0.126, p=0.0535) |
| EWH | QQQ | foreign | none (b=0.023, p=0.141) | none (b=0.003, p=0.959) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| EWH | QQQ | proxy | negative (b=-0.092, p=0.00215) | none (b=0.063, p=0.361) | none (b=-0.051, p=0.322) | negative (b=-0.124, p=0.0179) | negative (b=-0.131, p=0.00724) |
| EWH | SPY | foreign | none (b=0.001, p=0.974) | none (b=-0.058, p=0.359) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| EWH | SPY | proxy | negative (b=-0.284, p=6.68e-06) | none (b=-0.037, p=0.598) | none (b=-0.119, p=0.0793) | negative (b=-0.149, p=0.0221) | none (b=-0.121, p=0.0701) |
| ASHR | us_basket | foreign | none | none (b=-0.024, p=0.742) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| ASHR | us_basket | proxy | none | none (b=-0.217, p=0.266) | none (b=-0.217, p=0.0609) | negative (b=-0.187, p=0.0067) | none (b=-0.078, p=0.246) |
| ASHR | QQQ | foreign | none | none (b=0.020, p=0.73) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| ASHR | QQQ | proxy | none | none (b=-0.103, p=0.525) | negative (b=-0.186, p=0.0462) | negative (b=-0.123, p=0.0272) | none (b=-0.076, p=0.141) |
| ASHR | SPY | foreign | none | none (b=-0.052, p=0.502) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| ASHR | SPY | proxy | none | none (b=-0.260, p=0.203) | none (b=-0.214, p=0.0772) | negative (b=-0.191, p=0.0046) | none (b=-0.073, p=0.285) |
| ASHR | DIA | foreign | none | none (b=-0.061, p=0.456) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| ASHR | DIA | proxy | none | none (b=-0.301, p=0.142) | none (b=-0.199, p=0.0937) | negative (b=-0.224, p=0.00308) | none (b=-0.051, p=0.503) |
| FXI | QQQ | foreign | none (b=-0.062, p=0.113) | none (b=0.003, p=0.959) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| FXI | QQQ | proxy | negative (b=-0.316, p=0.000499) | none (b=-0.061, p=0.444) | negative (b=-0.179, p=0.0152) | none (b=-0.123, p=0.0799) | negative (b=-0.179, p=0.00432) |
| EWH | DIA | foreign | none (b=-0.056, p=0.0921) | none (b=-0.059, p=0.385) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| EWH | DIA | proxy | negative (b=-0.274, p=4.71e-07) | none (b=-0.030, p=0.695) | negative (b=-0.135, p=0.0452) | none (b=-0.150, p=0.0519) | none (b=-0.062, p=0.428) |

### India

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EPI | QQQ | foreign | positive (b=0.285, p=1.21e-07) | none (b=0.064, p=0.191) | none (b=-0.001, p=0.973) | none (b=-0.028, p=0.496) | none (b=-0.008, p=0.753) |
| EPI | QQQ | proxy | negative (b=-0.228, p=0.00668) | none (b=-0.013, p=0.914) | negative (b=-0.133, p=0.0325) | negative (b=-0.161, p=0.0348) | none (b=-0.065, p=0.196) |
| INDA | QQQ | foreign | none (b=-0.057, p=0.556) | none (b=0.064, p=0.191) | none (b=-0.001, p=0.973) | none (b=-0.028, p=0.496) | none (b=-0.008, p=0.753) |
| INDA | QQQ | proxy | none (b=0.082, p=0.6) | none (b=-0.076, p=0.342) | none (b=-0.133, p=0.055) | negative (b=-0.168, p=0.0462) | none (b=-0.062, p=0.19) |
| EPI | us_basket | foreign | positive (b=0.291, p=1.32e-06) | none (b=0.067, p=0.269) | none (b=-0.031, p=0.533) | none (b=-0.031, p=0.652) | none (b=0.005, p=0.878) |
| EPI | us_basket | proxy | negative (b=-0.333, p=0.000115) | none (b=-0.118, p=0.323) | negative (b=-0.230, p=0.004) | none (b=-0.194, p=0.0571) | none (b=-0.095, p=0.201) |
| EPI | SPY | foreign | positive (b=0.262, p=1.06e-05) | none (b=0.063, p=0.318) | none (b=-0.052, p=0.331) | none (b=-0.041, p=0.585) | none (b=0.006, p=0.846) |
| EPI | SPY | proxy | negative (b=-0.365, p=1.5e-05) | none (b=-0.169, p=0.116) | negative (b=-0.281, p=0.00148) | none (b=-0.189, p=0.0631) | none (b=-0.096, p=0.222) |
| INDA | us_basket | foreign | none (b=-0.039, p=0.738) | none (b=0.067, p=0.269) | none (b=-0.031, p=0.533) | none (b=-0.031, p=0.652) | none (b=0.005, p=0.878) |
| INDA | us_basket | proxy | none (b=0.169, p=0.394) | none (b=-0.150, p=0.119) | negative (b=-0.243, p=0.00688) | none (b=-0.210, p=0.0622) | none (b=-0.087, p=0.215) |
| INDA | SPY | foreign | none (b=-0.018, p=0.878) | none (b=0.063, p=0.318) | none (b=-0.052, p=0.331) | none (b=-0.041, p=0.585) | none (b=0.006, p=0.846) |
| INDA | SPY | proxy | none (b=0.189, p=0.356) | none (b=-0.173, p=0.08) | negative (b=-0.295, p=0.00262) | none (b=-0.205, p=0.0621) | none (b=-0.092, p=0.215) |
| INDA | DIA | foreign | none (b=-0.017, p=0.891) | none (b=0.058, p=0.374) | none (b=-0.051, p=0.343) | none (b=-0.014, p=0.882) | none (b=0.027, p=0.477) |
| INDA | DIA | proxy | none (b=0.252, p=0.28) | none (b=-0.202, p=0.0505) | negative (b=-0.299, p=0.00255) | none (b=-0.214, p=0.127) | none (b=-0.084, p=0.302) |
| EPI | DIA | foreign | positive (b=0.279, p=2.48e-05) | none (b=0.058, p=0.374) | none (b=-0.051, p=0.343) | none (b=-0.014, p=0.882) | none (b=0.027, p=0.477) |
| EPI | DIA | proxy | negative (b=-0.373, p=1.6e-05) | none (b=-0.197, p=0.0982) | negative (b=-0.271, p=0.00192) | none (b=-0.187, p=0.133) | none (b=-0.102, p=0.234) |

### Japan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| DXJ | us_basket | foreign | positive (b=0.328, p=1.47e-05) | none (b=0.083, p=0.415) | none (b=0.083, p=0.201) | none (b=0.095, p=0.0549) | positive (b=0.347, p=0.000471) |
| DXJ | us_basket | proxy | none (b=-0.046, p=0.549) | none (b=-0.140, p=0.259) | none (b=-0.147, p=0.0973) | negative (b=-0.140, p=0.0347) | none (b=-0.257, p=0.074) |
| DXJ | QQQ | foreign | positive (b=0.279, p=2.16e-06) | none (b=0.064, p=0.452) | none (b=0.045, p=0.377) | none (b=0.065, p=0.0602) | positive (b=0.273, p=0.000909) |
| DXJ | QQQ | proxy | none (b=-0.039, p=0.512) | none (b=-0.117, p=0.218) | none (b=-0.127, p=0.0636) | negative (b=-0.114, p=0.0271) | none (b=-0.191, p=0.0782) |
| DXJ | SPY | foreign | positive (b=0.315, p=4.21e-05) | none (b=0.088, p=0.388) | none (b=0.104, p=0.142) | none (b=0.095, p=0.0674) | positive (b=0.355, p=0.000274) |
| DXJ | SPY | proxy | none (b=-0.063, p=0.419) | none (b=-0.155, p=0.236) | none (b=-0.154, p=0.107) | negative (b=-0.135, p=0.0373) | none (b=-0.273, p=0.0553) |
| DXJ | DIA | foreign | positive (b=0.340, p=8.04e-05) | none (b=0.087, p=0.425) | none (b=0.102, p=0.142) | none (b=0.114, p=0.0592) | positive (b=0.329, p=0.00831) |
| DXJ | DIA | proxy | none (b=-0.024, p=0.779) | none (b=-0.122, p=0.383) | none (b=-0.128, p=0.183) | none (b=-0.140, p=0.0864) | none (b=-0.251, p=0.149) |
| EWJ | us_basket | foreign | positive (b=0.179, p=1.23e-06) | none (b=0.083, p=0.415) | none (b=0.083, p=0.201) | none (b=0.095, p=0.0549) | positive (b=0.347, p=0.000471) |
| EWJ | us_basket | proxy | negative (b=-0.154, p=2.21e-05) | none (b=-0.083, p=0.372) | none (b=-0.085, p=0.229) | none (b=-0.068, p=0.213) | negative (b=-0.193, p=0.0495) |
| EWJ | QQQ | foreign | positive (b=0.102, p=1.55e-05) | none (b=0.064, p=0.452) | none (b=0.045, p=0.377) | none (b=0.065, p=0.0602) | positive (b=0.273, p=0.000909) |
| EWJ | QQQ | proxy | negative (b=-0.073, p=0.00179) | none (b=-0.054, p=0.462) | none (b=-0.074, p=0.165) | none (b=-0.058, p=0.164) | negative (b=-0.152, p=0.0375) |
| EWJ | SPY | foreign | positive (b=0.200, p=2e-06) | none (b=0.088, p=0.388) | none (b=0.104, p=0.142) | none (b=0.095, p=0.0674) | positive (b=0.355, p=0.000274) |
| EWJ | SPY | proxy | negative (b=-0.182, p=8.57e-06) | none (b=-0.095, p=0.336) | none (b=-0.084, p=0.273) | none (b=-0.064, p=0.241) | negative (b=-0.206, p=0.0355) |
| EWJ | DIA | foreign | positive (b=0.182, p=0.000415) | none (b=0.087, p=0.425) | none (b=0.102, p=0.142) | none (b=0.114, p=0.0592) | positive (b=0.329, p=0.00831) |
| EWJ | DIA | proxy | negative (b=-0.213, p=1.07e-05) | none (b=-0.096, p=0.357) | none (b=-0.077, p=0.318) | none (b=-0.064, p=0.339) | none (b=-0.172, p=0.169) |

### Korea

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWY | us_basket | foreign | negative (b=-0.214, p=7.61e-09) | negative (b=-0.116, p=0.0355) | negative (b=-0.152, p=0.00712) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| EWY | us_basket | proxy | negative (b=-0.145, p=0.0338) | none (b=-0.099, p=0.191) | negative (b=-0.289, p=0.00469) | negative (b=-0.184, p=0.0427) | negative (b=-0.262, p=0.0217) |
| EWY | QQQ | foreign | negative (b=-0.116, p=1.85e-06) | none (b=-0.077, p=0.0628) | negative (b=-0.121, p=0.00471) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| EWY | QQQ | proxy | none (b=-0.021, p=0.639) | none (b=-0.046, p=0.469) | negative (b=-0.222, p=0.00305) | negative (b=-0.143, p=0.0444) | negative (b=-0.206, p=0.0193) |
| EWY | SPY | foreign | negative (b=-0.244, p=6.01e-09) | negative (b=-0.128, p=0.028) | negative (b=-0.156, p=0.00852) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| EWY | SPY | proxy | negative (b=-0.227, p=0.00306) | none (b=-0.125, p=0.11) | negative (b=-0.297, p=0.00798) | negative (b=-0.192, p=0.0372) | negative (b=-0.267, p=0.0195) |
| KORU | SPY | foreign | none | negative (b=-0.124, p=0.0451) | negative (b=-0.156, p=0.00852) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| KORU | SPY | proxy | none | none (b=0.174, p=0.471) | negative (b=-0.691, p=0.0437) | negative (b=-0.541, p=0.0415) | negative (b=-0.714, p=0.0282) |
| EWY | DIA | foreign | negative (b=-0.275, p=9.19e-09) | negative (b=-0.132, p=0.034) | negative (b=-0.150, p=0.0166) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| EWY | DIA | proxy | negative (b=-0.268, p=0.000893) | none (b=-0.127, p=0.128) | negative (b=-0.302, p=0.00911) | none (b=-0.180, p=0.0877) | none (b=-0.249, p=0.0724) |
| FLKR | us_basket | foreign | none | none | negative (b=-0.165, p=0.0323) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| FLKR | us_basket | proxy | none | none | none (b=-0.062, p=0.638) | none (b=-0.128, p=0.136) | negative (b=-0.239, p=0.0318) |
| FLKR | QQQ | foreign | none | none | negative (b=-0.136, p=0.0269) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| FLKR | QQQ | proxy | none | none | none (b=-0.064, p=0.517) | none (b=-0.098, p=0.125) | negative (b=-0.190, p=0.0268) |
| FLKR | SPY | foreign | none | none | negative (b=-0.173, p=0.0411) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| FLKR | SPY | proxy | none | none | none (b=-0.053, p=0.722) | none (b=-0.139, p=0.123) | negative (b=-0.244, p=0.0289) |
| FLKR | DIA | foreign | none | none | negative (b=-0.168, p=0.04) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| FLKR | DIA | proxy | none | none | none (b=-0.054, p=0.713) | none (b=-0.123, p=0.23) | none (b=-0.224, p=0.0977) |
| KORU | us_basket | foreign | none | none (b=-0.112, p=0.0525) | negative (b=-0.152, p=0.00712) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| KORU | us_basket | proxy | none | none (b=0.255, p=0.311) | negative (b=-0.691, p=0.0271) | none (b=-0.470, p=0.0518) | negative (b=-0.701, p=0.0305) |
| KORU | QQQ | foreign | none | none (b=-0.078, p=0.0731) | negative (b=-0.121, p=0.00471) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| KORU | QQQ | proxy | none | none (b=0.313, p=0.187) | negative (b=-0.556, p=0.0139) | none (b=-0.344, p=0.058) | negative (b=-0.555, p=0.0264) |
| KORU | DIA | foreign | none | none (b=-0.125, p=0.057) | negative (b=-0.150, p=0.0166) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| KORU | DIA | proxy | none | none (b=0.185, p=0.479) | none (b=-0.695, p=0.0536) | none (b=-0.439, p=0.116) | none (b=-0.662, p=0.0924) |

### Taiwan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWT | DIA | foreign | negative (b=-0.247, p=4.64e-15) | none (b=0.061, p=0.251) | positive (b=0.158, p=0.00776) | positive (b=0.126, p=0.000673) | positive (b=0.359, p=7.61e-07) |
| EWT | DIA | proxy | negative (b=-0.292, p=6.7e-06) | none (b=-0.120, p=0.182) | negative (b=-0.256, p=0.00149) | negative (b=-0.180, p=0.0343) | negative (b=-0.288, p=0.0427) |
| EWT | us_basket | foreign | negative (b=-0.205, p=1.69e-13) | none (b=0.077, p=0.154) | positive (b=0.170, p=0.00227) | positive (b=0.108, p=0.00155) | positive (b=0.350, p=1.25e-09) |
| EWT | us_basket | proxy | negative (b=-0.216, p=0.000104) | none (b=-0.060, p=0.488) | negative (b=-0.233, p=0.00262) | negative (b=-0.174, p=0.0174) | negative (b=-0.270, p=0.0241) |
| EWT | QQQ | foreign | negative (b=-0.121, p=3e-08) | none (b=0.094, p=0.0795) | positive (b=0.145, p=0.000706) | positive (b=0.074, p=0.0085) | positive (b=0.265, p=2.97e-08) |
| EWT | QQQ | proxy | negative (b=-0.100, p=0.0101) | none (b=0.015, p=0.851) | negative (b=-0.155, p=0.0128) | negative (b=-0.127, p=0.0232) | negative (b=-0.195, p=0.0372) |
| EWT | SPY | foreign | negative (b=-0.228, p=2.86e-15) | none (b=0.048, p=0.336) | positive (b=0.169, p=0.00597) | positive (b=0.109, p=0.0028) | positive (b=0.351, p=7.52e-10) |
| EWT | SPY | proxy | negative (b=-0.276, p=5.17e-06) | none (b=-0.101, p=0.233) | negative (b=-0.267, p=0.00126) | negative (b=-0.183, p=0.0128) | negative (b=-0.278, p=0.0201) |

## Detector Update

- Treat 2019-2022 as a calibration example for regime detection, not as proof of a live edge.
- Use fixed-bin and interaction tests to label historical regimes.
- Promote only when the current rolling bin has signed `A -> B` and `A -> T` agreement.
- Penalize candidates whose foreign index and tradable proxy disagree, even if one side is strong.
- Apply multiple-testing correction before promoting any binned candidate.