# Time-Binned Coupling Report

Question: was 2019-2022 a real signed coupling regime, and could it have been detected without hindsight?

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Focus period: 2019-01-01 to 2022-12-31
- Candidate analyses: 44

## Bottom Line

- 2019-2022 foreign/proxy signed agreements: 3
- 2019-2021 detect then 2022 confirm agreements: 0
- A high score is research priority only; current promotion still needs recent signed foreign/proxy agreement.

## 2019-2022 Ranked Candidates

| Rank | Market | Proxy | Cause | Score | Foreign 2019-2022 | Proxy 2019-2022 | Foreign Interaction | Proxy Interaction | Detect/Test | Risk |
|---:|---|---|---|---:|---|---|---|---|---|---|
| 1 | Korea | EWY | us_basket | 6.00 | negative (b=-0.1256, ic=-0.126, p=0.00601, n=1008) | negative (b=-0.1825, ic=-0.104, p=0.0473, n=1008) | none (delta=-0.0005, p=0.992, focus n=1008) | none (delta=-0.0965, p=0.35, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 2 | Korea | EWY | SPY | 6.00 | negative (b=-0.1258, ic=-0.122, p=0.00837, n=1008) | negative (b=-0.1849, ic=-0.101, p=0.0384, n=1008) | none (delta=0.0109, p=0.845, focus n=1008) | none (delta=-0.0444, p=0.667, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 3 | Korea | KORU | SPY | 6.00 | negative (b=-0.1258, ic=-0.122, p=0.00837, n=1008) | negative (b=-0.4881, ic=-0.093, p=0.0388, n=1008) | none (delta=-0.0646, p=0.301, focus n=1008) | none (delta=-0.0393, p=0.894, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 4 | Taiwan | EWT | DIA | 3.50 | positive (b=0.1413, ic=0.147, p=6.46e-05, n=1008) | negative (b=-0.1829, ic=-0.120, p=0.0261, n=1008) | positive (delta=0.2190, p=8.77e-07, focus n=1008) | none (delta=-0.0028, p=0.977, focus n=1008) | F positive->positive; P negative->none; agree=False |  |
| 5 | Taiwan | EWT | us_basket | 2.75 | positive (b=0.1284, ic=0.145, p=3.4e-05, n=1008) | negative (b=-0.1500, ic=-0.107, p=0.0304, n=1008) | positive (delta=0.1950, p=6.67e-07, focus n=1008) | none (delta=-0.0176, p=0.826, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 6 | Taiwan | EWT | SPY | 2.75 | positive (b=0.1342, ic=0.146, p=2.87e-05, n=1008) | negative (b=-0.1555, ic=-0.106, p=0.023, n=1008) | positive (delta=0.2034, p=8.45e-07, focus n=1008) | none (delta=0.0166, p=0.837, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 7 | Taiwan | EWT | QQQ | 1.75 | positive (b=0.0919, ic=0.128, p=0.000222, n=1008) | none (b=-0.0984, ic=-0.087, p=0.061, n=1008) | positive (delta=0.1349, p=8.89e-06, focus n=1008) | none (delta=-0.0400, p=0.506, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 8 | Japan | DXJ | us_basket | 1.75 | none (b=0.0714, ic=0.084, p=0.0978, n=1008) | negative (b=-0.1627, ic=-0.121, p=0.0132, n=1008) | negative (delta=-0.2169, p=0.00065, focus n=1008) | none (delta=-0.1112, p=0.185, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 9 | Japan | DXJ | QQQ | 1.75 | none (b=0.0522, ic=0.076, p=0.0795, n=1008) | negative (b=-0.1164, ic=-0.107, p=0.0169, n=1008) | negative (delta=-0.1784, p=0.00015, focus n=1008) | none (delta=-0.0701, p=0.266, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 10 | Japan | DXJ | SPY | 1.75 | none (b=0.0741, ic=0.084, p=0.0997, n=1008) | negative (b=-0.1597, ic=-0.114, p=0.0126, n=1008) | negative (delta=-0.2155, p=0.00104, focus n=1008) | none (delta=-0.0953, p=0.254, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 11 | Japan | DXJ | DIA | 1.75 | none (b=0.0772, ic=0.084, p=0.154, n=1008) | negative (b=-0.1905, ic=-0.130, p=0.0197, n=1008) | negative (delta=-0.2203, p=0.00343, focus n=1008) | none (delta=-0.1600, p=0.112, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 12 | Korea | EWY | QQQ | 1.00 | negative (b=-0.1091, ic=-0.136, p=0.00386, n=1008) | none (b=-0.1351, ic=-0.095, p=0.0551, n=1008) | none (delta=-0.0353, p=0.397, focus n=1008) | none (delta=-0.1307, p=0.0931, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 13 | Korea | EWY | DIA | 1.00 | negative (b=-0.1095, ic=-0.102, p=0.026, n=1008) | none (b=-0.1993, ic=-0.104, p=0.0698, n=1008) | none (delta=0.0450, p=0.442, focus n=1008) | none (delta=-0.0328, p=0.789, focus n=1008) | F negative->none; P none->none; agree=False |  |
| 14 | Korea | FLKR | us_basket | 1.00 | negative (b=-0.1256, ic=-0.126, p=0.00601, n=1008) | none (b=-0.1236, ic=-0.074, p=0.136, n=1008) | none (delta=-0.0876, p=0.199, focus n=1008) | none (delta=0.0273, p=0.811, focus n=1008) | F negative->none; P none->none; agree=False |  |
| 15 | Korea | FLKR | QQQ | 1.00 | negative (b=-0.1091, ic=-0.136, p=0.00386, n=1008) | none (b=-0.0888, ic=-0.065, p=0.151, n=1008) | none (delta=-0.0694, p=0.199, focus n=1008) | none (delta=0.0375, p=0.662, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 16 | Korea | FLKR | SPY | 1.00 | negative (b=-0.1258, ic=-0.122, p=0.00837, n=1008) | none (b=-0.1289, ic=-0.074, p=0.122, n=1008) | none (delta=-0.0937, p=0.188, focus n=1008) | none (delta=0.0355, p=0.762, focus n=1008) | F negative->none; P none->none; agree=False |  |
| 17 | Korea | FLKR | DIA | 1.00 | negative (b=-0.1095, ic=-0.102, p=0.026, n=1008) | none (b=-0.1359, ic=-0.075, p=0.173, n=1008) | none (delta=-0.0824, p=0.261, focus n=1008) | none (delta=-0.0104, p=0.938, focus n=1008) | F negative->none; P none->none; agree=False |  |
| 18 | Korea | KORU | us_basket | 1.00 | negative (b=-0.1256, ic=-0.126, p=0.00601, n=1008) | none (b=-0.4414, ic=-0.087, p=0.0516, n=1008) | none (delta=-0.0642, p=0.279, focus n=1008) | none (delta=-0.0248, p=0.93, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 19 | Korea | KORU | QQQ | 1.00 | negative (b=-0.1091, ic=-0.136, p=0.00386, n=1008) | none (b=-0.3111, ic=-0.076, p=0.0687, n=1008) | none (delta=-0.0579, p=0.221, focus n=1008) | none (delta=0.0054, p=0.98, focus n=1008) | F negative->none; P negative->none; agree=False |  |
| 20 | Korea | KORU | DIA | 1.00 | negative (b=-0.1095, ic=-0.102, p=0.026, n=1008) | none (b=-0.4657, ic=-0.085, p=0.0815, n=1008) | none (delta=-0.0524, p=0.411, focus n=1008) | none (delta=-0.0568, p=0.863, focus n=1008) | F negative->none; P none->none; agree=False |  |
| 21 | ChinaHK | FXI | SPY | 1.00 | none (b=-0.0418, ic=-0.038, p=0.337, n=1008) | negative (b=-0.1664, ic=-0.083, p=0.0447, n=1008) | none (delta=0.0496, p=0.374, focus n=1008) | none (delta=0.1483, p=0.159, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 22 | ChinaHK | FXI | DIA | 1.00 | none (b=-0.0420, ic=-0.037, p=0.37, n=1008) | negative (b=-0.2130, ic=-0.102, p=0.0218, n=1008) | none (delta=0.0666, p=0.262, focus n=1008) | none (delta=0.1196, p=0.3, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 23 | ChinaHK | ASHR | us_basket | 1.00 | none (b=-0.0427, ic=-0.040, p=0.313, n=1008) | negative (b=-0.1446, ic=-0.088, p=0.0409, n=1008) | none (delta=0.0112, p=0.837, focus n=1008) | none (delta=-0.0709, p=0.462, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 24 | ChinaHK | ASHR | SPY | 1.00 | none (b=-0.0418, ic=-0.038, p=0.337, n=1008) | negative (b=-0.1451, ic=-0.085, p=0.0368, n=1008) | none (delta=0.0153, p=0.787, focus n=1008) | none (delta=-0.0699, p=0.469, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 25 | ChinaHK | ASHR | DIA | 1.00 | none (b=-0.0420, ic=-0.037, p=0.37, n=1008) | negative (b=-0.2037, ic=-0.114, p=0.0114, n=1008) | none (delta=0.0158, p=0.794, focus n=1008) | none (delta=-0.1235, p=0.251, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 26 | Japan | EWJ | us_basket | 0.75 | none (b=0.0714, ic=0.084, p=0.0978, n=1008) | none (b=-0.0753, ic=-0.065, p=0.136, n=1008) | negative (delta=-0.1387, p=0.00654, focus n=1008) | none (delta=0.0285, p=0.624, focus n=1008) | F none->positive; P none->none; agree=False |  |
| 27 | Japan | EWJ | QQQ | 0.75 | none (b=0.0522, ic=0.076, p=0.0795, n=1008) | none (b=-0.0498, ic=-0.053, p=0.194, n=1008) | negative (delta=-0.0796, p=0.0235, focus n=1008) | none (delta=0.0034, p=0.938, focus n=1008) | F none->positive; P negative->none; agree=False |  |
| 28 | Japan | EWJ | SPY | 0.75 | none (b=0.0741, ic=0.084, p=0.0997, n=1008) | none (b=-0.0735, ic=-0.061, p=0.141, n=1008) | negative (delta=-0.1573, p=0.00382, focus n=1008) | none (delta=0.0491, p=0.407, focus n=1008) | F none->positive; P none->none; agree=False |  |
| 29 | Japan | EWJ | DIA | 0.75 | none (b=0.0772, ic=0.084, p=0.154, n=1008) | none (b=-0.0960, ic=-0.076, p=0.122, n=1008) | negative (delta=-0.1341, p=0.0382, focus n=1008) | none (delta=0.0498, p=0.489, focus n=1008) | F none->positive; P none->none; agree=False |  |
| 30 | India | EPI | us_basket | 0.75 | none (b=-0.0199, ic=-0.019, p=0.759, n=1008) | none (b=-0.1488, ic=-0.095, p=0.153, n=1008) | negative (delta=-0.2187, p=0.00309, focus n=1008) | none (delta=0.0596, p=0.608, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 31 | India | EPI | QQQ | 0.75 | none (b=-0.0198, ic=-0.023, p=0.634, n=1008) | none (b=-0.1155, ic=-0.091, p=0.126, n=1008) | negative (delta=-0.1932, p=0.000108, focus n=1008) | none (delta=0.0057, p=0.948, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 32 | India | EPI | SPY | 0.75 | none (b=-0.0265, ic=-0.024, p=0.698, n=1008) | none (b=-0.1439, ic=-0.088, p=0.167, n=1008) | negative (delta=-0.2126, p=0.00597, focus n=1008) | none (delta=0.0993, p=0.395, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 33 | India | EPI | DIA | 0.75 | none (b=-0.0058, ic=-0.005, p=0.946, n=1008) | none (b=-0.1604, ic=-0.094, p=0.202, n=1008) | negative (delta=-0.2056, p=0.0308, focus n=1008) | none (delta=0.0863, p=0.531, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 34 | ChinaHK | FXI | us_basket | 0.00 | none (b=-0.0427, ic=-0.040, p=0.313, n=1008) | none (b=-0.1625, ic=-0.084, p=0.0524, n=1008) | none (delta=0.0392, p=0.467, focus n=1008) | none (delta=0.1236, p=0.24, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 35 | ChinaHK | FXI | QQQ | 0.00 | none (b=-0.0350, ic=-0.041, p=0.294, n=1008) | none (b=-0.0995, ic=-0.064, p=0.136, n=1008) | none (delta=0.0081, p=0.848, focus n=1008) | none (delta=0.0847, p=0.315, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 36 | ChinaHK | EWH | us_basket | 0.00 | none (b=-0.0427, ic=-0.040, p=0.313, n=1008) | none (b=-0.1177, ic=-0.087, p=0.0783, n=1008) | none (delta=-0.0717, p=0.14, focus n=1008) | none (delta=0.0385, p=0.624, focus n=1008) | F none->none; P none->none; agree=False |  |
| 37 | ChinaHK | EWH | QQQ | 0.00 | none (b=-0.0350, ic=-0.041, p=0.294, n=1008) | none (b=-0.0876, ic=-0.080, p=0.0896, n=1008) | none (delta=-0.0536, p=0.137, focus n=1008) | none (delta=-0.0205, p=0.716, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 38 | ChinaHK | EWH | SPY | 0.00 | none (b=-0.0418, ic=-0.038, p=0.337, n=1008) | none (b=-0.1128, ic=-0.080, p=0.0822, n=1008) | none (delta=-0.0555, p=0.282, focus n=1008) | none (delta=0.0794, p=0.316, focus n=1008) | F none->none; P none->none; agree=False |  |
| 39 | ChinaHK | EWH | DIA | 0.00 | none (b=-0.0420, ic=-0.037, p=0.37, n=1008) | none (b=-0.1346, ic=-0.091, p=0.0882, n=1008) | none (delta=-0.0174, p=0.746, focus n=1008) | none (delta=0.0515, p=0.562, focus n=1008) | F none->none; P none->none; agree=False |  |
| 40 | ChinaHK | ASHR | QQQ | 0.00 | none (b=-0.0350, ic=-0.041, p=0.294, n=1008) | none (b=-0.0825, ic=-0.062, p=0.135, n=1008) | none (delta=0.0039, p=0.927, focus n=1008) | none (delta=-0.0281, p=0.708, focus n=1008) | F none->none; P negative->none; agree=False |  |
| 41 | India | INDA | us_basket | 0.00 | none (b=-0.0199, ic=-0.019, p=0.759, n=1008) | none (b=-0.1682, ic=-0.100, p=0.169, n=1008) | none (delta=-0.0439, p=0.522, focus n=1008) | none (delta=-0.0603, p=0.639, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 42 | India | INDA | QQQ | 0.00 | none (b=-0.0198, ic=-0.023, p=0.634, n=1008) | none (b=-0.1259, ic=-0.093, p=0.155, n=1008) | none (delta=-0.0437, p=0.329, focus n=1008) | none (delta=-0.0614, p=0.513, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 43 | India | INDA | SPY | 0.00 | none (b=-0.0265, ic=-0.024, p=0.698, n=1008) | none (b=-0.1631, ic=-0.093, p=0.176, n=1008) | none (delta=-0.0472, p=0.513, focus n=1008) | none (delta=-0.0397, p=0.755, focus n=1008) | F none->none; P none->none; agree=False | alignment |
| 44 | India | INDA | DIA | 0.00 | none (b=-0.0058, ic=-0.005, p=0.946, n=1008) | none (b=-0.1893, ic=-0.104, p=0.204, n=1008) | none (delta=-0.0247, p=0.783, focus n=1008) | none (delta=-0.0590, p=0.705, focus n=1008) | F none->none; P none->none; agree=False | alignment |

## Bin Details

### ChinaHK

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| FXI | SPY | foreign | negative (b=-0.108, p=0.0278) | none (b=-0.034, p=0.531) | negative (b=-0.120, p=0.0106) | none (b=-0.042, p=0.337) | none (b=-0.032, p=0.624) |
| FXI | SPY | proxy | negative (b=-0.389, p=2e-05) | none (b=-0.141, p=0.132) | negative (b=-0.212, p=0.0137) | negative (b=-0.166, p=0.0447) | none (b=-0.149, p=0.137) |
| FXI | DIA | foreign | negative (b=-0.135, p=0.00877) | none (b=-0.032, p=0.588) | negative (b=-0.128, p=0.0098) | none (b=-0.042, p=0.37) | none (b=-0.016, p=0.832) |
| FXI | DIA | proxy | negative (b=-0.415, p=2.06e-05) | none (b=-0.156, p=0.125) | negative (b=-0.218, p=0.0143) | negative (b=-0.213, p=0.0218) | none (b=-0.146, p=0.195) |
| ASHR | us_basket | foreign | none | none (b=-0.007, p=0.915) | negative (b=-0.106, p=0.0202) | none (b=-0.043, p=0.313) | none (b=-0.040, p=0.51) |
| ASHR | us_basket | proxy | none | none (b=-0.062, p=0.775) | none (b=-0.128, p=0.183) | negative (b=-0.145, p=0.0409) | none (b=-0.040, p=0.596) |
| ASHR | SPY | foreign | none | none (b=-0.029, p=0.662) | negative (b=-0.120, p=0.0106) | none (b=-0.042, p=0.337) | none (b=-0.032, p=0.624) |
| ASHR | SPY | proxy | none | none (b=-0.112, p=0.603) | none (b=-0.117, p=0.25) | negative (b=-0.145, p=0.0368) | none (b=-0.033, p=0.671) |
| ASHR | DIA | foreign | none | none (b=-0.032, p=0.641) | negative (b=-0.128, p=0.0098) | none (b=-0.042, p=0.37) | none (b=-0.016, p=0.832) |
| ASHR | DIA | proxy | none | none (b=-0.166, p=0.464) | none (b=-0.103, p=0.312) | negative (b=-0.204, p=0.0114) | none (b=-0.019, p=0.826) |
| FXI | us_basket | foreign | negative (b=-0.097, p=0.0457) | none (b=-0.017, p=0.755) | negative (b=-0.106, p=0.0202) | none (b=-0.043, p=0.313) | none (b=-0.040, p=0.51) |
| FXI | us_basket | proxy | negative (b=-0.359, p=0.000108) | none (b=-0.095, p=0.335) | negative (b=-0.195, p=0.0158) | none (b=-0.162, p=0.0524) | none (b=-0.156, p=0.1) |
| FXI | QQQ | foreign | none (b=-0.045, p=0.259) | none (b=0.006, p=0.89) | none (b=-0.065, p=0.0795) | none (b=-0.035, p=0.294) | none (b=-0.048, p=0.271) |
| FXI | QQQ | proxy | negative (b=-0.237, p=0.00347) | none (b=-0.010, p=0.911) | negative (b=-0.135, p=0.0325) | none (b=-0.100, p=0.136) | none (b=-0.131, p=0.0544) |
| EWH | us_basket | foreign | none (b=0.047, p=0.0924) | none (b=-0.017, p=0.755) | negative (b=-0.106, p=0.0202) | none (b=-0.043, p=0.313) | none (b=-0.040, p=0.51) |
| EWH | us_basket | proxy | negative (b=-0.180, p=0.000229) | none (b=0.054, p=0.536) | none (b=-0.061, p=0.28) | none (b=-0.118, p=0.0783) | none (b=-0.087, p=0.167) |
| EWH | QQQ | foreign | none (b=0.030, p=0.0521) | none (b=0.006, p=0.89) | none (b=-0.065, p=0.0795) | none (b=-0.035, p=0.294) | none (b=-0.048, p=0.271) |
| EWH | QQQ | proxy | negative (b=-0.073, p=0.00517) | none (b=0.096, p=0.223) | none (b=-0.029, p=0.52) | none (b=-0.088, p=0.0896) | negative (b=-0.100, p=0.0272) |
| EWH | SPY | foreign | none (b=0.030, p=0.354) | none (b=-0.034, p=0.531) | negative (b=-0.120, p=0.0106) | none (b=-0.042, p=0.337) | none (b=-0.032, p=0.624) |
| EWH | SPY | proxy | negative (b=-0.224, p=4.01e-05) | none (b=0.012, p=0.878) | none (b=-0.074, p=0.222) | none (b=-0.113, p=0.0822) | none (b=-0.080, p=0.222) |
| EWH | DIA | foreign | none (b=-0.016, p=0.615) | none (b=-0.032, p=0.588) | negative (b=-0.128, p=0.0098) | none (b=-0.042, p=0.37) | none (b=-0.016, p=0.832) |
| EWH | DIA | proxy | negative (b=-0.224, p=6.5e-06) | none (b=0.014, p=0.873) | none (b=-0.085, p=0.158) | none (b=-0.135, p=0.0882) | none (b=-0.028, p=0.715) |
| ASHR | QQQ | foreign | none | none (b=0.024, p=0.647) | none (b=-0.065, p=0.0795) | none (b=-0.035, p=0.294) | none (b=-0.048, p=0.271) |
| ASHR | QQQ | proxy | none | none (b=0.043, p=0.814) | none (b=-0.124, p=0.107) | none (b=-0.083, p=0.135) | none (b=-0.045, p=0.411) |

### India

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EPI | us_basket | foreign | positive (b=0.315, p=2.05e-08) | none (b=0.093, p=0.091) | none (b=-0.001, p=0.989) | none (b=-0.020, p=0.759) | none (b=0.019, p=0.449) |
| EPI | us_basket | proxy | negative (b=-0.275, p=0.000656) | none (b=-0.034, p=0.822) | negative (b=-0.183, p=0.00786) | none (b=-0.149, p=0.153) | negative (b=-0.104, p=0.0306) |
| EPI | QQQ | foreign | positive (b=0.300, p=4.53e-10) | none (b=0.085, p=0.0557) | none (b=0.024, p=0.469) | none (b=-0.020, p=0.634) | none (b=0.008, p=0.688) |
| EPI | QQQ | proxy | negative (b=-0.177, p=0.018) | none (b=0.050, p=0.725) | none (b=-0.096, p=0.0761) | none (b=-0.116, p=0.126) | negative (b=-0.086, p=0.0145) |
| EPI | SPY | foreign | positive (b=0.284, p=2.29e-07) | none (b=0.089, p=0.119) | none (b=-0.016, p=0.735) | none (b=-0.027, p=0.698) | none (b=0.020, p=0.43) |
| EPI | SPY | proxy | negative (b=-0.309, p=8.91e-05) | none (b=-0.083, p=0.527) | negative (b=-0.229, p=0.00218) | none (b=-0.144, p=0.167) | negative (b=-0.105, p=0.0331) |
| EPI | DIA | foreign | positive (b=0.311, p=1.08e-06) | none (b=0.084, p=0.156) | none (b=-0.028, p=0.556) | none (b=-0.006, p=0.946) | none (b=0.031, p=0.278) |
| EPI | DIA | proxy | negative (b=-0.313, p=0.000248) | none (b=-0.105, p=0.478) | negative (b=-0.227, p=0.00205) | none (b=-0.160, p=0.202) | none (b=-0.093, p=0.132) |
| INDA | us_basket | foreign | none (b=-0.066, p=0.442) | none (b=0.093, p=0.091) | none (b=-0.001, p=0.989) | none (b=-0.020, p=0.759) | none (b=0.019, p=0.449) |
| INDA | us_basket | proxy | none (b=0.163, p=0.331) | none (b=-0.092, p=0.375) | negative (b=-0.196, p=0.00937) | none (b=-0.168, p=0.169) | negative (b=-0.099, p=0.0315) |
| INDA | QQQ | foreign | none (b=-0.061, p=0.383) | none (b=0.085, p=0.0557) | none (b=0.024, p=0.469) | none (b=-0.020, p=0.634) | none (b=0.008, p=0.688) |
| INDA | QQQ | proxy | none (b=0.096, p=0.469) | none (b=-0.034, p=0.697) | none (b=-0.099, p=0.0951) | none (b=-0.126, p=0.155) | negative (b=-0.082, p=0.0146) |
| INDA | SPY | foreign | none (b=-0.056, p=0.528) | none (b=0.089, p=0.119) | none (b=-0.016, p=0.735) | none (b=-0.027, p=0.698) | none (b=0.020, p=0.43) |
| INDA | SPY | proxy | none (b=0.179, p=0.303) | none (b=-0.113, p=0.265) | negative (b=-0.245, p=0.00257) | none (b=-0.163, p=0.176) | negative (b=-0.102, p=0.0291) |
| INDA | DIA | foreign | none (b=-0.064, p=0.497) | none (b=0.084, p=0.156) | none (b=-0.028, p=0.556) | none (b=-0.006, p=0.946) | none (b=0.031, p=0.278) |
| INDA | DIA | proxy | none (b=0.215, p=0.278) | none (b=-0.136, p=0.209) | negative (b=-0.253, p=0.00197) | none (b=-0.189, p=0.204) | none (b=-0.085, p=0.151) |

### Japan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| DXJ | us_basket | foreign | positive (b=0.326, p=7.45e-07) | none (b=0.095, p=0.255) | positive (b=0.124, p=0.0432) | none (b=0.071, p=0.0978) | positive (b=0.370, p=1.69e-05) |
| DXJ | us_basket | proxy | none (b=-0.019, p=0.778) | none (b=-0.018, p=0.885) | none (b=-0.044, p=0.546) | negative (b=-0.163, p=0.0132) | none (b=-0.203, p=0.112) |
| DXJ | QQQ | foreign | positive (b=0.275, p=2.76e-07) | none (b=0.082, p=0.229) | none (b=0.070, p=0.142) | none (b=0.052, p=0.0795) | positive (b=0.283, p=5.85e-05) |
| DXJ | QQQ | proxy | none (b=-0.019, p=0.727) | none (b=0.003, p=0.973) | none (b=-0.044, p=0.445) | negative (b=-0.116, p=0.0169) | none (b=-0.157, p=0.0939) |
| DXJ | SPY | foreign | positive (b=0.315, p=1.76e-06) | none (b=0.094, p=0.265) | positive (b=0.149, p=0.0245) | none (b=0.074, p=0.0997) | positive (b=0.380, p=6.95e-06) |
| DXJ | SPY | proxy | none (b=-0.034, p=0.623) | none (b=-0.045, p=0.724) | none (b=-0.048, p=0.54) | negative (b=-0.160, p=0.0126) | none (b=-0.216, p=0.0927) |
| DXJ | DIA | foreign | positive (b=0.339, p=2.88e-06) | none (b=0.090, p=0.313) | positive (b=0.151, p=0.0221) | none (b=0.077, p=0.154) | positive (b=0.363, p=0.000563) |
| DXJ | DIA | proxy | none (b=0.002, p=0.981) | none (b=-0.019, p=0.889) | none (b=-0.027, p=0.74) | negative (b=-0.191, p=0.0197) | none (b=-0.188, p=0.22) |
| EWJ | us_basket | foreign | positive (b=0.207, p=1.57e-11) | none (b=0.095, p=0.255) | positive (b=0.124, p=0.0432) | none (b=0.071, p=0.0978) | positive (b=0.370, p=1.69e-05) |
| EWJ | us_basket | proxy | negative (b=-0.109, p=0.00104) | none (b=-0.008, p=0.933) | none (b=-0.028, p=0.616) | none (b=-0.075, p=0.136) | none (b=-0.162, p=0.0608) |
| EWJ | QQQ | foreign | positive (b=0.124, p=7.62e-10) | none (b=0.082, p=0.229) | none (b=0.070, p=0.142) | none (b=0.052, p=0.0795) | positive (b=0.283, p=5.85e-05) |
| EWJ | QQQ | proxy | negative (b=-0.051, p=0.0186) | none (b=0.016, p=0.82) | none (b=-0.030, p=0.488) | none (b=-0.050, p=0.194) | negative (b=-0.133, p=0.0349) |
| EWJ | SPY | foreign | positive (b=0.229, p=5.5e-11) | none (b=0.094, p=0.265) | positive (b=0.149, p=0.0245) | none (b=0.074, p=0.0997) | positive (b=0.380, p=6.95e-06) |
| EWJ | SPY | proxy | negative (b=-0.130, p=0.000485) | none (b=-0.026, p=0.782) | none (b=-0.025, p=0.677) | none (b=-0.074, p=0.141) | negative (b=-0.174, p=0.0456) |
| EWJ | DIA | foreign | positive (b=0.208, p=5.29e-07) | none (b=0.090, p=0.313) | positive (b=0.151, p=0.0221) | none (b=0.077, p=0.154) | positive (b=0.363, p=0.000563) |
| EWJ | DIA | proxy | negative (b=-0.166, p=0.00013) | none (b=-0.024, p=0.805) | none (b=-0.019, p=0.762) | none (b=-0.096, p=0.122) | none (b=-0.132, p=0.224) |

### Korea

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWY | us_basket | foreign | negative (b=-0.142, p=5.69e-06) | negative (b=-0.131, p=0.00834) | negative (b=-0.128, p=0.00418) | negative (b=-0.126, p=0.00601) | none (b=0.021, p=0.722) |
| EWY | us_basket | proxy | none (b=-0.052, p=0.368) | none (b=-0.103, p=0.141) | negative (b=-0.222, p=0.00745) | negative (b=-0.183, p=0.0473) | negative (b=-0.253, p=0.00992) |
| EWY | SPY | foreign | negative (b=-0.159, p=5.61e-06) | negative (b=-0.145, p=0.00439) | negative (b=-0.130, p=0.00554) | negative (b=-0.126, p=0.00837) | none (b=0.022, p=0.706) |
| EWY | SPY | proxy | none (b=-0.116, p=0.075) | none (b=-0.126, p=0.0794) | negative (b=-0.230, p=0.00994) | negative (b=-0.185, p=0.0384) | negative (b=-0.265, p=0.00725) |
| KORU | SPY | foreign | none | negative (b=-0.141, p=0.00871) | negative (b=-0.130, p=0.00554) | negative (b=-0.126, p=0.00837) | none (b=0.022, p=0.706) |
| KORU | SPY | proxy | none | none (b=0.107, p=0.621) | none (b=-0.498, p=0.0672) | negative (b=-0.488, p=0.0388) | negative (b=-0.710, p=0.0118) |
| EWY | QQQ | foreign | negative (b=-0.078, p=0.000167) | negative (b=-0.092, p=0.0251) | negative (b=-0.099, p=0.00396) | negative (b=-0.109, p=0.00386) | none (b=0.000, p=0.993) |
| EWY | QQQ | proxy | none (b=0.028, p=0.469) | none (b=-0.048, p=0.414) | negative (b=-0.160, p=0.0102) | none (b=-0.135, p=0.0551) | negative (b=-0.199, p=0.00834) |
| EWY | DIA | foreign | negative (b=-0.184, p=2.29e-06) | negative (b=-0.142, p=0.00717) | negative (b=-0.135, p=0.00751) | negative (b=-0.110, p=0.026) | none (b=0.051, p=0.415) |
| EWY | DIA | proxy | negative (b=-0.152, p=0.0275) | none (b=-0.141, p=0.0643) | negative (b=-0.246, p=0.00814) | none (b=-0.199, p=0.0698) | none (b=-0.233, p=0.0504) |
| FLKR | us_basket | foreign | none | none | negative (b=-0.162, p=0.00688) | negative (b=-0.126, p=0.00601) | none (b=0.021, p=0.722) |
| FLKR | us_basket | proxy | none | none | none (b=-0.021, p=0.85) | none (b=-0.124, p=0.136) | negative (b=-0.225, p=0.0193) |
| FLKR | QQQ | foreign | none | none | negative (b=-0.133, p=0.00563) | negative (b=-0.109, p=0.00386) | none (b=0.000, p=0.993) |
| FLKR | QQQ | proxy | none | none | none (b=-0.022, p=0.79) | none (b=-0.089, p=0.151) | negative (b=-0.179, p=0.015) |
| FLKR | SPY | foreign | none | none | negative (b=-0.169, p=0.00921) | negative (b=-0.126, p=0.00837) | none (b=0.022, p=0.706) |
| FLKR | SPY | proxy | none | none | none (b=-0.016, p=0.894) | none (b=-0.129, p=0.122) | negative (b=-0.237, p=0.0142) |
| FLKR | DIA | foreign | none | none | negative (b=-0.167, p=0.0105) | negative (b=-0.110, p=0.026) | none (b=0.051, p=0.415) |
| FLKR | DIA | proxy | none | none | none (b=-0.018, p=0.884) | none (b=-0.136, p=0.173) | none (b=-0.201, p=0.0854) |
| KORU | us_basket | foreign | none | negative (b=-0.127, p=0.0143) | negative (b=-0.128, p=0.00418) | negative (b=-0.126, p=0.00601) | none (b=0.021, p=0.722) |
| KORU | us_basket | proxy | none | none (b=0.157, p=0.487) | none (b=-0.486, p=0.0547) | none (b=-0.441, p=0.0516) | negative (b=-0.679, p=0.0154) |
| KORU | QQQ | foreign | none | negative (b=-0.091, p=0.0331) | negative (b=-0.099, p=0.00396) | negative (b=-0.109, p=0.00386) | none (b=0.000, p=0.993) |
| KORU | QQQ | proxy | none | none (b=0.209, p=0.316) | none (b=-0.362, p=0.0539) | none (b=-0.311, p=0.0687) | negative (b=-0.537, p=0.0125) |
| KORU | DIA | foreign | none | negative (b=-0.135, p=0.0141) | negative (b=-0.135, p=0.00751) | negative (b=-0.110, p=0.026) | none (b=0.051, p=0.415) |
| KORU | DIA | proxy | none | none (b=0.085, p=0.721) | none (b=-0.525, p=0.069) | none (b=-0.466, p=0.0815) | none (b=-0.617, p=0.0689) |

### Taiwan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWT | DIA | foreign | negative (b=-0.174, p=4.62e-10) | none (b=0.084, p=0.143) | positive (b=0.164, p=0.000541) | positive (b=0.141, p=6.46e-05) | positive (b=0.360, p=5.59e-08) |
| EWT | DIA | proxy | negative (b=-0.190, p=0.000951) | none (b=-0.075, p=0.382) | negative (b=-0.164, p=0.0193) | negative (b=-0.183, p=0.0261) | none (b=-0.190, p=0.149) |
| EWT | us_basket | foreign | negative (b=-0.154, p=9.45e-10) | none (b=0.096, p=0.1) | positive (b=0.168, p=0.000146) | positive (b=0.128, p=3.4e-05) | positive (b=0.352, p=1.86e-11) |
| EWT | us_basket | proxy | negative (b=-0.134, p=0.00619) | none (b=-0.025, p=0.765) | negative (b=-0.138, p=0.0388) | negative (b=-0.150, p=0.0304) | none (b=-0.183, p=0.101) |
| EWT | SPY | foreign | negative (b=-0.166, p=3.08e-10) | none (b=0.074, p=0.155) | positive (b=0.173, p=0.000341) | positive (b=0.134, p=2.87e-05) | positive (b=0.356, p=9.96e-12) |
| EWT | SPY | proxy | negative (b=-0.180, p=0.000737) | none (b=-0.057, p=0.476) | negative (b=-0.160, p=0.0254) | negative (b=-0.156, p=0.023) | none (b=-0.190, p=0.0969) |
| EWT | QQQ | foreign | negative (b=-0.097, p=6.25e-07) | none (b=0.101, p=0.071) | positive (b=0.134, p=8.86e-05) | positive (b=0.092, p=0.000222) | positive (b=0.267, p=9.48e-11) |
| EWT | QQQ | proxy | none (b=-0.054, p=0.119) | none (b=0.032, p=0.66) | none (b=-0.084, p=0.115) | none (b=-0.098, p=0.061) | none (b=-0.134, p=0.103) |

## Detector Update

- Treat 2019-2022 as a calibration example for regime detection, not as proof of a live edge.
- Use fixed-bin and interaction tests to label historical regimes.
- Promote only when the current rolling bin has signed `A -> B` and `A -> T` agreement.
- Penalize candidates whose foreign index and tradable proxy disagree, even if one side is strong.
- Apply multiple-testing correction before promoting any binned candidate.