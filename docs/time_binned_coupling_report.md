# Time-Binned Coupling Report

Question: was 2019-2022 a real signed coupling regime, and could it have been detected without hindsight?

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Focus period: 2019-01-01 to 2022-12-31
- Clean overnight filter: on
- Cause symbols: broad US index causes
- Candidate analyses: 44

## Bottom Line

- 2019-2022 foreign/proxy signed agreements: 0
- 2019-2021 detect then 2022 confirm agreements: 0
- A high score is research priority only; current promotion still needs recent signed foreign/proxy agreement.

## 2019-2022 Ranked Candidates

| Rank | Market | Proxy | Cause | Score | Foreign 2019-2022 | Proxy 2019-2022 | Foreign Interaction | Proxy Interaction | Detect/Test | Risk |
|---:|---|---|---|---:|---|---|---|---|---|---|
| 1 | Taiwan | EWT | DIA | 2.50 | positive (b=0.1263, ic=0.139, p=0.000673, n=745) | none (b=-0.0973, ic=-0.077, p=0.19, n=745) | positive (delta=0.2646, p=9.06e-08, focus n=745) | none (delta=0.0713, p=0.403, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 2 | Taiwan | EWT | us_basket | 1.75 | positive (b=0.1084, ic=0.128, p=0.00155, n=745) | none (b=-0.0911, ic=-0.077, p=0.162, n=745) | positive (delta=0.2206, p=7.06e-07, focus n=745) | none (delta=0.0219, p=0.767, focus n=745) | F none->positive; P none->none; agree=False |  |
| 3 | Taiwan | EWT | QQQ | 1.75 | positive (b=0.0742, ic=0.109, p=0.0085, n=745) | none (b=-0.0570, ic=-0.060, p=0.236, n=745) | positive (delta=0.1406, p=4.3e-05, focus n=745) | none (delta=-0.0091, p=0.865, focus n=745) | F none->positive; P none->none; agree=False |  |
| 4 | Taiwan | EWT | SPY | 1.75 | positive (b=0.1094, ic=0.123, p=0.0028, n=745) | none (b=-0.1093, ic=-0.089, p=0.108, n=745) | positive (delta=0.2323, p=1.5e-06, focus n=745) | none (delta=0.0293, p=0.705, focus n=745) | F none->positive; P none->none; agree=False |  |
| 5 | Korea | EWY | us_basket | 1.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | none (b=-0.1042, ic=-0.069, p=0.228, n=756) | none (delta=0.0381, p=0.538, focus n=756) | none (delta=-0.0452, p=0.645, focus n=756) | F negative->none; P none->none; agree=False |  |
| 6 | Korea | EWY | QQQ | 1.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | none (b=-0.0797, ic=-0.066, p=0.207, n=756) | none (delta=-0.0182, p=0.716, focus n=756) | none (delta=-0.0827, p=0.236, focus n=756) | F negative->none; P none->none; agree=False |  |
| 7 | Korea | EWY | SPY | 1.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | none (b=-0.1219, ic=-0.078, p=0.18, n=756) | none (delta=0.0499, p=0.456, focus n=756) | none (delta=-0.0266, p=0.798, focus n=756) | F negative->none; P none->none; agree=False |  |
| 8 | Korea | EWY | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.0894, ic=-0.056, p=0.376, n=756) | none (delta=0.1086, p=0.0991, focus n=756) | none (delta=0.0411, p=0.724, focus n=756) | F none->none; P none->none; agree=False |  |
| 9 | Korea | FLKR | us_basket | 1.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | none (b=-0.0605, ic=-0.042, p=0.447, n=756) | none (delta=-0.1104, p=0.176, focus n=756) | none (delta=0.0373, p=0.696, focus n=756) | F negative->none; P none->none; agree=False |  |
| 10 | Korea | FLKR | QQQ | 1.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | none (b=-0.0449, ic=-0.039, p=0.419, n=756) | none (delta=-0.0893, p=0.17, focus n=756) | none (delta=0.0404, p=0.565, focus n=756) | F negative->none; P none->none; agree=False |  |
| 11 | Korea | FLKR | SPY | 1.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | none (b=-0.0789, ic=-0.053, p=0.357, n=756) | none (delta=-0.1260, p=0.142, focus n=756) | none (delta=0.0149, p=0.882, focus n=756) | F negative->none; P none->none; agree=False |  |
| 12 | Korea | FLKR | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.0459, ic=-0.030, p=0.63, n=756) | none (delta=-0.0884, p=0.3, focus n=756) | none (delta=0.0439, p=0.697, focus n=756) | F none->none; P none->none; agree=False |  |
| 13 | Korea | KORU | us_basket | 1.00 | negative (b=-0.1425, ic=-0.141, p=0.00746, n=756) | none (b=-0.2112, ic=-0.047, p=0.35, n=756) | none (delta=-0.0831, p=0.241, focus n=756) | none (delta=-0.0507, p=0.845, focus n=756) | F negative->none; P none->none; agree=False |  |
| 14 | Korea | KORU | QQQ | 1.00 | negative (b=-0.1223, ic=-0.150, p=0.00737, n=756) | none (b=-0.1277, ic=-0.036, p=0.414, n=756) | none (delta=-0.0730, p=0.202, focus n=756) | none (delta=-0.0043, p=0.982, focus n=756) | F negative->none; P none->none; agree=False |  |
| 15 | Korea | KORU | SPY | 1.00 | negative (b=-0.1513, ic=-0.143, p=0.00764, n=756) | none (b=-0.3105, ic=-0.067, p=0.23, n=756) | none (delta=-0.0928, p=0.218, focus n=756) | none (delta=-0.1415, p=0.622, focus n=756) | F negative->none; P none->none; agree=False |  |
| 16 | Korea | KORU | DIA | 1.00 | negative (b=-0.1148, ic=-0.106, p=0.0301, n=756) | none (b=-0.1737, ic=-0.036, p=0.513, n=756) | none (delta=-0.0575, p=0.43, focus n=756) | none (delta=-0.0143, p=0.962, focus n=756) | F none->none; P none->none; agree=False |  |
| 17 | Japan | DXJ | us_basket | 0.75 | none (b=0.0954, ic=0.113, p=0.0549, n=751) | none (b=-0.0897, ic=-0.081, p=0.133, n=751) | negative (delta=-0.1853, p=0.0124, focus n=751) | none (delta=-0.0285, p=0.717, focus n=751) | F none->positive; P none->none; agree=False |  |
| 18 | Japan | DXJ | QQQ | 0.75 | none (b=0.0651, ic=0.095, p=0.0602, n=751) | none (b=-0.0739, ic=-0.082, p=0.0841, n=751) | negative (delta=-0.1619, p=0.00279, focus n=751) | none (delta=-0.0189, p=0.732, focus n=751) | F none->positive; P none->none; agree=False |  |
| 19 | Japan | DXJ | SPY | 0.75 | none (b=0.0946, ic=0.108, p=0.0674, n=751) | none (b=-0.0936, ic=-0.081, p=0.123, n=751) | negative (delta=-0.1863, p=0.0151, focus n=751) | none (delta=-0.0259, p=0.752, focus n=751) | F none->positive; P none->none; agree=False |  |
| 20 | Japan | DXJ | DIA | 0.75 | none (b=0.1139, ic=0.126, p=0.0592, n=751) | none (b=-0.0801, ic=-0.068, p=0.288, n=751) | negative (delta=-0.1733, p=0.0477, focus n=751) | none (delta=-0.0331, p=0.733, focus n=751) | F none->positive; P none->none; agree=False |  |
| 21 | India | EPI | us_basket | 0.75 | none (b=-0.0310, ic=-0.030, p=0.652, n=754) | none (b=-0.0877, ic=-0.065, p=0.351, n=754) | negative (delta=-0.2163, p=0.00665, focus n=754) | none (delta=0.0951, p=0.389, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 22 | India | EPI | QQQ | 0.75 | none (b=-0.0279, ic=-0.034, p=0.496, n=754) | none (b=-0.0721, ic=-0.066, p=0.295, n=754) | negative (delta=-0.1926, p=0.000243, focus n=754) | none (delta=0.0424, p=0.606, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 23 | India | EPI | SPY | 0.75 | none (b=-0.0412, ic=-0.038, p=0.585, n=754) | none (b=-0.0909, ic=-0.064, p=0.334, n=754) | negative (delta=-0.2146, p=0.0125, focus n=754) | none (delta=0.1141, p=0.307, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 24 | Japan | EWJ | us_basket | 0.00 | none (b=0.0954, ic=0.113, p=0.0549, n=751) | none (b=-0.0370, ic=-0.038, p=0.46, n=751) | none (delta=-0.0876, p=0.142, focus n=751) | none (delta=0.0421, p=0.462, focus n=751) | F none->positive; P none->none; agree=False |  |
| 25 | Japan | EWJ | QQQ | 0.00 | none (b=0.0651, ic=0.095, p=0.0602, n=751) | none (b=-0.0284, ic=-0.036, p=0.428, n=751) | none (delta=-0.0453, p=0.27, focus n=751) | none (delta=0.0220, p=0.576, focus n=751) | F none->positive; P none->none; agree=False |  |
| 26 | Japan | EWJ | SPY | 0.00 | none (b=0.0946, ic=0.108, p=0.0674, n=751) | none (b=-0.0425, ic=-0.041, p=0.412, n=751) | none (delta=-0.1091, p=0.0859, focus n=751) | none (delta=0.0463, p=0.446, focus n=751) | F none->positive; P none->none; agree=False |  |
| 27 | Japan | EWJ | DIA | 0.00 | none (b=0.1139, ic=0.126, p=0.0592, n=751) | none (b=-0.0325, ic=-0.031, p=0.603, n=751) | none (delta=-0.0698, p=0.349, focus n=751) | none (delta=0.0897, p=0.214, focus n=751) | F none->positive; P none->none; agree=False |  |
| 28 | ChinaHK | FXI | us_basket | 0.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | none (b=-0.1197, ic=-0.079, p=0.115, n=762) | none (delta=0.0369, p=0.536, focus n=762) | none (delta=0.0810, p=0.369, focus n=762) | F none->none; P none->none; agree=False |  |
| 29 | ChinaHK | FXI | QQQ | 0.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | none (b=-0.0703, ic=-0.057, p=0.225, n=762) | none (delta=0.0013, p=0.977, focus n=762) | none (delta=0.0517, p=0.456, focus n=762) | F negative->none; P none->none; agree=False |  |
| 30 | ChinaHK | FXI | SPY | 0.00 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | none (b=-0.1382, ic=-0.087, p=0.0761, n=762) | none (delta=0.0494, p=0.423, focus n=762) | none (delta=0.0823, p=0.374, focus n=762) | F none->none; P negative->none; agree=False |  |
| 31 | ChinaHK | FXI | DIA | 0.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | none (b=-0.1422, ic=-0.087, p=0.09, n=762) | none (delta=0.0716, p=0.278, focus n=762) | none (delta=0.1021, p=0.31, focus n=762) | F none->none; P none->none; agree=False |  |
| 32 | ChinaHK | EWH | us_basket | 0.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | none (b=-0.1063, ic=-0.089, p=0.11, n=762) | none (delta=-0.0836, p=0.136, focus n=762) | none (delta=-0.0535, p=0.461, focus n=762) | F none->none; P none->none; agree=False |  |
| 33 | ChinaHK | EWH | QQQ | 0.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | none (b=-0.0868, ic=-0.091, p=0.0852, n=762) | none (delta=-0.0713, p=0.083, focus n=762) | none (delta=-0.0702, p=0.189, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 34 | ChinaHK | EWH | SPY | 0.00 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | none (b=-0.1102, ic=-0.089, p=0.1, n=762) | none (delta=-0.0627, p=0.289, focus n=762) | none (delta=-0.0318, p=0.669, focus n=762) | F none->none; P none->none; agree=False |  |
| 35 | ChinaHK | EWH | DIA | 0.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | none (b=-0.0963, ic=-0.075, p=0.207, n=762) | none (delta=-0.0139, p=0.821, focus n=762) | none (delta=0.0016, p=0.985, focus n=762) | F none->none; P none->none; agree=False |  |
| 36 | ChinaHK | ASHR | us_basket | 0.00 | none (b=-0.0781, ic=-0.073, p=0.114, n=762) | none (b=-0.0988, ic=-0.074, p=0.117, n=762) | none (delta=0.0096, p=0.874, focus n=762) | none (delta=-0.0228, p=0.788, focus n=762) | F none->none; P none->none; agree=False |  |
| 37 | ChinaHK | ASHR | QQQ | 0.00 | none (b=-0.0613, ic=-0.071, p=0.112, n=762) | none (b=-0.0526, ic=-0.049, p=0.284, n=762) | none (delta=0.0015, p=0.975, focus n=762) | none (delta=-0.0005, p=0.994, focus n=762) | F negative->none; P none->none; agree=False |  |
| 38 | ChinaHK | ASHR | SPY | 0.00 | none (b=-0.0794, ic=-0.071, p=0.118, n=762) | none (b=-0.1109, ic=-0.080, p=0.0842, n=762) | none (delta=0.0154, p=0.805, focus n=762) | none (delta=-0.0259, p=0.762, focus n=762) | F none->none; P negative->none; agree=False |  |
| 39 | ChinaHK | ASHR | DIA | 0.00 | none (b=-0.0769, ic=-0.067, p=0.16, n=762) | none (b=-0.1305, ic=-0.091, p=0.0565, n=762) | none (delta=0.0160, p=0.814, focus n=762) | none (delta=-0.0491, p=0.59, focus n=762) | F none->none; P negative->none; agree=False |  |
| 40 | India | INDA | us_basket | 0.00 | none (b=-0.0310, ic=-0.030, p=0.652, n=754) | none (b=-0.1052, ic=-0.078, p=0.277, n=754) | none (delta=-0.0359, p=0.627, focus n=754) | none (delta=-0.0681, p=0.512, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 41 | India | INDA | QQQ | 0.00 | none (b=-0.0279, ic=-0.034, p=0.496, n=754) | none (b=-0.0778, ic=-0.072, p=0.269, n=754) | none (delta=-0.0345, p=0.453, focus n=754) | none (delta=-0.0698, p=0.362, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 42 | India | INDA | SPY | 0.00 | none (b=-0.0412, ic=-0.038, p=0.585, n=754) | none (b=-0.1117, ic=-0.079, p=0.246, n=754) | none (delta=-0.0425, p=0.598, focus n=754) | none (delta=-0.0571, p=0.583, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 43 | India | INDA | DIA | 0.00 | none (b=-0.0140, ic=-0.013, p=0.882, n=754) | none (b=-0.1082, ic=-0.074, p=0.354, n=754) | none (delta=-0.0179, p=0.857, focus n=754) | none (delta=-0.0517, p=0.675, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 44 | India | EPI | DIA | 0.00 | none (b=-0.0140, ic=-0.013, p=0.882, n=754) | none (b=-0.0796, ic=-0.054, p=0.482, n=754) | none (delta=-0.1950, p=0.0621, focus n=754) | none (delta=0.1320, p=0.31, focus n=754) | F none->none; P none->none; agree=False | alignment |

## Bin Details

### ChinaHK

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| FXI | us_basket | foreign | negative (b=-0.130, p=0.00658) | none (b=-0.035, p=0.581) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| FXI | us_basket | proxy | negative (b=-0.255, p=0.000233) | none (b=-0.034, p=0.738) | negative (b=-0.160, p=0.0296) | none (b=-0.120, p=0.115) | none (b=-0.090, p=0.13) |
| FXI | QQQ | foreign | none (b=-0.062, p=0.113) | none (b=0.003, p=0.959) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| FXI | QQQ | proxy | negative (b=-0.164, p=0.00427) | none (b=0.052, p=0.623) | none (b=-0.096, p=0.101) | none (b=-0.070, p=0.225) | none (b=-0.084, p=0.0839) |
| FXI | SPY | foreign | negative (b=-0.146, p=0.0029) | none (b=-0.058, p=0.359) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| FXI | SPY | proxy | negative (b=-0.270, p=0.00011) | none (b=-0.110, p=0.203) | negative (b=-0.185, p=0.017) | none (b=-0.138, p=0.0761) | none (b=-0.082, p=0.17) |
| FXI | DIA | foreign | negative (b=-0.177, p=0.000584) | none (b=-0.059, p=0.385) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| FXI | DIA | proxy | negative (b=-0.310, p=7.96e-05) | none (b=-0.077, p=0.424) | negative (b=-0.191, p=0.0173) | none (b=-0.142, p=0.09) | none (b=-0.070, p=0.302) |
| EWH | us_basket | foreign | none (b=0.025, p=0.416) | none (b=-0.035, p=0.581) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| EWH | us_basket | proxy | none (b=-0.057, p=0.0959) | none (b=0.044, p=0.639) | none (b=-0.041, p=0.478) | none (b=-0.106, p=0.11) | none (b=-0.065, p=0.155) |
| EWH | QQQ | foreign | none (b=0.023, p=0.141) | none (b=0.003, p=0.959) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| EWH | QQQ | proxy | none (b=-0.016, p=0.417) | none (b=0.113, p=0.302) | none (b=-0.004, p=0.926) | none (b=-0.087, p=0.0852) | negative (b=-0.087, p=0.0256) |
| EWH | SPY | foreign | none (b=0.001, p=0.974) | none (b=-0.058, p=0.359) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| EWH | SPY | proxy | negative (b=-0.085, p=0.0277) | none (b=-0.028, p=0.685) | none (b=-0.060, p=0.319) | none (b=-0.110, p=0.1) | none (b=-0.056, p=0.216) |
| EWH | DIA | foreign | none (b=-0.056, p=0.0921) | none (b=-0.059, p=0.385) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| EWH | DIA | proxy | negative (b=-0.117, p=0.00508) | none (b=0.003, p=0.968) | none (b=-0.071, p=0.238) | none (b=-0.096, p=0.207) | none (b=0.001, p=0.987) |
| ASHR | us_basket | foreign | none | none (b=-0.024, p=0.742) | negative (b=-0.133, p=0.0205) | none (b=-0.078, p=0.114) | none (b=-0.085, p=0.116) |
| ASHR | us_basket | proxy | none | none (b=-0.024, p=0.903) | none (b=-0.141, p=0.134) | none (b=-0.099, p=0.117) | none (b=-0.054, p=0.309) |
| ASHR | QQQ | foreign | none | none (b=0.020, p=0.73) | none (b=-0.082, p=0.0721) | none (b=-0.061, p=0.112) | negative (b=-0.082, p=0.0491) |
| ASHR | QQQ | proxy | none | none (b=0.075, p=0.658) | none (b=-0.121, p=0.112) | none (b=-0.053, p=0.284) | none (b=-0.055, p=0.207) |
| ASHR | SPY | foreign | none | none (b=-0.052, p=0.502) | negative (b=-0.149, p=0.0123) | none (b=-0.079, p=0.118) | none (b=-0.081, p=0.143) |
| ASHR | SPY | proxy | none | none (b=-0.096, p=0.612) | none (b=-0.139, p=0.163) | none (b=-0.111, p=0.0842) | none (b=-0.048, p=0.37) |
| ASHR | DIA | foreign | none | none (b=-0.061, p=0.456) | negative (b=-0.159, p=0.00998) | none (b=-0.077, p=0.16) | none (b=-0.056, p=0.408) |
| ASHR | DIA | proxy | none | none (b=-0.100, p=0.618) | none (b=-0.129, p=0.173) | none (b=-0.130, p=0.0565) | none (b=-0.034, p=0.57) |

### India

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EPI | us_basket | foreign | positive (b=0.291, p=1.32e-06) | none (b=0.067, p=0.269) | none (b=-0.031, p=0.533) | none (b=-0.031, p=0.652) | none (b=0.005, p=0.878) |
| EPI | us_basket | proxy | negative (b=-0.253, p=0.0039) | none (b=-0.018, p=0.888) | negative (b=-0.164, p=0.00315) | none (b=-0.088, p=0.351) | none (b=-0.004, p=0.943) |
| EPI | QQQ | foreign | positive (b=0.285, p=1.21e-07) | none (b=0.064, p=0.191) | none (b=-0.001, p=0.973) | none (b=-0.028, p=0.496) | none (b=-0.008, p=0.753) |
| EPI | QQQ | proxy | negative (b=-0.193, p=0.00767) | none (b=0.074, p=0.597) | none (b=-0.087, p=0.0698) | none (b=-0.072, p=0.295) | none (b=-0.005, p=0.885) |
| EPI | SPY | foreign | positive (b=0.262, p=1.06e-05) | none (b=0.063, p=0.318) | none (b=-0.052, p=0.331) | none (b=-0.041, p=0.585) | none (b=0.006, p=0.846) |
| EPI | SPY | proxy | negative (b=-0.262, p=0.0033) | none (b=-0.093, p=0.344) | negative (b=-0.205, p=0.000618) | none (b=-0.091, p=0.334) | none (b=0.002, p=0.972) |
| INDA | us_basket | foreign | none (b=-0.039, p=0.738) | none (b=0.067, p=0.269) | none (b=-0.031, p=0.533) | none (b=-0.031, p=0.652) | none (b=0.005, p=0.878) |
| INDA | us_basket | proxy | none (b=0.323, p=0.115) | none (b=-0.070, p=0.421) | negative (b=-0.149, p=0.00517) | none (b=-0.105, p=0.277) | none (b=0.013, p=0.783) |
| INDA | QQQ | foreign | none (b=-0.057, p=0.556) | none (b=0.064, p=0.191) | none (b=-0.001, p=0.973) | none (b=-0.028, p=0.496) | none (b=-0.008, p=0.753) |
| INDA | QQQ | proxy | none (b=0.215, p=0.202) | none (b=-0.011, p=0.888) | none (b=-0.073, p=0.112) | none (b=-0.078, p=0.269) | none (b=0.006, p=0.862) |
| INDA | SPY | foreign | none (b=-0.018, p=0.878) | none (b=0.063, p=0.318) | none (b=-0.052, p=0.331) | none (b=-0.041, p=0.585) | none (b=0.006, p=0.846) |
| INDA | SPY | proxy | none (b=0.331, p=0.103) | none (b=-0.114, p=0.184) | negative (b=-0.189, p=0.000884) | none (b=-0.112, p=0.246) | none (b=0.017, p=0.734) |
| INDA | DIA | foreign | none (b=-0.017, p=0.891) | none (b=0.058, p=0.374) | none (b=-0.051, p=0.343) | none (b=-0.014, p=0.882) | none (b=0.027, p=0.477) |
| INDA | DIA | proxy | none (b=0.402, p=0.0788) | none (b=-0.096, p=0.286) | negative (b=-0.189, p=0.000445) | none (b=-0.108, p=0.354) | none (b=0.017, p=0.758) |
| EPI | DIA | foreign | positive (b=0.279, p=2.48e-05) | none (b=0.058, p=0.374) | none (b=-0.051, p=0.343) | none (b=-0.014, p=0.882) | none (b=0.027, p=0.477) |
| EPI | DIA | proxy | negative (b=-0.275, p=0.00511) | none (b=-0.077, p=0.504) | negative (b=-0.200, p=0.000383) | none (b=-0.080, p=0.482) | none (b=-0.005, p=0.933) |

### Japan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| DXJ | us_basket | foreign | positive (b=0.328, p=1.47e-05) | none (b=0.083, p=0.415) | none (b=0.083, p=0.201) | none (b=0.095, p=0.0549) | positive (b=0.347, p=0.000471) |
| DXJ | us_basket | proxy | none (b=-0.039, p=0.601) | none (b=-0.042, p=0.678) | negative (b=-0.134, p=0.0257) | none (b=-0.090, p=0.133) | none (b=-0.107, p=0.272) |
| DXJ | QQQ | foreign | positive (b=0.279, p=2.16e-06) | none (b=0.064, p=0.452) | none (b=0.045, p=0.377) | none (b=0.065, p=0.0602) | positive (b=0.273, p=0.000909) |
| DXJ | QQQ | proxy | none (b=-0.036, p=0.483) | none (b=-0.015, p=0.867) | negative (b=-0.111, p=0.0199) | none (b=-0.074, p=0.0841) | none (b=-0.092, p=0.201) |
| DXJ | SPY | foreign | positive (b=0.315, p=4.21e-05) | none (b=0.088, p=0.388) | none (b=0.104, p=0.142) | none (b=0.095, p=0.0674) | positive (b=0.355, p=0.000274) |
| DXJ | SPY | proxy | none (b=-0.044, p=0.57) | none (b=-0.088, p=0.394) | negative (b=-0.140, p=0.0286) | none (b=-0.094, p=0.123) | none (b=-0.109, p=0.272) |
| DXJ | DIA | foreign | positive (b=0.340, p=8.04e-05) | none (b=0.087, p=0.425) | none (b=0.102, p=0.142) | none (b=0.114, p=0.0592) | positive (b=0.329, p=0.00831) |
| DXJ | DIA | proxy | none (b=-0.028, p=0.753) | none (b=-0.023, p=0.837) | none (b=-0.123, p=0.057) | none (b=-0.080, p=0.288) | none (b=-0.085, p=0.451) |
| EWJ | us_basket | foreign | positive (b=0.179, p=1.23e-06) | none (b=0.083, p=0.415) | none (b=0.083, p=0.201) | none (b=0.095, p=0.0549) | positive (b=0.347, p=0.000471) |
| EWJ | us_basket | proxy | negative (b=-0.083, p=0.0106) | none (b=-0.010, p=0.898) | none (b=-0.078, p=0.0941) | none (b=-0.037, p=0.46) | none (b=-0.076, p=0.257) |
| EWJ | QQQ | foreign | positive (b=0.102, p=1.55e-05) | none (b=0.064, p=0.452) | none (b=0.045, p=0.377) | none (b=0.065, p=0.0602) | positive (b=0.273, p=0.000909) |
| EWJ | QQQ | proxy | negative (b=-0.051, p=0.00563) | none (b=0.022, p=0.758) | none (b=-0.063, p=0.0808) | none (b=-0.028, p=0.428) | none (b=-0.068, p=0.188) |
| EWJ | SPY | foreign | positive (b=0.200, p=2e-06) | none (b=0.088, p=0.388) | none (b=0.104, p=0.142) | none (b=0.095, p=0.0674) | positive (b=0.355, p=0.000274) |
| EWJ | SPY | proxy | negative (b=-0.093, p=0.0149) | none (b=-0.048, p=0.542) | none (b=-0.077, p=0.119) | none (b=-0.043, p=0.412) | none (b=-0.078, p=0.257) |
| EWJ | DIA | foreign | positive (b=0.182, p=0.000415) | none (b=0.087, p=0.425) | none (b=0.102, p=0.142) | none (b=0.114, p=0.0592) | positive (b=0.329, p=0.00831) |
| EWJ | DIA | proxy | negative (b=-0.140, p=0.00157) | none (b=-0.017, p=0.841) | none (b=-0.077, p=0.128) | none (b=-0.033, p=0.603) | none (b=-0.054, p=0.471) |

### Korea

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWY | us_basket | foreign | negative (b=-0.214, p=7.61e-09) | negative (b=-0.116, p=0.0355) | negative (b=-0.152, p=0.00712) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| EWY | us_basket | proxy | none (b=-0.043, p=0.455) | none (b=-0.010, p=0.899) | negative (b=-0.207, p=0.00251) | none (b=-0.104, p=0.228) | none (b=-0.103, p=0.121) |
| EWY | QQQ | foreign | negative (b=-0.116, p=1.85e-06) | none (b=-0.077, p=0.0628) | negative (b=-0.121, p=0.00471) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| EWY | QQQ | proxy | none (b=0.022, p=0.542) | none (b=0.037, p=0.632) | negative (b=-0.155, p=0.00386) | none (b=-0.080, p=0.207) | none (b=-0.085, p=0.121) |
| EWY | SPY | foreign | negative (b=-0.244, p=6.01e-09) | negative (b=-0.128, p=0.028) | negative (b=-0.156, p=0.00852) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| EWY | SPY | proxy | none (b=-0.086, p=0.188) | none (b=-0.055, p=0.429) | negative (b=-0.218, p=0.00294) | none (b=-0.122, p=0.18) | none (b=-0.100, p=0.123) |
| EWY | DIA | foreign | negative (b=-0.275, p=9.19e-09) | negative (b=-0.132, p=0.034) | negative (b=-0.150, p=0.0166) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| EWY | DIA | proxy | none (b=-0.133, p=0.0756) | none (b=-0.030, p=0.698) | negative (b=-0.218, p=0.0041) | none (b=-0.089, p=0.376) | none (b=-0.095, p=0.217) |
| FLKR | us_basket | foreign | none | none | negative (b=-0.165, p=0.0323) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| FLKR | us_basket | proxy | none | none | none (b=-0.114, p=0.243) | none (b=-0.061, p=0.447) | none (b=-0.091, p=0.145) |
| FLKR | QQQ | foreign | none | none | negative (b=-0.136, p=0.0269) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| FLKR | QQQ | proxy | none | none | none (b=-0.102, p=0.187) | none (b=-0.045, p=0.419) | none (b=-0.078, p=0.132) |
| FLKR | SPY | foreign | none | none | negative (b=-0.173, p=0.0411) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| FLKR | SPY | proxy | none | none | none (b=-0.110, p=0.3) | none (b=-0.079, p=0.357) | none (b=-0.088, p=0.147) |
| FLKR | DIA | foreign | none | none | negative (b=-0.168, p=0.04) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| FLKR | DIA | proxy | none | none | none (b=-0.111, p=0.298) | none (b=-0.046, p=0.63) | none (b=-0.079, p=0.275) |
| KORU | us_basket | foreign | none | none (b=-0.112, p=0.0525) | negative (b=-0.152, p=0.00712) | negative (b=-0.143, p=0.00746) | none (b=0.032, p=0.636) |
| KORU | us_basket | proxy | none | none (b=0.309, p=0.196) | none (b=-0.385, p=0.0601) | none (b=-0.211, p=0.35) | none (b=-0.234, p=0.221) |
| KORU | QQQ | foreign | none | none (b=-0.078, p=0.0731) | negative (b=-0.121, p=0.00471) | negative (b=-0.122, p=0.00737) | none (b=0.012, p=0.817) |
| KORU | QQQ | proxy | none | none (b=0.345, p=0.156) | none (b=-0.308, p=0.0564) | none (b=-0.128, p=0.414) | none (b=-0.199, p=0.205) |
| KORU | SPY | foreign | none | negative (b=-0.124, p=0.0451) | negative (b=-0.156, p=0.00852) | negative (b=-0.151, p=0.00764) | none (b=0.033, p=0.621) |
| KORU | SPY | proxy | none | none (b=0.207, p=0.328) | none (b=-0.372, p=0.0904) | none (b=-0.310, p=0.23) | none (b=-0.225, p=0.231) |
| KORU | DIA | foreign | none | none (b=-0.125, p=0.057) | negative (b=-0.150, p=0.0166) | negative (b=-0.115, p=0.0301) | none (b=0.055, p=0.458) |
| KORU | DIA | proxy | none | none (b=0.282, p=0.231) | none (b=-0.402, p=0.0779) | none (b=-0.174, p=0.513) | none (b=-0.207, p=0.348) |

### Taiwan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWT | DIA | foreign | negative (b=-0.247, p=4.64e-15) | none (b=0.061, p=0.251) | positive (b=0.158, p=0.00776) | positive (b=0.126, p=0.000673) | positive (b=0.359, p=7.61e-07) |
| EWT | DIA | proxy | negative (b=-0.201, p=0.000125) | none (b=-0.014, p=0.87) | negative (b=-0.134, p=0.04) | none (b=-0.097, p=0.19) | none (b=-0.040, p=0.624) |
| EWT | us_basket | foreign | negative (b=-0.205, p=1.69e-13) | none (b=0.077, p=0.154) | positive (b=0.170, p=0.00227) | positive (b=0.108, p=0.00155) | positive (b=0.350, p=1.25e-09) |
| EWT | us_basket | proxy | negative (b=-0.133, p=0.00148) | none (b=0.034, p=0.727) | none (b=-0.108, p=0.0879) | none (b=-0.091, p=0.162) | none (b=-0.030, p=0.686) |
| EWT | QQQ | foreign | negative (b=-0.121, p=3e-08) | none (b=0.094, p=0.0795) | positive (b=0.145, p=0.000706) | positive (b=0.074, p=0.0085) | positive (b=0.265, p=2.97e-08) |
| EWT | QQQ | proxy | negative (b=-0.057, p=0.0377) | none (b=0.103, p=0.349) | none (b=-0.052, p=0.314) | none (b=-0.057, p=0.236) | none (b=-0.020, p=0.722) |
| EWT | SPY | foreign | negative (b=-0.228, p=2.86e-15) | none (b=0.048, p=0.336) | positive (b=0.169, p=0.00597) | positive (b=0.109, p=0.0028) | positive (b=0.351, p=7.52e-10) |
| EWT | SPY | proxy | negative (b=-0.162, p=0.000429) | none (b=-0.033, p=0.658) | negative (b=-0.144, p=0.0358) | none (b=-0.109, p=0.108) | none (b=-0.027, p=0.72) |

## Detector Update

- Treat 2019-2022 as a calibration example for regime detection, not as proof of a live edge.
- Use fixed-bin and interaction tests to label historical regimes.
- Promote only when the current rolling bin has signed `A -> B` and `A -> T` agreement.
- Penalize candidates whose foreign index and tradable proxy disagree, even if one side is strong.
- Apply multiple-testing correction before promoting any binned candidate.