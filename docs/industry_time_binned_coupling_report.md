# Time-Binned Coupling Report

Question: was 2019-2022 a real signed coupling regime, and could it have been detected without hindsight?

- Universe: `config/universe.asia-core.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Focus period: 2019-01-01 to 2022-12-31
- Clean overnight filter: on
- Cause symbols: `config/us_industry_causes.toml`
- Candidate analyses: 341

## Bottom Line

- 2019-2022 foreign/proxy signed agreements: 8
- 2019-2021 detect then 2022 confirm agreements: 0
- A high score is research priority only; current promotion still needs recent signed foreign/proxy agreement.

## 2019-2022 Ranked Candidates

| Rank | Market | Proxy | Cause | Score | Foreign 2019-2022 | Proxy 2019-2022 | Foreign Interaction | Proxy Interaction | Detect/Test | Risk |
|---:|---|---|---|---:|---|---|---|---|---|---|
| 1 | India | INDA | FTXG | 8.25 | negative (b=-0.1107, ic=-0.123, p=0.0222, n=754) | negative (b=-0.2460, ic=-0.176, p=0.00393, n=754) | negative (delta=-0.1664, p=0.00482, focus n=754) | negative (delta=-0.2666, p=0.0189, focus n=754) | F none->none; P negative->negative; agree=False | alignment |
| 2 | India | INDA | XLP | 7.50 | negative (b=-0.2038, ic=-0.172, p=0.0319, n=754) | negative (b=-0.3213, ic=-0.174, p=0.00736, n=754) | negative (delta=-0.2249, p=0.0242, focus n=754) | none (delta=-0.2495, p=0.059, focus n=754) | F none->none; P negative->negative; agree=False | alignment |
| 3 | India | EPI | FTXG | 7.50 | negative (b=-0.1107, ic=-0.123, p=0.0222, n=754) | negative (b=-0.2088, ic=-0.159, p=0.00501, n=754) | negative (delta=-0.1664, p=0.00482, focus n=754) | none (delta=-0.1989, p=0.055, focus n=754) | F none->none; P negative->negative; agree=False | alignment |
| 4 | India | EPI | XLP | 7.50 | negative (b=-0.2038, ic=-0.172, p=0.0319, n=754) | negative (b=-0.2980, ic=-0.172, p=0.011, n=754) | negative (delta=-0.3799, p=0.000487, focus n=754) | none (delta=-0.1434, p=0.329, focus n=754) | F none->none; P negative->negative; agree=False | alignment |
| 5 | Korea | FLKR | XLP | 6.75 | negative (b=-0.1923, ic=-0.165, p=0.0251, n=756) | negative (b=-0.2657, ic=-0.141, p=0.0248, n=756) | negative (delta=-0.2379, p=0.0235, focus n=756) | none (delta=-0.2519, p=0.136, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 6 | Korea | EWY | IHI | 6.00 | negative (b=-0.1168, ic=-0.134, p=0.0338, n=756) | negative (b=-0.1671, ic=-0.114, p=0.0486, n=756) | none (delta=-0.0068, p=0.918, focus n=756) | none (delta=0.0208, p=0.855, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 7 | Korea | EWY | XLP | 6.00 | negative (b=-0.1923, ic=-0.165, p=0.0251, n=756) | negative (b=-0.2866, ic=-0.146, p=0.0169, n=756) | none (delta=0.0023, p=0.98, focus n=756) | none (delta=-0.0840, p=0.565, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 8 | Korea | KORU | XLP | 6.00 | negative (b=-0.1923, ic=-0.165, p=0.0251, n=756) | negative (b=-1.0023, ic=-0.174, p=0.0128, n=756) | none (delta=-0.1645, p=0.0849, focus n=756) | none (delta=-0.8704, p=0.062, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 9 | Taiwan | EWT | IGV | 2.75 | positive (b=0.0520, ic=0.096, p=0.0243, n=745) | negative (b=-0.1066, ic=-0.122, p=0.0306, n=745) | positive (delta=0.1183, p=6.44e-05, focus n=745) | none (delta=0.0212, p=0.715, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 10 | Taiwan | EWT | SOXX | 2.50 | positive (b=0.0767, ic=0.156, p=0.000324, n=745) | none (b=-0.0448, ic=-0.056, p=0.312, n=745) | positive (delta=0.1135, p=2.01e-05, focus n=745) | none (delta=0.0339, p=0.502, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 11 | Taiwan | EWT | MOO | 2.50 | positive (b=0.1561, ic=0.170, p=0.000178, n=745) | none (b=-0.1174, ic=-0.079, p=0.117, n=745) | positive (delta=0.2068, p=2.7e-05, focus n=745) | none (delta=0.0373, p=0.675, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 12 | Taiwan | EWT | XLE | 2.50 | positive (b=0.0770, ic=0.158, p=0.00385, n=745) | none (b=-0.0302, ic=-0.038, p=0.404, n=745) | positive (delta=0.1374, p=2.39e-05, focus n=745) | positive (delta=0.1569, p=0.00166, focus n=745) | F positive->none; P none->none; agree=False |  |
| 13 | Taiwan | EWT | OIH | 2.50 | positive (b=0.0483, ic=0.148, p=0.00403, n=745) | none (b=0.0099, ic=0.019, p=0.666, n=745) | positive (delta=0.0673, p=0.00165, focus n=745) | positive (delta=0.1178, p=0.000453, focus n=745) | F positive->none; P none->none; agree=False |  |
| 14 | Taiwan | EWT | XME | 2.50 | positive (b=0.0687, ic=0.155, p=0.00681, n=745) | none (b=-0.0105, ic=-0.015, p=0.774, n=745) | positive (delta=0.0830, p=0.00432, focus n=745) | positive (delta=0.0919, p=0.0409, focus n=745) | F none->positive; P none->none; agree=False |  |
| 15 | Taiwan | EWT | XLI | 2.50 | positive (b=0.1015, ic=0.128, p=0.00098, n=745) | none (b=-0.1104, ic=-0.086, p=0.0954, n=745) | positive (delta=0.1976, p=4.89e-07, focus n=745) | none (delta=0.0963, p=0.211, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 16 | Taiwan | EWT | ITA | 2.50 | positive (b=0.0918, ic=0.151, p=0.00082, n=745) | none (b=-0.0647, ic=-0.066, p=0.273, n=745) | positive (delta=0.1386, p=0.000524, focus n=745) | none (delta=0.1190, p=0.1, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 17 | Taiwan | EWT | IYT | 2.50 | positive (b=0.0838, ic=0.131, p=0.000707, n=745) | none (b=-0.1244, ic=-0.120, p=0.0636, n=745) | positive (delta=0.1306, p=0.00011, focus n=745) | none (delta=0.0050, p=0.946, focus n=745) | F positive->positive; P negative->none; agree=False |  |
| 18 | Taiwan | EWT | XLF | 2.50 | positive (b=0.1046, ic=0.145, p=0.00211, n=745) | none (b=-0.0655, ic=-0.056, p=0.238, n=745) | positive (delta=0.1862, p=1.39e-06, focus n=745) | none (delta=0.0850, p=0.185, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 19 | Taiwan | EWT | XLY | 2.50 | positive (b=0.1176, ic=0.172, p=2.66e-05, n=745) | none (b=-0.0410, ic=-0.037, p=0.434, n=745) | positive (delta=0.1908, p=2.86e-07, focus n=745) | none (delta=0.0933, p=0.157, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 20 | Taiwan | EWT | XLP | 2.50 | none (b=0.0199, ic=0.020, p=0.747, n=745) | negative (b=-0.2622, ic=-0.166, p=0.00654, n=745) | positive (delta=0.1473, p=0.0347, focus n=745) | none (delta=-0.0761, p=0.51, focus n=745) | F none->none; P negative->negative; agree=False |  |
| 21 | Taiwan | EWT | XRT | 2.50 | positive (b=0.0749, ic=0.151, p=0.000746, n=745) | none (b=-0.0170, ic=-0.021, p=0.651, n=745) | positive (delta=0.1049, p=0.000543, focus n=745) | none (delta=0.0710, p=0.176, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 22 | Japan | EWJ | TAN | 2.50 | positive (b=0.0435, ic=0.115, p=0.00653, n=751) | none (b=0.0321, ic=0.062, p=0.127, n=751) | negative (delta=-0.0536, p=0.0235, focus n=751) | positive (delta=0.0719, p=0.0147, focus n=751) | F none->positive; P none->positive; agree=False |  |
| 23 | Japan | EWJ | XLY | 2.50 | positive (b=0.1165, ic=0.170, p=0.00092, n=751) | none (b=0.0218, ic=0.023, p=0.596, n=751) | none (delta=-0.0276, p=0.535, focus n=751) | positive (delta=0.1195, p=0.0168, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 24 | ChinaHK | EWH | FTXG | 2.50 | none (b=-0.0351, ic=-0.037, p=0.32, n=762) | negative (b=-0.1529, ic=-0.134, p=0.00573, n=762) | none (delta=-0.0282, p=0.662, focus n=762) | negative (delta=-0.2137, p=0.0131, focus n=762) | F none->none; P negative->negative; agree=False |  |
| 25 | ChinaHK | ASHR | XLE | 2.50 | none (b=-0.0066, ic=-0.011, p=0.818, n=762) | negative (b=-0.1351, ic=-0.153, p=5.58e-05, n=762) | none (delta=-0.0027, p=0.944, focus n=762) | negative (delta=-0.1327, p=0.0182, focus n=762) | F none->none; P negative->negative; agree=False |  |
| 26 | Taiwan | EWT | SMH | 1.75 | positive (b=0.0686, ic=0.136, p=0.000828, n=745) | none (b=-0.0474, ic=-0.058, p=0.275, n=745) | positive (delta=0.1137, p=6.1e-06, focus n=745) | none (delta=0.0076, p=0.877, focus n=745) | F none->positive; P none->none; agree=False |  |
| 27 | Taiwan | EWT | CARZ | 1.75 | positive (b=0.0939, ic=0.126, p=0.00052, n=745) | none (b=-0.1075, ic=-0.089, p=0.0817, n=745) | none (delta=-0.0319, p=0.501, focus n=745) | none (delta=0.0108, p=0.893, focus n=745) | F positive->positive; P negative->none; agree=False |  |
| 28 | Taiwan | EWT | DRIV | 1.75 | positive (b=0.0955, ic=0.156, p=5.81e-05, n=745) | none (b=-0.0020, ic=-0.002, p=0.97, n=745) | negative (delta=-0.1479, p=0.00233, focus n=745) | none (delta=0.1721, p=0.071, focus n=745) | F none->positive; P none->none; agree=False |  |
| 29 | Taiwan | EWT | FTXG | 1.75 | none (b=0.0014, ic=0.002, p=0.971, n=745) | negative (b=-0.2044, ic=-0.162, p=0.00122, n=745) | none (delta=-0.1380, p=0.0857, focus n=745) | none (delta=-0.1375, p=0.273, focus n=745) | F none->none; P negative->negative; agree=False |  |
| 30 | Taiwan | EWT | IHI | 1.75 | none (b=0.0456, ic=0.062, p=0.178, n=745) | negative (b=-0.1592, ic=-0.135, p=0.00688, n=745) | positive (delta=0.1213, p=0.00668, focus n=745) | none (delta=0.0398, p=0.618, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 31 | Taiwan | EWT | ICLN | 1.75 | positive (b=0.0558, ic=0.101, p=0.035, n=745) | none (b=-0.0374, ic=-0.042, p=0.45, n=745) | positive (delta=0.0795, p=0.0105, focus n=745) | none (delta=-0.0074, p=0.915, focus n=745) | F none->positive; P none->none; agree=False |  |
| 32 | Taiwan | EWT | PICK | 1.75 | positive (b=0.1513, ic=0.212, p=6.08e-05, n=745) | none (b=-0.0442, ic=-0.038, p=0.536, n=745) | none (delta=0.0660, p=0.145, focus n=745) | none (delta=0.0594, p=0.46, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 33 | Taiwan | EWT | COPX | 1.75 | positive (b=0.1041, ic=0.190, p=1.56e-05, n=745) | none (b=-0.0538, ic=-0.061, p=0.289, n=745) | none (delta=0.0456, p=0.115, focus n=745) | none (delta=-0.0251, p=0.66, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 34 | Taiwan | EWT | XAR | 1.75 | positive (b=0.0980, ic=0.160, p=0.000716, n=745) | none (b=-0.0292, ic=-0.030, p=0.576, n=745) | none (delta=-0.0181, p=0.662, focus n=745) | none (delta=0.0862, p=0.184, focus n=745) | F positive->positive; P none->none; agree=False |  |
| 35 | Taiwan | EWT | KRE | 1.75 | positive (b=0.0575, ic=0.120, p=0.0124, n=745) | none (b=-0.0377, ic=-0.049, p=0.35, n=745) | positive (delta=0.0944, p=0.000487, focus n=745) | none (delta=0.0532, p=0.284, focus n=745) | F none->positive; P none->none; agree=False |  |
| 36 | Taiwan | EWT | KBE | 1.75 | positive (b=0.0709, ic=0.140, p=0.00868, n=745) | none (b=-0.0350, ic=-0.043, p=0.424, n=745) | positive (delta=0.1171, p=0.000192, focus n=745) | none (delta=0.0738, p=0.152, focus n=745) | F none->positive; P none->none; agree=False |  |
| 37 | Japan | EWJ | DRIV | 1.75 | positive (b=0.1129, ic=0.186, p=0.000763, n=751) | none (b=0.0235, ic=0.029, p=0.528, n=751) | none (delta=-0.1038, p=0.17, focus n=751) | none (delta=0.1281, p=0.102, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 38 | Japan | EWJ | XBI | 1.75 | positive (b=0.0473, ic=0.113, p=0.00707, n=751) | none (b=0.0028, ic=0.005, p=0.908, n=751) | none (delta=-0.0457, p=0.106, focus n=751) | positive (delta=0.0670, p=0.0332, focus n=751) | F none->positive; P none->none; agree=False |  |
| 39 | Japan | EWJ | OIH | 1.75 | positive (b=0.0430, ic=0.131, p=0.0123, n=751) | none (b=0.0002, ic=0.001, p=0.992, n=751) | none (delta=-0.0473, p=0.0869, focus n=751) | positive (delta=0.0620, p=0.0262, focus n=751) | F positive->none; P none->none; agree=False |  |
| 40 | Japan | EWJ | ICLN | 1.75 | positive (b=0.0629, ic=0.114, p=0.0173, n=751) | none (b=0.0180, ic=0.024, p=0.657, n=751) | negative (delta=-0.0788, p=0.0224, focus n=751) | none (delta=0.0431, p=0.428, focus n=751) | F none->positive; P none->positive; agree=False |  |
| 41 | Japan | EWJ | XME | 1.75 | positive (b=0.0480, ic=0.107, p=0.0163, n=751) | none (b=-0.0003, ic=-0.000, p=0.993, n=751) | negative (delta=-0.0555, p=0.0469, focus n=751) | none (delta=0.0665, p=0.0714, focus n=751) | F none->none; P none->none; agree=False |  |
| 42 | Japan | EWJ | XRT | 1.75 | positive (b=0.0887, ic=0.179, p=0.000216, n=751) | none (b=0.0250, ic=0.037, p=0.458, n=751) | none (delta=-0.0701, p=0.0722, focus n=751) | none (delta=0.0822, p=0.0731, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 43 | Japan | DXJ | SMH | 1.75 | positive (b=0.0725, ic=0.144, p=0.00629, n=751) | none (b=-0.0294, ic=-0.038, p=0.419, n=751) | negative (delta=-0.0835, p=0.0262, focus n=751) | none (delta=0.0199, p=0.676, focus n=751) | F none->positive; P none->none; agree=False |  |
| 44 | Japan | DXJ | SOXX | 1.75 | positive (b=0.0705, ic=0.144, p=0.0085, n=751) | none (b=-0.0411, ic=-0.055, p=0.304, n=751) | negative (delta=-0.0832, p=0.0257, focus n=751) | none (delta=0.0081, p=0.869, focus n=751) | F none->positive; P none->none; agree=False |  |
| 45 | Japan | DXJ | DRIV | 1.75 | positive (b=0.1129, ic=0.186, p=0.000763, n=751) | none (b=0.0033, ic=0.004, p=0.946, n=751) | none (delta=-0.1038, p=0.17, focus n=751) | none (delta=0.1454, p=0.17, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 46 | Japan | DXJ | IGV | 1.75 | none (b=0.0343, ic=0.063, p=0.195, n=751) | negative (b=-0.1224, ic=-0.147, p=0.014, n=751) | negative (delta=-0.1629, p=0.000194, focus n=751) | none (delta=-0.0556, p=0.37, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 47 | Japan | DXJ | IHI | 1.75 | none (b=0.0309, ic=0.043, p=0.466, n=751) | negative (b=-0.1306, ic=-0.118, p=0.0164, n=751) | negative (delta=-0.1256, p=0.03, focus n=751) | none (delta=-0.0198, p=0.78, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 48 | Japan | DXJ | XLE | 1.75 | positive (b=0.0658, ic=0.133, p=0.00825, n=751) | none (b=-0.0329, ic=-0.043, p=0.463, n=751) | negative (delta=-0.0914, p=0.0495, focus n=751) | none (delta=0.0147, p=0.802, focus n=751) | F positive->none; P none->none; agree=False |  |
| 49 | Japan | DXJ | OIH | 1.75 | positive (b=0.0430, ic=0.131, p=0.0123, n=751) | none (b=0.0117, ic=0.023, p=0.673, n=751) | negative (delta=-0.0785, p=0.0167, focus n=751) | none (delta=0.0427, p=0.254, focus n=751) | F positive->none; P none->none; agree=False |  |
| 50 | Japan | DXJ | TAN | 1.75 | positive (b=0.0435, ic=0.115, p=0.00653, n=751) | none (b=0.0084, ic=0.014, p=0.72, n=751) | negative (delta=-0.0536, p=0.0235, focus n=751) | none (delta=0.0352, p=0.257, focus n=751) | F none->positive; P none->positive; agree=False |  |
| 51 | Japan | DXJ | ICLN | 1.75 | positive (b=0.0629, ic=0.114, p=0.0173, n=751) | none (b=-0.0350, ic=-0.041, p=0.492, n=751) | negative (delta=-0.0788, p=0.0224, focus n=751) | none (delta=-0.0223, p=0.716, focus n=751) | F none->positive; P none->positive; agree=False |  |
| 52 | Japan | DXJ | XME | 1.75 | positive (b=0.0480, ic=0.107, p=0.0163, n=751) | none (b=0.0178, ic=0.026, p=0.641, n=751) | negative (delta=-0.0555, p=0.0469, focus n=751) | none (delta=0.0500, p=0.25, focus n=751) | F none->none; P none->none; agree=False |  |
| 53 | Japan | DXJ | XLY | 1.75 | positive (b=0.1165, ic=0.170, p=0.00092, n=751) | none (b=-0.0117, ic=-0.011, p=0.809, n=751) | none (delta=-0.0926, p=0.0653, focus n=751) | none (delta=0.0427, p=0.51, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 54 | Japan | DXJ | XRT | 1.75 | positive (b=0.0887, ic=0.179, p=0.000216, n=751) | none (b=0.0153, ic=0.020, p=0.695, n=751) | none (delta=-0.0701, p=0.0722, focus n=751) | none (delta=0.0570, p=0.269, focus n=751) | F positive->positive; P none->none; agree=False |  |
| 55 | ChinaHK | FXI | XLE | 1.75 | none (b=-0.0066, ic=-0.011, p=0.818, n=762) | negative (b=-0.0903, ic=-0.083, p=0.0192, n=762) | none (delta=0.0479, p=0.204, focus n=762) | positive (delta=0.1498, p=0.0139, focus n=762) | F none->none; P negative->none; agree=False |  |
| 56 | Korea | EWY | OIH | 1.50 | none (b=0.0306, ic=0.078, p=0.213, n=756) | none (b=0.0193, ic=0.029, p=0.509, n=756) | positive (delta=0.0673, p=0.0187, focus n=756) | positive (delta=0.0973, p=0.021, focus n=756) | F none->none; P none->none; agree=False |  |
| 57 | Korea | EWY | FTXG | 1.00 | none (b=-0.0168, ic=-0.018, p=0.805, n=756) | negative (b=-0.1910, ic=-0.125, p=0.0349, n=756) | none (delta=-0.0804, p=0.33, focus n=756) | none (delta=-0.1058, p=0.456, focus n=756) | F none->none; P none->none; agree=False |  |
| 58 | Korea | EWY | XLI | 1.00 | negative (b=-0.0900, ic=-0.095, p=0.0359, n=756) | none (b=-0.1145, ic=-0.072, p=0.191, n=756) | none (delta=0.0576, p=0.248, focus n=756) | none (delta=0.0684, p=0.496, focus n=756) | F none->none; P none->none; agree=False |  |
| 59 | Korea | FLKR | FTXG | 1.00 | none (b=-0.0168, ic=-0.018, p=0.805, n=756) | negative (b=-0.2034, ic=-0.138, p=0.0172, n=756) | none (delta=-0.0935, p=0.278, focus n=756) | none (delta=-0.0912, p=0.531, focus n=756) | F none->none; P negative->none; agree=False |  |
| 60 | Korea | FLKR | IHI | 1.00 | negative (b=-0.1168, ic=-0.134, p=0.0338, n=756) | none (b=-0.1163, ic=-0.082, p=0.144, n=756) | none (delta=-0.1166, p=0.0839, focus n=756) | none (delta=0.0190, p=0.869, focus n=756) | F negative->none; P none->none; agree=False |  |
| 61 | Korea | FLKR | XLI | 1.00 | negative (b=-0.0900, ic=-0.095, p=0.0359, n=756) | none (b=-0.0764, ic=-0.049, p=0.382, n=756) | none (delta=-0.0877, p=0.18, focus n=756) | none (delta=0.0170, p=0.89, focus n=756) | F none->none; P none->none; agree=False |  |
| 62 | Korea | KORU | FTXG | 1.00 | none (b=-0.0168, ic=-0.018, p=0.805, n=756) | negative (b=-0.5338, ic=-0.118, p=0.0348, n=756) | none (delta=-0.0804, p=0.33, focus n=756) | none (delta=-0.2895, p=0.47, focus n=756) | F none->none; P none->none; agree=False |  |
| 63 | Korea | KORU | IHI | 1.00 | negative (b=-0.1168, ic=-0.134, p=0.0338, n=756) | none (b=-0.4513, ic=-0.105, p=0.0652, n=756) | none (delta=-0.0806, p=0.192, focus n=756) | none (delta=0.0248, p=0.933, focus n=756) | F negative->none; P negative->none; agree=False |  |
| 64 | Korea | KORU | XLI | 1.00 | negative (b=-0.0900, ic=-0.095, p=0.0359, n=756) | none (b=-0.3080, ic=-0.065, p=0.225, n=756) | none (delta=-0.0599, p=0.282, focus n=756) | none (delta=-0.0440, p=0.888, focus n=756) | F none->none; P none->none; agree=False |  |
| 65 | Taiwan | EWT | REMX | 1.00 | positive (b=0.0510, ic=0.102, p=0.0273, n=745) | none (b=-0.0751, ic=-0.093, p=0.126, n=745) | none (delta=-0.0282, p=0.369, focus n=745) | none (delta=-0.0327, p=0.586, focus n=745) | F none->positive; P negative->none; agree=False |  |
| 66 | Japan | EWJ | SMH | 1.00 | positive (b=0.0725, ic=0.144, p=0.00629, n=751) | none (b=-0.0009, ic=-0.001, p=0.977, n=751) | none (delta=-0.0063, p=0.84, focus n=751) | none (delta=0.0595, p=0.0881, focus n=751) | F none->positive; P none->none; agree=False |  |
| 67 | Japan | EWJ | SOXX | 1.00 | positive (b=0.0705, ic=0.144, p=0.0085, n=751) | none (b=-0.0118, ic=-0.018, p=0.716, n=751) | none (delta=-0.0342, p=0.301, focus n=751) | none (delta=0.0545, p=0.142, focus n=751) | F none->positive; P none->none; agree=False |  |
| 68 | Japan | EWJ | CARZ | 1.00 | positive (b=0.1017, ic=0.139, p=0.00351, n=751) | none (b=-0.0309, ic=-0.031, p=0.568, n=751) | none (delta=-0.0357, p=0.582, focus n=751) | none (delta=0.0654, p=0.338, focus n=751) | F none->positive; P none->none; agree=False |  |
| 69 | Japan | EWJ | FTXG | 1.00 | none (b=0.0022, ic=0.003, p=0.946, n=751) | negative (b=-0.1477, ic=-0.149, p=0.00144, n=751) | none (delta=-0.0399, p=0.676, focus n=751) | none (delta=-0.0471, p=0.615, focus n=751) | F none->none; P negative->none; agree=False |  |
| 70 | Japan | EWJ | MOO | 1.00 | positive (b=0.0972, ic=0.106, p=0.0296, n=751) | none (b=-0.0626, ic=-0.050, p=0.314, n=751) | none (delta=-0.0651, p=0.237, focus n=751) | none (delta=0.0307, p=0.676, focus n=751) | F none->positive; P none->none; agree=False |  |
| 71 | Japan | EWJ | SKYY | 1.00 | positive (b=0.0564, ic=0.105, p=0.0318, n=751) | none (b=0.0110, ic=0.015, p=0.723, n=751) | none (delta=-0.0457, p=0.313, focus n=751) | none (delta=0.0812, p=0.0703, focus n=751) | F none->positive; P none->none; agree=False |  |
| 72 | Japan | EWJ | HACK | 1.00 | positive (b=0.0715, ic=0.112, p=0.0295, n=751) | none (b=0.0209, ic=0.024, p=0.583, n=751) | none (delta=-0.0387, p=0.507, focus n=751) | none (delta=0.0873, p=0.106, focus n=751) | F none->positive; P none->none; agree=False |  |
| 73 | Japan | EWJ | IBB | 1.00 | positive (b=0.0583, ic=0.095, p=0.049, n=751) | none (b=-0.0027, ic=-0.003, p=0.938, n=751) | none (delta=-0.0215, p=0.546, focus n=751) | none (delta=0.0692, p=0.0857, focus n=751) | F none->positive; P none->none; agree=False |  |
| 74 | Japan | EWJ | XLE | 1.00 | positive (b=0.0658, ic=0.133, p=0.00825, n=751) | none (b=-0.0310, ic=-0.046, p=0.355, n=751) | none (delta=-0.0406, p=0.295, focus n=751) | none (delta=0.0618, p=0.137, focus n=751) | F positive->none; P none->none; agree=False |  |
| 75 | Japan | EWJ | ITA | 1.00 | positive (b=0.0903, ic=0.149, p=0.0113, n=751) | none (b=0.0033, ic=0.004, p=0.953, n=751) | none (delta=-0.0969, p=0.0575, focus n=751) | none (delta=0.1057, p=0.109, focus n=751) | F none->positive; P none->none; agree=False |  |
| 76 | Japan | EWJ | XAR | 1.00 | positive (b=0.0808, ic=0.134, p=0.00381, n=751) | none (b=0.0299, ic=0.036, p=0.457, n=751) | none (delta=-0.0441, p=0.371, focus n=751) | none (delta=0.0832, p=0.114, focus n=751) | F none->positive; P none->none; agree=False |  |
| 77 | Japan | EWJ | IYT | 1.00 | positive (b=0.1038, ic=0.163, p=0.0296, n=751) | none (b=-0.0625, ic=-0.072, p=0.237, n=751) | none (delta=-0.0452, p=0.406, focus n=751) | none (delta=0.0118, p=0.842, focus n=751) | F none->positive; P none->none; agree=False |  |
| 78 | Japan | EWJ | XLP | 1.00 | none (b=0.0187, ic=0.019, p=0.77, n=751) | negative (b=-0.1253, ic=-0.096, p=0.0434, n=751) | none (delta=-0.0367, p=0.621, focus n=751) | none (delta=-0.0256, p=0.735, focus n=751) | F none->none; P none->none; agree=False |  |
| 79 | Japan | DXJ | CARZ | 1.00 | positive (b=0.1017, ic=0.139, p=0.00351, n=751) | none (b=-0.1118, ic=-0.099, p=0.13, n=751) | none (delta=-0.0357, p=0.582, focus n=751) | none (delta=0.0018, p=0.985, focus n=751) | F none->positive; P none->none; agree=False |  |
| 80 | Japan | DXJ | FTXG | 1.00 | none (b=0.0022, ic=0.003, p=0.946, n=751) | negative (b=-0.1838, ic=-0.164, p=0.00365, n=751) | none (delta=-0.0399, p=0.676, focus n=751) | none (delta=-0.0648, p=0.601, focus n=751) | F none->none; P negative->none; agree=False |  |
| 81 | Japan | DXJ | MOO | 1.00 | positive (b=0.0972, ic=0.106, p=0.0296, n=751) | none (b=-0.1065, ic=-0.076, p=0.148, n=751) | none (delta=-0.0651, p=0.237, focus n=751) | none (delta=-0.0479, p=0.557, focus n=751) | F none->positive; P none->none; agree=False |  |
| 82 | Japan | DXJ | SKYY | 1.00 | positive (b=0.0564, ic=0.105, p=0.0318, n=751) | none (b=-0.0363, ic=-0.044, p=0.31, n=751) | none (delta=-0.0457, p=0.313, focus n=751) | none (delta=0.0606, p=0.271, focus n=751) | F none->positive; P none->none; agree=False |  |
| 83 | Japan | DXJ | HACK | 1.00 | positive (b=0.0715, ic=0.112, p=0.0295, n=751) | none (b=-0.0364, ic=-0.037, p=0.401, n=751) | none (delta=-0.0387, p=0.507, focus n=751) | none (delta=0.0666, p=0.328, focus n=751) | F none->positive; P none->none; agree=False |  |
| 84 | Japan | DXJ | IBB | 1.00 | positive (b=0.0583, ic=0.095, p=0.049, n=751) | none (b=-0.0552, ic=-0.059, p=0.183, n=751) | none (delta=-0.0693, p=0.0981, focus n=751) | none (delta=0.0197, p=0.703, focus n=751) | F none->positive; P none->none; agree=False |  |
| 85 | Japan | DXJ | XBI | 1.00 | positive (b=0.0473, ic=0.113, p=0.00707, n=751) | none (b=-0.0189, ic=-0.029, p=0.483, n=751) | none (delta=-0.0453, p=0.111, focus n=751) | none (delta=0.0388, p=0.272, focus n=751) | F none->positive; P none->none; agree=False |  |
| 86 | Japan | DXJ | ITA | 1.00 | positive (b=0.0903, ic=0.149, p=0.0113, n=751) | none (b=-0.0236, ic=-0.025, p=0.747, n=751) | none (delta=-0.0954, p=0.0624, focus n=751) | none (delta=0.0223, p=0.789, focus n=751) | F none->positive; P none->none; agree=False |  |
| 87 | Japan | DXJ | XAR | 1.00 | positive (b=0.0808, ic=0.134, p=0.00381, n=751) | none (b=0.0161, ic=0.017, p=0.73, n=751) | none (delta=-0.0441, p=0.371, focus n=751) | none (delta=0.0942, p=0.156, focus n=751) | F none->positive; P none->none; agree=False |  |
| 88 | Japan | DXJ | IYT | 1.00 | positive (b=0.1038, ic=0.163, p=0.0296, n=751) | none (b=-0.1068, ic=-0.109, p=0.178, n=751) | none (delta=-0.0551, p=0.317, focus n=751) | none (delta=-0.0605, p=0.479, focus n=751) | F none->positive; P none->none; agree=False |  |
| 89 | Japan | DXJ | XLP | 1.00 | none (b=0.0187, ic=0.019, p=0.77, n=751) | negative (b=-0.1537, ic=-0.104, p=0.031, n=751) | none (delta=-0.0723, p=0.411, focus n=751) | none (delta=-0.0657, p=0.493, focus n=751) | F none->none; P negative->none; agree=False |  |
| 90 | ChinaHK | FXI | MOO | 1.00 | none (b=-0.0530, ic=-0.046, p=0.346, n=762) | negative (b=-0.1872, ic=-0.092, p=0.0233, n=762) | none (delta=-0.0300, p=0.64, focus n=762) | none (delta=-0.0024, p=0.982, focus n=762) | F none->none; P none->none; agree=False |  |
| 91 | ChinaHK | FXI | IHI | 1.00 | none (b=-0.0264, ic=-0.029, p=0.446, n=762) | negative (b=-0.1345, ic=-0.084, p=0.0464, n=762) | none (delta=0.0437, p=0.342, focus n=762) | none (delta=0.1121, p=0.255, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 92 | ChinaHK | FXI | IYT | 1.00 | none (b=-0.0598, ic=-0.073, p=0.228, n=762) | negative (b=-0.1800, ic=-0.127, p=0.0142, n=762) | none (delta=-0.0038, p=0.943, focus n=762) | none (delta=-0.0148, p=0.861, focus n=762) | F none->none; P negative->none; agree=False |  |
| 93 | ChinaHK | FXI | XLF | 1.00 | none (b=-0.0336, ic=-0.037, p=0.329, n=762) | negative (b=-0.1380, ic=-0.086, p=0.0109, n=762) | none (delta=0.0255, p=0.535, focus n=762) | none (delta=0.0766, p=0.274, focus n=762) | F none->none; P none->none; agree=False |  |
| 94 | ChinaHK | FXI | KRE | 1.00 | none (b=0.0025, ic=0.004, p=0.905, n=762) | negative (b=-0.0892, ic=-0.084, p=0.0297, n=762) | none (delta=0.0211, p=0.423, focus n=762) | none (delta=0.0350, p=0.536, focus n=762) | F none->none; P none->none; agree=False |  |
| 95 | ChinaHK | FXI | KBE | 1.00 | none (b=0.0011, ic=0.002, p=0.963, n=762) | negative (b=-0.0982, ic=-0.088, p=0.0248, n=762) | none (delta=0.0308, p=0.294, focus n=762) | none (delta=0.0530, p=0.35, focus n=762) | F none->none; P none->none; agree=False |  |
| 96 | ChinaHK | FXI | XLP | 1.00 | none (b=-0.0784, ic=-0.064, p=0.195, n=762) | negative (b=-0.2065, ic=-0.097, p=0.0338, n=762) | none (delta=0.0164, p=0.828, focus n=762) | none (delta=0.0482, p=0.733, focus n=762) | F none->none; P negative->none; agree=False |  |
| 97 | ChinaHK | EWH | PBJ | 1.00 | none (b=-0.0739, ic=-0.062, p=0.201, n=762) | negative (b=-0.1371, ic=-0.095, p=0.0346, n=762) | none (delta=-0.0715, p=0.306, focus n=762) | none (delta=-0.0681, p=0.455, focus n=762) | F none->none; P none->none; agree=False |  |
| 98 | ChinaHK | EWH | IHI | 1.00 | none (b=-0.0264, ic=-0.029, p=0.446, n=762) | negative (b=-0.1053, ic=-0.094, p=0.0493, n=762) | none (delta=0.0437, p=0.342, focus n=762) | none (delta=0.0380, p=0.61, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 99 | ChinaHK | EWH | XLP | 1.00 | none (b=-0.0784, ic=-0.064, p=0.195, n=762) | negative (b=-0.1568, ic=-0.105, p=0.0301, n=762) | none (delta=-0.0149, p=0.826, focus n=762) | none (delta=-0.0414, p=0.638, focus n=762) | F none->none; P negative->none; agree=False |  |
| 100 | ChinaHK | ASHR | PBJ | 1.00 | none (b=-0.0739, ic=-0.062, p=0.201, n=762) | negative (b=-0.1668, ic=-0.099, p=0.0255, n=762) | none (delta=-0.0217, p=0.751, focus n=762) | none (delta=-0.0260, p=0.794, focus n=762) | F none->none; P none->none; agree=False |  |
| 101 | ChinaHK | ASHR | FTXG | 1.00 | none (b=-0.0351, ic=-0.037, p=0.32, n=762) | negative (b=-0.1437, ic=-0.107, p=0.017, n=762) | none (delta=-0.0282, p=0.662, focus n=762) | none (delta=-0.1127, p=0.2, focus n=762) | F none->none; P none->negative; agree=False |  |
| 102 | ChinaHK | ASHR | MOO | 1.00 | none (b=-0.0530, ic=-0.046, p=0.346, n=762) | negative (b=-0.1835, ic=-0.111, p=0.00985, n=762) | none (delta=-0.0323, p=0.642, focus n=762) | none (delta=-0.0365, p=0.723, focus n=762) | F none->none; P negative->none; agree=False |  |
| 103 | ChinaHK | ASHR | OIH | 1.00 | none (b=-0.0022, ic=-0.005, p=0.898, n=762) | negative (b=-0.0626, ic=-0.106, p=0.00619, n=762) | none (delta=0.0087, p=0.728, focus n=762) | none (delta=-0.0655, p=0.0814, focus n=762) | F none->none; P negative->none; agree=False |  |
| 104 | ChinaHK | ASHR | PICK | 1.00 | none (b=0.0112, ic=0.012, p=0.78, n=762) | negative (b=-0.1447, ic=-0.113, p=0.0148, n=762) | none (delta=0.0346, p=0.455, focus n=762) | none (delta=-0.0852, p=0.242, focus n=762) | F none->none; P negative->none; agree=False |  |
| 105 | ChinaHK | ASHR | COPX | 1.00 | none (b=-0.0426, ic=-0.061, p=0.147, n=762) | negative (b=-0.1325, ic=-0.134, p=0.00801, n=762) | none (delta=-0.0463, p=0.176, focus n=762) | none (delta=-0.1129, p=0.0501, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 106 | ChinaHK | ASHR | XLI | 1.00 | none (b=-0.0483, ic=-0.048, p=0.219, n=762) | negative (b=-0.1531, ic=-0.107, p=0.0118, n=762) | none (delta=0.0079, p=0.875, focus n=762) | none (delta=-0.0420, p=0.616, focus n=762) | F none->none; P negative->none; agree=False |  |
| 107 | ChinaHK | ASHR | ITA | 1.00 | none (b=-0.0544, ic=-0.070, p=0.219, n=762) | negative (b=-0.1127, ic=-0.102, p=0.0476, n=762) | none (delta=-0.0278, p=0.59, focus n=762) | none (delta=-0.0818, p=0.257, focus n=762) | F none->none; P none->none; agree=False |  |
| 108 | ChinaHK | ASHR | IYT | 1.00 | none (b=-0.0598, ic=-0.073, p=0.228, n=762) | negative (b=-0.1791, ic=-0.155, p=0.00434, n=762) | none (delta=0.0139, p=0.802, focus n=762) | none (delta=-0.0820, p=0.295, focus n=762) | F none->none; P negative->none; agree=False |  |
| 109 | ChinaHK | ASHR | XLF | 1.00 | none (b=-0.0336, ic=-0.037, p=0.329, n=762) | negative (b=-0.1493, ic=-0.115, p=0.00287, n=762) | none (delta=0.0169, p=0.724, focus n=762) | none (delta=-0.0892, p=0.219, focus n=762) | F none->none; P negative->none; agree=False |  |
| 110 | ChinaHK | ASHR | KRE | 1.00 | none (b=0.0025, ic=0.004, p=0.905, n=762) | negative (b=-0.0982, ic=-0.114, p=0.00963, n=762) | none (delta=0.0019, p=0.946, focus n=762) | none (delta=-0.0836, p=0.0868, focus n=762) | F none->none; P negative->none; agree=False |  |
| 111 | ChinaHK | ASHR | KBE | 1.00 | none (b=0.0011, ic=0.002, p=0.963, n=762) | negative (b=-0.1138, ic=-0.125, p=0.00505, n=762) | none (delta=0.0073, p=0.822, focus n=762) | none (delta=-0.0898, p=0.0912, focus n=762) | F none->none; P negative->none; agree=False |  |
| 112 | ChinaHK | ASHR | XLP | 1.00 | none (b=-0.0784, ic=-0.064, p=0.195, n=762) | negative (b=-0.1539, ic=-0.089, p=0.0399, n=762) | none (delta=-0.0030, p=0.968, focus n=762) | none (delta=0.0219, p=0.838, focus n=762) | F none->none; P none->none; agree=False |  |
| 113 | Korea | EWY | XLE | 0.75 | none (b=0.0287, ic=0.049, p=0.541, n=756) | none (b=-0.0337, ic=-0.034, p=0.503, n=756) | positive (delta=0.1160, p=0.0275, focus n=756) | none (delta=0.1230, p=0.0617, focus n=756) | F none->none; P none->none; agree=False |  |
| 114 | Korea | EWY | XLY | 0.75 | none (b=-0.0458, ic=-0.056, p=0.196, n=756) | none (b=-0.0174, ic=-0.013, p=0.786, n=756) | positive (delta=0.0953, p=0.0328, focus n=756) | none (delta=0.1051, p=0.193, focus n=756) | F none->none; P none->none; agree=False |  |
| 115 | Taiwan | EWT | PBJ | 0.75 | none (b=0.0818, ic=0.088, p=0.11, n=745) | none (b=-0.1704, ic=-0.113, p=0.0604, n=745) | positive (delta=0.1373, p=0.03, focus n=745) | none (delta=-0.0669, p=0.54, focus n=745) | F none->positive; P none->none; agree=False |  |
| 116 | Taiwan | EWT | IBB | 0.75 | none (b=0.0418, ic=0.067, p=0.123, n=745) | none (b=-0.0734, ic=-0.073, p=0.133, n=745) | positive (delta=0.1022, p=0.000872, focus n=745) | none (delta=0.0253, p=0.654, focus n=745) | F none->positive; P none->none; agree=False |  |
| 117 | Taiwan | EWT | XBI | 0.75 | none (b=0.0356, ic=0.085, p=0.0593, n=745) | none (b=-0.0276, ic=-0.041, p=0.333, n=745) | positive (delta=0.0535, p=0.0243, focus n=745) | none (delta=0.0720, p=0.0593, focus n=745) | F none->positive; P none->none; agree=False |  |
| 118 | Japan | EWJ | IGV | 0.75 | none (b=0.0343, ic=0.063, p=0.195, n=751) | none (b=-0.0484, ic=-0.066, p=0.229, n=751) | negative (delta=-0.0943, p=0.0111, focus n=751) | none (delta=0.0486, p=0.3, focus n=751) | F none->positive; P negative->none; agree=False |  |
| 119 | Japan | EWJ | IHI | 0.75 | none (b=0.0309, ic=0.043, p=0.466, n=751) | none (b=-0.0572, ic=-0.058, p=0.251, n=751) | negative (delta=-0.1273, p=0.0275, focus n=751) | none (delta=0.0644, p=0.331, focus n=751) | F none->positive; P none->none; agree=False |  |
| 120 | Japan | EWJ | KRE | 0.75 | none (b=0.0252, ic=0.052, p=0.328, n=751) | none (b=-0.0137, ic=-0.021, p=0.704, n=751) | negative (delta=-0.0893, p=0.0112, focus n=751) | none (delta=0.0384, p=0.372, focus n=751) | F none->none; P none->none; agree=False |  |
| 121 | Japan | DXJ | XLI | 0.75 | none (b=0.0780, ic=0.099, p=0.0768, n=751) | none (b=-0.0431, ic=-0.036, p=0.507, n=751) | negative (delta=-0.1235, p=0.0388, focus n=751) | none (delta=0.0147, p=0.852, focus n=751) | F none->positive; P none->none; agree=False |  |
| 122 | Japan | DXJ | KRE | 0.75 | none (b=0.0252, ic=0.052, p=0.328, n=751) | none (b=-0.0223, ic=-0.030, p=0.642, n=751) | negative (delta=-0.0893, p=0.0112, focus n=751) | none (delta=0.0074, p=0.893, focus n=751) | F none->none; P none->none; agree=False |  |
| 123 | ChinaHK | FXI | DRIV | 0.75 | none (b=-0.0337, ic=-0.043, p=0.46, n=762) | none (b=-0.0124, ic=-0.009, p=0.843, n=762) | none (delta=0.0292, p=0.615, focus n=762) | positive (delta=0.1754, p=0.0354, focus n=762) | F none->none; P none->none; agree=False |  |
| 124 | ChinaHK | FXI | IBB | 0.75 | none (b=-0.0098, ic=-0.013, p=0.766, n=762) | none (b=-0.0327, ic=-0.024, p=0.525, n=762) | none (delta=0.0306, p=0.413, focus n=762) | positive (delta=0.1464, p=0.0241, focus n=762) | F none->none; P none->none; agree=False |  |
| 125 | ChinaHK | FXI | XBI | 0.75 | none (b=-0.0054, ic=-0.010, p=0.784, n=762) | none (b=-0.0116, ic=-0.013, p=0.717, n=762) | none (delta=0.0267, p=0.269, focus n=762) | positive (delta=0.1212, p=0.006, focus n=762) | F none->none; P none->none; agree=False |  |
| 126 | ChinaHK | FXI | OIH | 0.75 | none (b=-0.0022, ic=-0.005, p=0.898, n=762) | none (b=-0.0294, ic=-0.040, p=0.232, n=762) | none (delta=0.0316, p=0.185, focus n=762) | positive (delta=0.1317, p=0.0016, focus n=762) | F none->none; P none->none; agree=False |  |
| 127 | ChinaHK | FXI | TAN | 0.75 | none (b=-0.0220, ic=-0.045, p=0.285, n=762) | none (b=0.0136, ic=0.016, p=0.707, n=762) | none (delta=0.0019, p=0.941, focus n=762) | positive (delta=0.1140, p=0.02, focus n=762) | F none->none; P none->none; agree=False |  |
| 128 | ChinaHK | FXI | XME | 0.75 | none (b=0.0076, ic=0.013, p=0.749, n=762) | none (b=-0.0089, ic=-0.009, p=0.849, n=762) | none (delta=0.0314, p=0.284, focus n=762) | positive (delta=0.1299, p=0.0262, focus n=762) | F none->none; P none->none; agree=False |  |
| 129 | ChinaHK | EWH | XLE | 0.75 | none (b=-0.0066, ic=-0.011, p=0.818, n=762) | none (b=-0.0341, ic=-0.045, p=0.345, n=762) | none (delta=0.0379, p=0.278, focus n=762) | positive (delta=0.1016, p=0.0293, focus n=762) | F none->none; P none->none; agree=False |  |
| 130 | ChinaHK | EWH | OIH | 0.75 | none (b=-0.0022, ic=-0.005, p=0.898, n=762) | none (b=0.0004, ic=0.001, p=0.987, n=762) | none (delta=0.0228, p=0.302, focus n=762) | positive (delta=0.0939, p=0.00206, focus n=762) | F none->none; P none->none; agree=False |  |
| 131 | ChinaHK | EWH | XME | 0.75 | none (b=0.0076, ic=0.013, p=0.749, n=762) | none (b=0.0225, ic=0.033, p=0.456, n=762) | none (delta=0.0314, p=0.284, focus n=762) | positive (delta=0.1190, p=0.00295, focus n=762) | F none->none; P none->none; agree=False |  |
| 132 | India | EPI | SMH | 0.75 | none (b=-0.0141, ic=-0.023, p=0.675, n=754) | none (b=-0.0934, ic=-0.104, p=0.0832, n=754) | negative (delta=-0.1332, p=0.000976, focus n=754) | none (delta=-0.0394, p=0.546, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 133 | India | EPI | SOXX | 0.75 | none (b=-0.0104, ic=-0.017, p=0.751, n=754) | none (b=-0.1011, ic=-0.116, p=0.0672, n=754) | negative (delta=-0.1167, p=0.00294, focus n=754) | none (delta=-0.0322, p=0.611, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 134 | India | EPI | PBJ | 0.75 | none (b=-0.1508, ic=-0.130, p=0.14, n=754) | none (b=-0.1994, ic=-0.118, p=0.09, n=754) | negative (delta=-0.3358, p=0.00242, focus n=754) | none (delta=-0.1069, p=0.442, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 135 | India | EPI | MOO | 0.75 | none (b=-0.0102, ic=-0.009, p=0.9, n=754) | none (b=-0.1393, ic=-0.084, p=0.179, n=754) | negative (delta=-0.1832, p=0.0389, focus n=754) | none (delta=-0.0284, p=0.81, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 136 | India | EPI | IGV | 0.75 | none (b=-0.0052, ic=-0.008, p=0.87, n=754) | none (b=-0.1220, ic=-0.126, p=0.0737, n=754) | negative (delta=-0.1001, p=0.0145, focus n=754) | none (delta=0.0190, p=0.811, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 137 | India | EPI | IBB | 0.75 | none (b=-0.0292, ic=-0.039, p=0.486, n=754) | none (b=-0.0976, ic=-0.089, p=0.125, n=754) | negative (delta=-0.1230, p=0.00958, focus n=754) | none (delta=0.0107, p=0.882, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 138 | India | EPI | IHI | 0.75 | none (b=-0.0040, ic=-0.005, p=0.942, n=754) | none (b=-0.1339, ic=-0.103, p=0.0754, n=754) | negative (delta=-0.1665, p=0.0163, focus n=754) | none (delta=-0.0109, p=0.911, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 139 | India | EPI | XLE | 0.75 | none (b=0.0144, ic=0.024, p=0.722, n=754) | none (b=-0.0221, ic=-0.025, p=0.643, n=754) | none (delta=-0.0491, p=0.328, focus n=754) | positive (delta=0.1907, p=0.00213, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 140 | India | EPI | OIH | 0.75 | none (b=0.0239, ic=0.059, p=0.305, n=754) | none (b=0.0140, ic=0.023, p=0.628, n=754) | none (delta=-0.0286, p=0.341, focus n=754) | positive (delta=0.1507, p=0.000313, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 141 | India | EPI | XRT | 0.75 | none (b=0.0250, ic=0.041, p=0.49, n=754) | none (b=-0.0159, ic=-0.018, p=0.751, n=754) | negative (delta=-0.1470, p=0.00117, focus n=754) | none (delta=0.0393, p=0.538, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 142 | Korea | EWY | SMH | 0.00 | none (b=-0.0392, ic=-0.065, p=0.176, n=756) | none (b=-0.0463, ic=-0.046, p=0.395, n=756) | none (delta=0.0300, p=0.353, focus n=756) | none (delta=-0.0233, p=0.703, focus n=756) | F none->none; P none->none; agree=False |  |
| 143 | Korea | EWY | SOXX | 0.00 | none (b=-0.0319, ic=-0.055, p=0.295, n=756) | none (b=-0.0474, ic=-0.048, p=0.406, n=756) | none (delta=0.0427, p=0.213, focus n=756) | none (delta=0.0090, p=0.888, focus n=756) | F none->none; P none->none; agree=False |  |
| 144 | Korea | EWY | CARZ | 0.00 | none (b=-0.0544, ic=-0.061, p=0.202, n=756) | none (b=-0.1043, ic=-0.070, p=0.225, n=756) | none (delta=-0.0307, p=0.569, focus n=756) | none (delta=0.0503, p=0.614, focus n=756) | F none->none; P negative->none; agree=False |  |
| 145 | Korea | EWY | DRIV | 0.00 | none (b=-0.0298, ic=-0.041, p=0.361, n=756) | none (b=0.0125, ic=0.010, p=0.846, n=756) | none (delta=-0.0490, p=0.352, focus n=756) | none (delta=0.1879, p=0.0662, focus n=756) | F none->none; P none->none; agree=False |  |
| 146 | Korea | EWY | PBJ | 0.00 | none (b=-0.0412, ic=-0.037, p=0.549, n=756) | none (b=-0.1758, ic=-0.093, p=0.0867, n=756) | none (delta=0.0651, p=0.406, focus n=756) | none (delta=-0.1019, p=0.465, focus n=756) | F none->none; P none->none; agree=False |  |
| 147 | Korea | EWY | MOO | 0.00 | none (b=-0.0394, ic=-0.036, p=0.471, n=756) | none (b=-0.1363, ic=-0.074, p=0.122, n=756) | none (delta=0.0224, p=0.722, focus n=756) | none (delta=-0.0196, p=0.86, focus n=756) | F none->none; P none->none; agree=False |  |
| 148 | Korea | EWY | IGV | 0.00 | none (b=-0.0578, ic=-0.090, p=0.0823, n=756) | none (b=-0.1058, ic=-0.097, p=0.116, n=756) | none (delta=0.0590, p=0.136, focus n=756) | none (delta=-0.0128, p=0.869, focus n=756) | F none->none; P negative->none; agree=False |  |
| 149 | Korea | EWY | SKYY | 0.00 | none (b=-0.0708, ic=-0.111, p=0.0695, n=756) | none (b=-0.0436, ic=-0.041, p=0.419, n=756) | none (delta=-0.0366, p=0.44, focus n=756) | none (delta=0.0368, p=0.599, focus n=756) | F none->none; P negative->none; agree=False |  |
| 150 | Korea | EWY | HACK | 0.00 | none (b=-0.0561, ic=-0.073, p=0.185, n=756) | none (b=-0.0357, ic=-0.028, p=0.618, n=756) | none (delta=-0.0236, p=0.659, focus n=756) | none (delta=0.0732, p=0.399, focus n=756) | F none->none; P none->none; agree=False |  |
| 151 | Korea | EWY | IBB | 0.00 | none (b=-0.0633, ic=-0.086, p=0.103, n=756) | none (b=-0.0839, ic=-0.068, p=0.163, n=756) | none (delta=0.0289, p=0.487, focus n=756) | none (delta=-0.0008, p=0.99, focus n=756) | F none->none; P negative->none; agree=False |  |
| 152 | Korea | EWY | XBI | 0.00 | none (b=-0.0302, ic=-0.061, p=0.148, n=756) | none (b=-0.0386, ic=-0.046, p=0.276, n=756) | none (delta=0.0208, p=0.418, focus n=756) | none (delta=0.0473, p=0.314, focus n=756) | F none->none; P none->none; agree=False |  |
| 153 | Korea | EWY | TAN | 0.00 | none (b=-0.0145, ic=-0.032, p=0.412, n=756) | none (b=0.0012, ic=0.001, p=0.971, n=756) | none (delta=0.0157, p=0.493, focus n=756) | none (delta=0.0691, p=0.14, focus n=756) | F none->none; P none->positive; agree=False |  |
| 154 | Korea | EWY | ICLN | 0.00 | none (b=-0.0261, ic=-0.039, p=0.451, n=756) | none (b=-0.0369, ic=-0.033, p=0.555, n=756) | none (delta=-0.0207, p=0.688, focus n=756) | none (delta=-0.0000, p=1, focus n=756) | F none->none; P none->positive; agree=False |  |
| 155 | Korea | EWY | XME | 0.00 | none (b=0.0272, ic=0.051, p=0.499, n=756) | none (b=-0.0189, ic=-0.021, p=0.637, n=756) | none (delta=0.0714, p=0.101, focus n=756) | none (delta=0.0674, p=0.214, focus n=756) | F none->none; P none->none; agree=False |  |
| 156 | Korea | EWY | PICK | 0.00 | none (b=0.0423, ic=0.050, p=0.474, n=756) | none (b=-0.0510, ic=-0.035, p=0.526, n=756) | none (delta=0.0524, p=0.398, focus n=756) | none (delta=0.0285, p=0.75, focus n=756) | F none->none; P none->none; agree=False |  |
| 157 | Korea | EWY | COPX | 0.00 | none (b=-0.0131, ic=-0.020, p=0.74, n=756) | none (b=-0.1146, ic=-0.104, p=0.109, n=756) | none (delta=-0.0000, p=0.999, focus n=756) | none (delta=-0.0965, p=0.213, focus n=756) | F none->none; P none->none; agree=False |  |
| 158 | Korea | EWY | REMX | 0.00 | none (b=-0.0607, ic=-0.102, p=0.153, n=756) | none (b=-0.0997, ic=-0.099, p=0.131, n=756) | none (delta=-0.0488, p=0.294, focus n=756) | none (delta=-0.0484, p=0.528, focus n=756) | F none->none; P none->none; agree=False |  |
| 159 | Korea | EWY | ITA | 0.00 | none (b=-0.0345, ic=-0.047, p=0.351, n=756) | none (b=-0.0638, ic=-0.052, p=0.421, n=756) | none (delta=0.0870, p=0.0754, focus n=756) | none (delta=0.1149, p=0.243, focus n=756) | F none->none; P none->none; agree=False |  |
| 160 | Korea | EWY | XAR | 0.00 | none (b=-0.0327, ic=-0.045, p=0.327, n=756) | none (b=-0.0259, ic=-0.021, p=0.678, n=756) | none (delta=-0.0198, p=0.637, focus n=756) | none (delta=0.0890, p=0.241, focus n=756) | F none->none; P none->none; agree=False |  |
| 161 | Korea | EWY | IYT | 0.00 | none (b=-0.0738, ic=-0.096, p=0.0831, n=756) | none (b=-0.1499, ic=-0.116, p=0.118, n=756) | none (delta=0.0136, p=0.777, focus n=756) | none (delta=-0.0465, p=0.656, focus n=756) | F none->none; P none->none; agree=False |  |
| 162 | Korea | EWY | XLF | 0.00 | none (b=-0.0299, ic=-0.035, p=0.51, n=756) | none (b=-0.0674, ic=-0.046, p=0.328, n=756) | none (delta=0.0819, p=0.1, focus n=756) | none (delta=0.0761, p=0.337, focus n=756) | F none->none; P none->none; agree=False |  |
| 163 | Korea | EWY | KRE | 0.00 | none (b=-0.0265, ic=-0.046, p=0.413, n=756) | none (b=-0.0634, ic=-0.066, p=0.227, n=756) | none (delta=0.0371, p=0.309, focus n=756) | none (delta=0.0285, p=0.649, focus n=756) | F none->none; P none->none; agree=False |  |
| 164 | Korea | EWY | KBE | 0.00 | none (b=-0.0167, ic=-0.028, p=0.676, n=756) | none (b=-0.0620, ic=-0.061, p=0.273, n=756) | none (delta=0.0640, p=0.141, focus n=756) | none (delta=0.0495, p=0.452, focus n=756) | F none->none; P none->none; agree=False |  |
| 165 | Korea | EWY | XRT | 0.00 | none (b=-0.0213, ic=-0.036, p=0.472, n=756) | none (b=-0.0202, ic=-0.020, p=0.671, n=756) | none (delta=0.0317, p=0.406, focus n=756) | none (delta=0.0327, p=0.632, focus n=756) | F none->none; P none->none; agree=False |  |
| 166 | Korea | FLKR | SMH | 0.00 | none (b=-0.0392, ic=-0.065, p=0.176, n=756) | none (b=-0.0273, ic=-0.028, p=0.589, n=756) | none (delta=-0.0234, p=0.562, focus n=756) | none (delta=0.0830, p=0.231, focus n=756) | F none->none; P none->none; agree=False |  |
| 167 | Korea | FLKR | SOXX | 0.00 | none (b=-0.0319, ic=-0.055, p=0.295, n=756) | none (b=-0.0270, ic=-0.028, p=0.59, n=756) | none (delta=-0.0251, p=0.538, focus n=756) | none (delta=0.0765, p=0.266, focus n=756) | F none->none; P none->none; agree=False |  |
| 168 | Korea | FLKR | CARZ | 0.00 | none (b=-0.0544, ic=-0.061, p=0.202, n=756) | none (b=-0.0635, ic=-0.044, p=0.373, n=756) | none (delta=-0.0390, p=0.558, focus n=756) | none (delta=0.1311, p=0.177, focus n=756) | F none->none; P none->none; agree=False |  |
| 169 | Korea | FLKR | DRIV | 0.00 | none (b=-0.0298, ic=-0.041, p=0.361, n=756) | none (b=0.0069, ic=0.006, p=0.91, n=756) | none (delta=-0.0490, p=0.352, focus n=756) | none (delta=0.1456, p=0.145, focus n=756) | F none->none; P none->none; agree=False |  |
| 170 | Korea | FLKR | PBJ | 0.00 | none (b=-0.0412, ic=-0.037, p=0.549, n=756) | none (b=-0.1895, ic=-0.104, p=0.0818, n=756) | none (delta=-0.0757, p=0.395, focus n=756) | none (delta=-0.0782, p=0.615, focus n=756) | F none->none; P none->none; agree=False |  |
| 171 | Korea | FLKR | MOO | 0.00 | none (b=-0.0394, ic=-0.036, p=0.471, n=756) | none (b=-0.1101, ic=-0.062, p=0.191, n=756) | none (delta=-0.1219, p=0.0928, focus n=756) | none (delta=-0.0274, p=0.842, focus n=756) | F none->none; P none->none; agree=False |  |
| 172 | Korea | FLKR | IGV | 0.00 | none (b=-0.0578, ic=-0.090, p=0.0823, n=756) | none (b=-0.0718, ic=-0.068, p=0.184, n=756) | none (delta=-0.0301, p=0.579, focus n=756) | none (delta=0.0201, p=0.802, focus n=756) | F none->none; P negative->none; agree=False |  |
| 173 | Korea | FLKR | SKYY | 0.00 | none (b=-0.0708, ic=-0.111, p=0.0695, n=756) | none (b=-0.0242, ic=-0.023, p=0.637, n=756) | none (delta=-0.0542, p=0.332, focus n=756) | none (delta=0.0738, p=0.362, focus n=756) | F none->none; P none->none; agree=False |  |
| 174 | Korea | FLKR | HACK | 0.00 | none (b=-0.0561, ic=-0.073, p=0.185, n=756) | none (b=-0.0231, ic=-0.019, p=0.74, n=756) | none (delta=-0.0384, p=0.539, focus n=756) | none (delta=0.0592, p=0.541, focus n=756) | F none->none; P none->none; agree=False |  |
| 175 | Korea | FLKR | IBB | 0.00 | none (b=-0.0633, ic=-0.086, p=0.103, n=756) | none (b=-0.0629, ic=-0.053, p=0.271, n=756) | none (delta=-0.0672, p=0.188, focus n=756) | none (delta=0.0463, p=0.598, focus n=756) | F none->none; P none->none; agree=False |  |
| 176 | Korea | FLKR | XBI | 0.00 | none (b=-0.0302, ic=-0.061, p=0.148, n=756) | none (b=-0.0250, ic=-0.031, p=0.451, n=756) | none (delta=-0.0378, p=0.252, focus n=756) | none (delta=0.0482, p=0.411, focus n=756) | F none->none; P none->none; agree=False |  |
| 177 | Korea | FLKR | XLE | 0.00 | none (b=0.0287, ic=0.049, p=0.541, n=756) | none (b=-0.0338, ic=-0.035, p=0.467, n=756) | none (delta=0.0075, p=0.899, focus n=756) | none (delta=0.0544, p=0.533, focus n=756) | F none->none; P none->none; agree=False |  |
| 178 | Korea | FLKR | OIH | 0.00 | none (b=0.0306, ic=0.078, p=0.213, n=756) | none (b=0.0180, ic=0.028, p=0.513, n=756) | none (delta=0.0102, p=0.766, focus n=756) | none (delta=0.0485, p=0.425, focus n=756) | F none->none; P none->none; agree=False |  |
| 179 | Korea | FLKR | TAN | 0.00 | none (b=-0.0145, ic=-0.032, p=0.412, n=756) | none (b=0.0087, ic=0.012, p=0.782, n=756) | none (delta=-0.0400, p=0.158, focus n=756) | none (delta=0.0902, p=0.119, focus n=756) | F none->none; P none->positive; agree=False |  |
| 180 | Korea | FLKR | ICLN | 0.00 | none (b=-0.0261, ic=-0.039, p=0.451, n=756) | none (b=-0.0178, ic=-0.016, p=0.759, n=756) | none (delta=-0.0799, p=0.127, focus n=756) | none (delta=0.1007, p=0.284, focus n=756) | F none->none; P none->positive; agree=False |  |
| 181 | Korea | FLKR | XME | 0.00 | none (b=0.0272, ic=0.051, p=0.499, n=756) | none (b=-0.0351, ic=-0.040, p=0.378, n=756) | none (delta=0.0317, p=0.531, focus n=756) | none (delta=0.0656, p=0.35, focus n=756) | F none->none; P none->none; agree=False |  |
| 182 | Korea | FLKR | PICK | 0.00 | none (b=0.0423, ic=0.050, p=0.474, n=756) | none (b=-0.0441, ic=-0.032, p=0.586, n=756) | none (delta=0.0376, p=0.604, focus n=756) | none (delta=0.0672, p=0.571, focus n=756) | F none->none; P none->none; agree=False |  |
| 183 | Korea | FLKR | COPX | 0.00 | none (b=-0.0131, ic=-0.020, p=0.74, n=756) | none (b=-0.0785, ic=-0.074, p=0.197, n=756) | none (delta=-0.0287, p=0.56, focus n=756) | none (delta=-0.0064, p=0.943, focus n=756) | F none->none; P none->none; agree=False |  |
| 184 | Korea | FLKR | REMX | 0.00 | none (b=-0.0607, ic=-0.102, p=0.153, n=756) | none (b=-0.0636, ic=-0.065, p=0.246, n=756) | none (delta=-0.0706, p=0.183, focus n=756) | none (delta=0.0291, p=0.726, focus n=756) | F none->none; P none->none; agree=False |  |
| 185 | Korea | FLKR | ITA | 0.00 | none (b=-0.0345, ic=-0.047, p=0.351, n=756) | none (b=-0.0306, ic=-0.026, p=0.664, n=756) | none (delta=-0.0424, p=0.446, focus n=756) | none (delta=0.0413, p=0.681, focus n=756) | F none->none; P none->none; agree=False |  |
| 186 | Korea | FLKR | XAR | 0.00 | none (b=-0.0327, ic=-0.045, p=0.327, n=756) | none (b=-0.0083, ic=-0.007, p=0.892, n=756) | none (delta=-0.0523, p=0.281, focus n=756) | none (delta=0.0559, p=0.523, focus n=756) | F none->none; P none->none; agree=False |  |
| 187 | Korea | FLKR | IYT | 0.00 | none (b=-0.0738, ic=-0.096, p=0.0831, n=756) | none (b=-0.1094, ic=-0.088, p=0.184, n=756) | none (delta=-0.0639, p=0.297, focus n=756) | none (delta=-0.0638, p=0.563, focus n=756) | F none->none; P none->none; agree=False |  |
| 188 | Korea | FLKR | XLF | 0.00 | none (b=-0.0299, ic=-0.035, p=0.51, n=756) | none (b=-0.0698, ic=-0.050, p=0.323, n=756) | none (delta=-0.0161, p=0.825, focus n=756) | none (delta=0.0150, p=0.899, focus n=756) | F none->none; P none->none; agree=False |  |
| 189 | Korea | FLKR | KRE | 0.00 | none (b=-0.0265, ic=-0.046, p=0.413, n=756) | none (b=-0.0623, ic=-0.067, p=0.223, n=756) | none (delta=-0.0069, p=0.87, focus n=756) | none (delta=-0.0178, p=0.8, focus n=756) | F none->none; P none->none; agree=False |  |
| 190 | Korea | FLKR | KBE | 0.00 | none (b=-0.0167, ic=-0.028, p=0.676, n=756) | none (b=-0.0610, ic=-0.062, p=0.254, n=756) | none (delta=0.0039, p=0.938, focus n=756) | none (delta=-0.0026, p=0.973, focus n=756) | F none->none; P none->none; agree=False |  |
| 191 | Korea | FLKR | XLY | 0.00 | none (b=-0.0458, ic=-0.056, p=0.196, n=756) | none (b=0.0088, ic=0.007, p=0.884, n=756) | none (delta=-0.0211, p=0.716, focus n=756) | none (delta=0.1306, p=0.185, focus n=756) | F none->none; P none->none; agree=False |  |
| 192 | Korea | FLKR | XRT | 0.00 | none (b=-0.0213, ic=-0.036, p=0.472, n=756) | none (b=-0.0183, ic=-0.019, p=0.689, n=756) | none (delta=-0.0381, p=0.413, focus n=756) | none (delta=0.0656, p=0.435, focus n=756) | F none->none; P none->none; agree=False |  |
| 193 | Korea | KORU | SMH | 0.00 | none (b=-0.0392, ic=-0.065, p=0.176, n=756) | none (b=-0.0940, ic=-0.031, p=0.508, n=756) | none (delta=-0.0209, p=0.563, focus n=756) | none (delta=0.1101, p=0.549, focus n=756) | F none->none; P none->none; agree=False |  |
| 194 | Korea | KORU | SOXX | 0.00 | none (b=-0.0319, ic=-0.055, p=0.295, n=756) | none (b=-0.0641, ic=-0.022, p=0.637, n=756) | none (delta=-0.0198, p=0.592, focus n=756) | none (delta=0.1319, p=0.455, focus n=756) | F none->none; P none->none; agree=False |  |
| 195 | Korea | KORU | CARZ | 0.00 | none (b=-0.0544, ic=-0.061, p=0.202, n=756) | none (b=-0.1107, ic=-0.025, p=0.555, n=756) | none (delta=-0.0337, p=0.541, focus n=756) | none (delta=0.2279, p=0.36, focus n=756) | F none->none; P none->none; agree=False |  |
| 196 | Korea | KORU | DRIV | 0.00 | none (b=-0.0298, ic=-0.041, p=0.361, n=756) | none (b=-0.1301, ic=-0.036, p=0.498, n=756) | none (delta=-0.0490, p=0.352, focus n=756) | none (delta=0.3333, p=0.262, focus n=756) | F none->none; P none->none; agree=False |  |
| 197 | Korea | KORU | PBJ | 0.00 | none (b=-0.0412, ic=-0.037, p=0.549, n=756) | none (b=-0.6505, ic=-0.117, p=0.0684, n=756) | none (delta=-0.0110, p=0.886, focus n=756) | none (delta=-0.4302, p=0.293, focus n=756) | F none->none; P none->none; agree=False |  |
| 198 | Korea | KORU | MOO | 0.00 | none (b=-0.0394, ic=-0.036, p=0.471, n=756) | none (b=-0.3572, ic=-0.066, p=0.137, n=756) | none (delta=-0.0695, p=0.285, focus n=756) | none (delta=-0.2158, p=0.51, focus n=756) | F none->none; P none->none; agree=False |  |
| 199 | Korea | KORU | IGV | 0.00 | none (b=-0.0578, ic=-0.090, p=0.0823, n=756) | none (b=-0.1557, ic=-0.049, p=0.282, n=756) | none (delta=-0.0220, p=0.629, focus n=756) | none (delta=0.1280, p=0.51, focus n=756) | F none->none; P negative->none; agree=False |  |
| 200 | Korea | KORU | SKYY | 0.00 | none (b=-0.0708, ic=-0.111, p=0.0695, n=756) | none (b=-0.1352, ic=-0.043, p=0.399, n=756) | none (delta=-0.0431, p=0.378, focus n=756) | none (delta=0.1315, p=0.533, focus n=756) | F none->none; P negative->none; agree=False |  |
| 201 | Korea | KORU | HACK | 0.00 | none (b=-0.0561, ic=-0.073, p=0.185, n=756) | none (b=-0.1375, ic=-0.036, p=0.528, n=756) | none (delta=-0.0236, p=0.659, focus n=756) | none (delta=0.1021, p=0.697, focus n=756) | F none->none; P none->none; agree=False |  |
| 202 | Korea | KORU | IBB | 0.00 | none (b=-0.0633, ic=-0.086, p=0.103, n=756) | none (b=-0.2356, ic=-0.065, p=0.169, n=756) | none (delta=-0.0438, p=0.297, focus n=756) | none (delta=-0.0669, p=0.735, focus n=756) | F none->none; P negative->none; agree=False |  |
| 203 | Korea | KORU | XBI | 0.00 | none (b=-0.0302, ic=-0.061, p=0.148, n=756) | none (b=-0.0809, ic=-0.033, p=0.402, n=756) | none (delta=-0.0197, p=0.417, focus n=756) | none (delta=0.0309, p=0.8, focus n=756) | F none->none; P none->none; agree=False |  |
| 204 | Korea | KORU | XLE | 0.00 | none (b=0.0287, ic=0.049, p=0.541, n=756) | none (b=-0.0945, ic=-0.032, p=0.52, n=756) | none (delta=0.0352, p=0.503, focus n=756) | none (delta=0.0547, p=0.786, focus n=756) | F none->none; P none->none; agree=False |  |
| 205 | Korea | KORU | OIH | 0.00 | none (b=0.0306, ic=0.078, p=0.213, n=756) | none (b=0.0433, ic=0.022, p=0.622, n=756) | none (delta=0.0290, p=0.32, focus n=756) | none (delta=0.1019, p=0.443, focus n=756) | F none->none; P none->none; agree=False |  |
| 206 | Korea | KORU | TAN | 0.00 | none (b=-0.0145, ic=-0.032, p=0.412, n=756) | none (b=0.0137, ic=0.006, p=0.882, n=756) | none (delta=-0.0211, p=0.32, focus n=756) | none (delta=0.0680, p=0.568, focus n=756) | F none->none; P none->positive; agree=False |  |
| 207 | Korea | KORU | ICLN | 0.00 | none (b=-0.0261, ic=-0.039, p=0.451, n=756) | none (b=-0.0423, ic=-0.013, p=0.785, n=756) | none (delta=-0.0456, p=0.276, focus n=756) | none (delta=0.0219, p=0.915, focus n=756) | F none->none; P none->positive; agree=False |  |
| 208 | Korea | KORU | XME | 0.00 | none (b=0.0272, ic=0.051, p=0.499, n=756) | none (b=-0.1350, ic=-0.051, p=0.332, n=756) | none (delta=0.0413, p=0.337, focus n=756) | none (delta=-0.0563, p=0.736, focus n=756) | F none->none; P none->none; agree=False |  |
| 209 | Korea | KORU | PICK | 0.00 | none (b=0.0423, ic=0.050, p=0.474, n=756) | none (b=-0.1214, ic=-0.029, p=0.606, n=756) | none (delta=0.0567, p=0.367, focus n=756) | none (delta=0.0528, p=0.844, focus n=756) | F none->none; P none->none; agree=False |  |
| 210 | Korea | KORU | COPX | 0.00 | none (b=-0.0131, ic=-0.020, p=0.74, n=756) | none (b=-0.1638, ic=-0.050, p=0.36, n=756) | none (delta=-0.0152, p=0.72, focus n=756) | none (delta=-0.1230, p=0.549, focus n=756) | F none->none; P none->none; agree=False |  |
| 211 | Korea | KORU | REMX | 0.00 | none (b=-0.0607, ic=-0.102, p=0.153, n=756) | none (b=-0.1642, ic=-0.055, p=0.238, n=756) | none (delta=-0.0577, p=0.228, focus n=756) | none (delta=0.0059, p=0.976, focus n=756) | F none->none; P none->none; agree=False |  |
| 212 | Korea | KORU | ITA | 0.00 | none (b=-0.0345, ic=-0.047, p=0.351, n=756) | none (b=-0.0332, ic=-0.009, p=0.851, n=756) | none (delta=-0.0177, p=0.71, focus n=756) | none (delta=0.2013, p=0.391, focus n=756) | F none->none; P none->none; agree=False |  |
| 213 | Korea | KORU | XAR | 0.00 | none (b=-0.0327, ic=-0.045, p=0.327, n=756) | none (b=-0.0390, ic=-0.011, p=0.824, n=756) | none (delta=-0.0243, p=0.566, focus n=756) | none (delta=0.2056, p=0.351, focus n=756) | F none->none; P none->none; agree=False |  |
| 214 | Korea | KORU | IYT | 0.00 | none (b=-0.0738, ic=-0.096, p=0.0831, n=756) | none (b=-0.2287, ic=-0.060, p=0.24, n=756) | none (delta=-0.0398, p=0.446, focus n=756) | none (delta=-0.0616, p=0.798, focus n=756) | F none->none; P none->none; agree=False |  |
| 215 | Korea | KORU | XLF | 0.00 | none (b=-0.0299, ic=-0.035, p=0.51, n=756) | none (b=-0.2935, ic=-0.069, p=0.197, n=756) | none (delta=0.0087, p=0.882, focus n=756) | none (delta=-0.0530, p=0.855, focus n=756) | F none->none; P none->none; agree=False |  |
| 216 | Korea | KORU | KRE | 0.00 | none (b=-0.0265, ic=-0.046, p=0.413, n=756) | none (b=-0.1934, ic=-0.068, p=0.217, n=756) | none (delta=0.0014, p=0.971, focus n=756) | none (delta=-0.0576, p=0.758, focus n=756) | F none->none; P none->none; agree=False |  |
| 217 | Korea | KORU | KBE | 0.00 | none (b=-0.0167, ic=-0.028, p=0.676, n=756) | none (b=-0.1624, ic=-0.054, p=0.32, n=756) | none (delta=0.0131, p=0.773, focus n=756) | none (delta=-0.0040, p=0.984, focus n=756) | F none->none; P none->none; agree=False |  |
| 218 | Korea | KORU | XLY | 0.00 | none (b=-0.0458, ic=-0.056, p=0.196, n=756) | none (b=-0.0033, ic=-0.001, p=0.985, n=756) | none (delta=0.0001, p=0.999, focus n=756) | none (delta=0.3794, p=0.121, focus n=756) | F none->none; P none->none; agree=False |  |
| 219 | Korea | KORU | XRT | 0.00 | none (b=-0.0213, ic=-0.036, p=0.472, n=756) | none (b=-0.0249, ic=-0.008, p=0.846, n=756) | none (delta=-0.0097, p=0.801, focus n=756) | none (delta=0.1934, p=0.304, focus n=756) | F none->none; P none->none; agree=False |  |
| 220 | Taiwan | EWT | SKYY | 0.00 | none (b=0.0437, ic=0.082, p=0.0857, n=745) | none (b=-0.0574, ic=-0.067, p=0.177, n=745) | none (delta=-0.0511, p=0.167, focus n=745) | none (delta=0.0321, p=0.581, focus n=745) | F none->positive; P none->none; agree=False |  |
| 221 | Taiwan | EWT | HACK | 0.00 | none (b=0.0596, ic=0.093, p=0.0575, n=745) | none (b=-0.0673, ic=-0.065, p=0.238, n=745) | none (delta=-0.0672, p=0.137, focus n=745) | none (delta=0.0471, p=0.522, focus n=745) | F none->positive; P none->none; agree=False |  |
| 222 | Taiwan | EWT | TAN | 0.00 | none (b=0.0246, ic=0.064, p=0.117, n=745) | none (b=-0.0088, ic=-0.014, p=0.739, n=745) | none (delta=0.0320, p=0.107, focus n=745) | none (delta=0.0569, p=0.11, focus n=745) | F none->positive; P none->positive; agree=False |  |
| 223 | Japan | EWJ | PBJ | 0.00 | none (b=0.1014, ic=0.109, p=0.0638, n=751) | none (b=-0.0561, ic=-0.044, p=0.359, n=751) | none (delta=-0.0914, p=0.212, focus n=751) | none (delta=0.0133, p=0.874, focus n=751) | F none->none; P none->none; agree=False |  |
| 224 | Japan | EWJ | PICK | 0.00 | none (b=0.0593, ic=0.083, p=0.0917, n=751) | none (b=-0.0577, ic=-0.060, p=0.293, n=751) | none (delta=-0.0185, p=0.703, focus n=751) | none (delta=-0.0134, p=0.833, focus n=751) | F none->positive; P none->none; agree=False |  |
| 225 | Japan | EWJ | COPX | 0.00 | none (b=0.0262, ic=0.048, p=0.356, n=751) | none (b=-0.0653, ic=-0.089, p=0.206, n=751) | none (delta=-0.0342, p=0.325, focus n=751) | none (delta=-0.0421, p=0.452, focus n=751) | F none->positive; P none->none; agree=False |  |
| 226 | Japan | EWJ | REMX | 0.00 | none (b=0.0470, ic=0.095, p=0.121, n=751) | none (b=-0.0324, ic=-0.048, p=0.354, n=751) | none (delta=-0.0088, p=0.819, focus n=751) | none (delta=0.0324, p=0.467, focus n=751) | F none->positive; P none->none; agree=False |  |
| 227 | Japan | EWJ | XLI | 0.00 | none (b=0.0780, ic=0.099, p=0.0768, n=751) | none (b=-0.0131, ic=-0.012, p=0.818, n=751) | none (delta=-0.0645, p=0.223, focus n=751) | none (delta=0.1058, p=0.0996, focus n=751) | F none->positive; P none->none; agree=False |  |
| 228 | Japan | EWJ | XLF | 0.00 | none (b=0.0818, ic=0.113, p=0.0573, n=751) | none (b=-0.0048, ic=-0.005, p=0.921, n=751) | none (delta=-0.0297, p=0.536, focus n=751) | none (delta=0.0876, p=0.104, focus n=751) | F none->positive; P none->none; agree=False |  |
| 229 | Japan | EWJ | KBE | 0.00 | none (b=0.0325, ic=0.064, p=0.229, n=751) | none (b=-0.0175, ic=-0.025, p=0.657, n=751) | none (delta=-0.0553, p=0.0976, focus n=751) | none (delta=0.0483, p=0.285, focus n=751) | F none->none; P none->none; agree=False |  |
| 230 | Japan | DXJ | PBJ | 0.00 | none (b=0.1014, ic=0.109, p=0.0638, n=751) | none (b=-0.0819, ic=-0.057, p=0.275, n=751) | none (delta=-0.0969, p=0.189, focus n=751) | none (delta=-0.0308, p=0.74, focus n=751) | F none->none; P none->none; agree=False |  |
| 231 | Japan | DXJ | PICK | 0.00 | none (b=0.0593, ic=0.083, p=0.0917, n=751) | none (b=-0.0383, ic=-0.035, p=0.565, n=751) | none (delta=-0.0185, p=0.703, focus n=751) | none (delta=0.0127, p=0.873, focus n=751) | F none->positive; P none->none; agree=False |  |
| 232 | Japan | DXJ | COPX | 0.00 | none (b=0.0262, ic=0.048, p=0.356, n=751) | none (b=-0.0771, ic=-0.092, p=0.249, n=751) | none (delta=-0.0342, p=0.325, focus n=751) | none (delta=-0.0552, p=0.444, focus n=751) | F none->positive; P none->none; agree=False |  |
| 233 | Japan | DXJ | REMX | 0.00 | none (b=0.0470, ic=0.095, p=0.121, n=751) | none (b=-0.0370, ic=-0.048, p=0.445, n=751) | none (delta=-0.0088, p=0.819, focus n=751) | none (delta=0.0292, p=0.621, focus n=751) | F none->positive; P none->none; agree=False |  |
| 234 | Japan | DXJ | XLF | 0.00 | none (b=0.0818, ic=0.113, p=0.0573, n=751) | none (b=-0.0334, ic=-0.030, p=0.572, n=751) | none (delta=-0.0506, p=0.318, focus n=751) | none (delta=0.0227, p=0.74, focus n=751) | F none->positive; P none->none; agree=False |  |
| 235 | Japan | DXJ | KBE | 0.00 | none (b=0.0325, ic=0.064, p=0.229, n=751) | none (b=-0.0342, ic=-0.044, p=0.511, n=751) | none (delta=-0.0568, p=0.0891, focus n=751) | none (delta=0.0121, p=0.835, focus n=751) | F none->none; P none->none; agree=False |  |
| 236 | ChinaHK | FXI | SMH | 0.00 | none (b=-0.0146, ic=-0.023, p=0.628, n=762) | none (b=-0.0384, ic=-0.034, p=0.47, n=762) | none (delta=0.0302, p=0.397, focus n=762) | none (delta=0.1032, p=0.126, focus n=762) | F none->none; P none->none; agree=False |  |
| 237 | ChinaHK | FXI | SOXX | 0.00 | none (b=-0.0133, ic=-0.021, p=0.662, n=762) | none (b=-0.0453, ic=-0.042, p=0.413, n=762) | none (delta=0.0254, p=0.474, focus n=762) | none (delta=0.0946, p=0.15, focus n=762) | F none->none; P none->none; agree=False |  |
| 238 | ChinaHK | FXI | CARZ | 0.00 | none (b=-0.0458, ic=-0.049, p=0.347, n=762) | none (b=-0.1150, ic=-0.070, p=0.226, n=762) | none (delta=-0.0041, p=0.939, focus n=762) | none (delta=0.0205, p=0.841, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 239 | ChinaHK | FXI | PBJ | 0.00 | none (b=-0.0739, ic=-0.062, p=0.201, n=762) | none (b=-0.1675, ic=-0.081, p=0.0699, n=762) | none (delta=-0.0715, p=0.306, focus n=762) | none (delta=-0.0378, p=0.769, focus n=762) | F none->none; P none->none; agree=False |  |
| 240 | ChinaHK | FXI | FTXG | 0.00 | none (b=-0.0351, ic=-0.037, p=0.32, n=762) | none (b=-0.1343, ic=-0.082, p=0.0544, n=762) | none (delta=-0.0282, p=0.662, focus n=762) | none (delta=-0.0846, p=0.461, focus n=762) | F none->none; P none->none; agree=False |  |
| 241 | ChinaHK | FXI | IGV | 0.00 | none (b=-0.0242, ic=-0.035, p=0.387, n=762) | none (b=-0.0888, ic=-0.074, p=0.128, n=762) | none (delta=0.0241, p=0.491, focus n=762) | none (delta=0.0927, p=0.218, focus n=762) | F none->none; P negative->none; agree=False |  |
| 242 | ChinaHK | FXI | SKYY | 0.00 | none (b=-0.0223, ic=-0.033, p=0.424, n=762) | none (b=-0.0158, ic=-0.013, p=0.748, n=762) | none (delta=0.0081, p=0.813, focus n=762) | none (delta=0.0860, p=0.152, focus n=762) | F none->none; P none->none; agree=False |  |
| 243 | ChinaHK | FXI | HACK | 0.00 | none (b=-0.0290, ic=-0.036, p=0.371, n=762) | none (b=-0.0266, ic=-0.019, p=0.641, n=762) | none (delta=-0.0076, p=0.851, focus n=762) | none (delta=0.0497, p=0.47, focus n=762) | F none->none; P none->none; agree=False |  |
| 244 | ChinaHK | FXI | ICLN | 0.00 | none (b=-0.0574, ic=-0.081, p=0.0975, n=762) | none (b=-0.0300, ic=-0.024, p=0.583, n=762) | none (delta=-0.0360, p=0.407, focus n=762) | none (delta=0.0368, p=0.646, focus n=762) | F negative->none; P none->none; agree=False |  |
| 245 | ChinaHK | FXI | PICK | 0.00 | none (b=0.0112, ic=0.012, p=0.78, n=762) | none (b=-0.1050, ic=-0.067, p=0.122, n=762) | none (delta=0.0355, p=0.425, focus n=762) | none (delta=-0.0344, p=0.649, focus n=762) | F none->none; P none->none; agree=False |  |
| 246 | ChinaHK | FXI | COPX | 0.00 | none (b=-0.0426, ic=-0.061, p=0.147, n=762) | none (b=-0.1115, ic=-0.092, p=0.0556, n=762) | none (delta=-0.0500, p=0.122, focus n=762) | none (delta=-0.1095, p=0.0844, focus n=762) | F negative->none; P none->none; agree=False |  |
| 247 | ChinaHK | FXI | REMX | 0.00 | none (b=-0.0514, ic=-0.081, p=0.113, n=762) | none (b=-0.0878, ic=-0.080, p=0.108, n=762) | none (delta=-0.0612, p=0.109, focus n=762) | none (delta=-0.0560, p=0.381, focus n=762) | F none->none; P none->none; agree=False |  |
| 248 | ChinaHK | FXI | XLI | 0.00 | none (b=-0.0483, ic=-0.048, p=0.219, n=762) | none (b=-0.1345, ic=-0.076, p=0.0663, n=762) | none (delta=0.0250, p=0.59, focus n=762) | none (delta=0.1315, p=0.156, focus n=762) | F none->none; P none->none; agree=False |  |
| 249 | ChinaHK | FXI | ITA | 0.00 | none (b=-0.0544, ic=-0.070, p=0.219, n=762) | none (b=-0.0963, ic=-0.071, p=0.155, n=762) | none (delta=0.0049, p=0.923, focus n=762) | none (delta=0.1265, p=0.151, focus n=762) | F none->none; P none->none; agree=False |  |
| 250 | ChinaHK | FXI | XAR | 0.00 | none (b=-0.0347, ic=-0.045, p=0.269, n=762) | none (b=-0.0674, ic=-0.050, p=0.242, n=762) | none (delta=-0.0102, p=0.79, focus n=762) | none (delta=0.0371, p=0.583, focus n=762) | F none->none; P none->none; agree=False |  |
| 251 | ChinaHK | FXI | XLY | 0.00 | none (b=-0.0324, ic=-0.037, p=0.39, n=762) | none (b=-0.0492, ic=-0.033, p=0.487, n=762) | none (delta=0.0360, p=0.445, focus n=762) | none (delta=0.1657, p=0.0705, focus n=762) | F none->none; P none->none; agree=False |  |
| 252 | ChinaHK | FXI | XRT | 0.00 | none (b=-0.0078, ic=-0.012, p=0.777, n=762) | none (b=-0.0136, ic=-0.012, p=0.776, n=762) | none (delta=0.0205, p=0.549, focus n=762) | none (delta=0.1128, p=0.0958, focus n=762) | F none->none; P none->none; agree=False |  |
| 253 | ChinaHK | EWH | SMH | 0.00 | none (b=-0.0146, ic=-0.023, p=0.628, n=762) | none (b=-0.0385, ic=-0.049, p=0.32, n=762) | none (delta=-0.0023, p=0.944, focus n=762) | none (delta=0.0402, p=0.352, focus n=762) | F none->none; P none->none; agree=False |  |
| 254 | ChinaHK | EWH | SOXX | 0.00 | none (b=-0.0133, ic=-0.021, p=0.662, n=762) | none (b=-0.0425, ic=-0.056, p=0.304, n=762) | none (delta=0.0096, p=0.774, focus n=762) | none (delta=0.0417, p=0.365, focus n=762) | F none->none; P none->none; agree=False |  |
| 255 | ChinaHK | EWH | CARZ | 0.00 | none (b=-0.0458, ic=-0.049, p=0.347, n=762) | none (b=-0.0615, ic=-0.054, p=0.385, n=762) | none (delta=-0.0041, p=0.939, focus n=762) | none (delta=-0.0003, p=0.997, focus n=762) | F negative->none; P none->none; agree=False |  |
| 256 | ChinaHK | EWH | DRIV | 0.00 | none (b=-0.0337, ic=-0.043, p=0.46, n=762) | none (b=0.0009, ic=0.001, p=0.986, n=762) | none (delta=0.0292, p=0.615, focus n=762) | none (delta=0.0855, p=0.185, focus n=762) | F none->none; P none->none; agree=False |  |
| 257 | ChinaHK | EWH | MOO | 0.00 | none (b=-0.0530, ic=-0.046, p=0.346, n=762) | none (b=-0.0982, ic=-0.070, p=0.136, n=762) | none (delta=-0.0300, p=0.64, focus n=762) | none (delta=0.0254, p=0.76, focus n=762) | F none->none; P none->none; agree=False |  |
| 258 | ChinaHK | EWH | IGV | 0.00 | none (b=-0.0242, ic=-0.035, p=0.387, n=762) | none (b=-0.0916, ic=-0.110, p=0.0596, n=762) | none (delta=0.0071, p=0.827, focus n=762) | none (delta=0.0194, p=0.728, focus n=762) | F none->none; P negative->none; agree=False |  |
| 259 | ChinaHK | EWH | SKYY | 0.00 | none (b=-0.0223, ic=-0.033, p=0.424, n=762) | none (b=-0.0482, ic=-0.059, p=0.196, n=762) | none (delta=0.0081, p=0.813, focus n=762) | none (delta=-0.0036, p=0.938, focus n=762) | F none->none; P negative->none; agree=False |  |
| 260 | ChinaHK | EWH | HACK | 0.00 | none (b=-0.0290, ic=-0.036, p=0.371, n=762) | none (b=-0.0399, ic=-0.040, p=0.353, n=762) | none (delta=-0.0076, p=0.851, focus n=762) | none (delta=-0.0007, p=0.99, focus n=762) | F none->none; P none->none; agree=False |  |
| 261 | ChinaHK | EWH | IBB | 0.00 | none (b=-0.0098, ic=-0.013, p=0.766, n=762) | none (b=-0.0459, ic=-0.049, p=0.263, n=762) | none (delta=0.0096, p=0.786, focus n=762) | none (delta=0.0334, p=0.475, focus n=762) | F none->none; P negative->none; agree=False |  |
| 262 | ChinaHK | EWH | XBI | 0.00 | none (b=-0.0054, ic=-0.010, p=0.784, n=762) | none (b=-0.0178, ic=-0.028, p=0.471, n=762) | none (delta=0.0267, p=0.269, focus n=762) | none (delta=0.0582, p=0.0868, focus n=762) | F none->none; P none->none; agree=False |  |
| 263 | ChinaHK | EWH | TAN | 0.00 | none (b=-0.0220, ic=-0.045, p=0.285, n=762) | none (b=-0.0218, ic=-0.037, p=0.367, n=762) | none (delta=0.0019, p=0.941, focus n=762) | none (delta=0.0391, p=0.263, focus n=762) | F none->none; P negative->none; agree=False |  |
| 264 | ChinaHK | EWH | ICLN | 0.00 | none (b=-0.0574, ic=-0.081, p=0.0975, n=762) | none (b=-0.0646, ic=-0.075, p=0.143, n=762) | none (delta=-0.0360, p=0.407, focus n=762) | none (delta=-0.0294, p=0.634, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 265 | ChinaHK | EWH | PICK | 0.00 | none (b=0.0112, ic=0.012, p=0.78, n=762) | none (b=0.0001, ic=0.000, p=0.998, n=762) | none (delta=0.0355, p=0.425, focus n=762) | none (delta=0.0332, p=0.588, focus n=762) | F none->none; P none->none; agree=False |  |
| 266 | ChinaHK | EWH | COPX | 0.00 | none (b=-0.0426, ic=-0.061, p=0.147, n=762) | none (b=-0.0633, ic=-0.075, p=0.248, n=762) | none (delta=-0.0500, p=0.122, focus n=762) | none (delta=-0.0781, p=0.177, focus n=762) | F negative->none; P none->none; agree=False |  |
| 267 | ChinaHK | EWH | REMX | 0.00 | none (b=-0.0514, ic=-0.081, p=0.113, n=762) | none (b=-0.0643, ic=-0.084, p=0.183, n=762) | none (delta=-0.0612, p=0.109, focus n=762) | none (delta=-0.0642, p=0.235, focus n=762) | F none->none; P none->none; agree=False |  |
| 268 | ChinaHK | EWH | XLI | 0.00 | none (b=-0.0483, ic=-0.048, p=0.219, n=762) | none (b=-0.0760, ic=-0.062, p=0.212, n=762) | none (delta=-0.0058, p=0.894, focus n=762) | none (delta=0.0881, p=0.203, focus n=762) | F none->none; P none->none; agree=False |  |
| 269 | ChinaHK | EWH | ITA | 0.00 | none (b=-0.0544, ic=-0.070, p=0.219, n=762) | none (b=-0.0512, ic=-0.054, p=0.425, n=762) | none (delta=0.0049, p=0.923, focus n=762) | none (delta=0.0863, p=0.261, focus n=762) | F none->none; P none->none; agree=False |  |
| 270 | ChinaHK | EWH | XAR | 0.00 | none (b=-0.0347, ic=-0.045, p=0.269, n=762) | none (b=-0.0211, ic=-0.022, p=0.658, n=762) | none (delta=-0.0102, p=0.79, focus n=762) | none (delta=0.0038, p=0.946, focus n=762) | F none->none; P none->none; agree=False |  |
| 271 | ChinaHK | EWH | IYT | 0.00 | none (b=-0.0598, ic=-0.073, p=0.228, n=762) | none (b=-0.1118, ic=-0.113, p=0.123, n=762) | none (delta=-0.0032, p=0.953, focus n=762) | none (delta=-0.0118, p=0.881, focus n=762) | F none->none; P none->none; agree=False |  |
| 272 | ChinaHK | EWH | XLF | 0.00 | none (b=-0.0336, ic=-0.037, p=0.329, n=762) | none (b=-0.0497, ic=-0.045, p=0.299, n=762) | none (delta=0.0022, p=0.955, focus n=762) | none (delta=0.0806, p=0.142, focus n=762) | F none->none; P none->none; agree=False |  |
| 273 | ChinaHK | EWH | KRE | 0.00 | none (b=0.0025, ic=0.004, p=0.905, n=762) | none (b=-0.0337, ic=-0.046, p=0.354, n=762) | none (delta=0.0211, p=0.423, focus n=762) | none (delta=0.0488, p=0.267, focus n=762) | F none->none; P none->none; agree=False |  |
| 274 | ChinaHK | EWH | KBE | 0.00 | none (b=0.0011, ic=0.002, p=0.963, n=762) | none (b=-0.0351, ic=-0.045, p=0.379, n=762) | none (delta=0.0308, p=0.294, focus n=762) | none (delta=0.0635, p=0.178, focus n=762) | F none->none; P none->none; agree=False |  |
| 275 | ChinaHK | EWH | XLY | 0.00 | none (b=-0.0324, ic=-0.037, p=0.39, n=762) | none (b=-0.0363, ic=-0.034, p=0.434, n=762) | none (delta=-0.0000, p=0.999, focus n=762) | none (delta=0.0861, p=0.127, focus n=762) | F none->none; P none->none; agree=False |  |
| 276 | ChinaHK | EWH | XRT | 0.00 | none (b=-0.0078, ic=-0.012, p=0.777, n=762) | none (b=-0.0119, ic=-0.015, p=0.728, n=762) | none (delta=0.0205, p=0.549, focus n=762) | none (delta=0.0702, p=0.139, focus n=762) | F none->none; P none->none; agree=False |  |
| 277 | ChinaHK | ASHR | SMH | 0.00 | none (b=-0.0146, ic=-0.023, p=0.628, n=762) | none (b=-0.0624, ic=-0.069, p=0.134, n=762) | none (delta=0.0308, p=0.393, focus n=762) | none (delta=0.0085, p=0.875, focus n=762) | F none->none; P negative->none; agree=False |  |
| 278 | ChinaHK | ASHR | SOXX | 0.00 | none (b=-0.0133, ic=-0.021, p=0.662, n=762) | none (b=-0.0718, ic=-0.081, p=0.096, n=762) | none (delta=0.0273, p=0.448, focus n=762) | none (delta=-0.0124, p=0.815, focus n=762) | F none->none; P negative->none; agree=False |  |
| 279 | ChinaHK | ASHR | CARZ | 0.00 | none (b=-0.0458, ic=-0.049, p=0.347, n=762) | none (b=-0.0922, ic=-0.069, p=0.203, n=762) | none (delta=0.0004, p=0.994, focus n=762) | none (delta=0.0273, p=0.759, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 280 | ChinaHK | ASHR | DRIV | 0.00 | none (b=-0.0337, ic=-0.043, p=0.46, n=762) | none (b=-0.0267, ic=-0.024, p=0.616, n=762) | none (delta=0.0292, p=0.615, focus n=762) | none (delta=0.0802, p=0.256, focus n=762) | F none->none; P none->none; agree=False |  |
| 281 | ChinaHK | ASHR | IGV | 0.00 | none (b=-0.0242, ic=-0.035, p=0.387, n=762) | none (b=-0.0940, ic=-0.096, p=0.0546, n=762) | none (delta=0.0177, p=0.622, focus n=762) | none (delta=-0.0167, p=0.787, focus n=762) | F none->none; P negative->none; agree=False |  |
| 282 | ChinaHK | ASHR | SKYY | 0.00 | none (b=-0.0223, ic=-0.033, p=0.424, n=762) | none (b=-0.0365, ic=-0.038, p=0.332, n=762) | none (delta=0.0233, p=0.517, focus n=762) | none (delta=0.0564, p=0.294, focus n=762) | F none->none; P negative->none; agree=False |  |
| 283 | ChinaHK | ASHR | HACK | 0.00 | none (b=-0.0290, ic=-0.036, p=0.371, n=762) | none (b=-0.0568, ic=-0.049, p=0.221, n=762) | none (delta=-0.0076, p=0.851, focus n=762) | none (delta=0.0056, p=0.929, focus n=762) | F none->none; P none->none; agree=False |  |
| 284 | ChinaHK | ASHR | IBB | 0.00 | none (b=-0.0098, ic=-0.013, p=0.766, n=762) | none (b=-0.0383, ic=-0.035, p=0.394, n=762) | none (delta=0.0200, p=0.601, focus n=762) | none (delta=0.0463, p=0.423, focus n=762) | F none->none; P none->none; agree=False |  |
| 285 | ChinaHK | ASHR | XBI | 0.00 | none (b=-0.0054, ic=-0.010, p=0.784, n=762) | none (b=-0.0197, ic=-0.026, p=0.498, n=762) | none (delta=0.0182, p=0.454, focus n=762) | none (delta=0.0273, p=0.487, focus n=762) | F none->none; P none->none; agree=False |  |
| 286 | ChinaHK | ASHR | IHI | 0.00 | none (b=-0.0264, ic=-0.029, p=0.446, n=762) | none (b=-0.1019, ic=-0.078, p=0.0557, n=762) | none (delta=0.0622, p=0.17, focus n=762) | none (delta=0.0941, p=0.21, focus n=762) | F negative->none; P none->none; agree=False |  |
| 287 | ChinaHK | ASHR | TAN | 0.00 | none (b=-0.0220, ic=-0.045, p=0.285, n=762) | none (b=-0.0024, ic=-0.004, p=0.932, n=762) | none (delta=-0.0064, p=0.802, focus n=762) | none (delta=0.0649, p=0.123, focus n=762) | F none->none; P none->none; agree=False |  |
| 288 | ChinaHK | ASHR | ICLN | 0.00 | none (b=-0.0574, ic=-0.081, p=0.0975, n=762) | none (b=-0.0451, ic=-0.045, p=0.363, n=762) | none (delta=-0.0718, p=0.0879, focus n=762) | none (delta=0.0145, p=0.827, focus n=762) | F negative->none; P negative->none; agree=False |  |
| 289 | ChinaHK | ASHR | XME | 0.00 | none (b=0.0076, ic=0.013, p=0.749, n=762) | none (b=-0.0406, ic=-0.051, p=0.26, n=762) | none (delta=0.0207, p=0.481, focus n=762) | none (delta=-0.0079, p=0.867, focus n=762) | F none->none; P none->none; agree=False |  |
| 290 | ChinaHK | ASHR | REMX | 0.00 | none (b=-0.0514, ic=-0.081, p=0.113, n=762) | none (b=-0.0796, ic=-0.089, p=0.0901, n=762) | none (delta=-0.0417, p=0.322, focus n=762) | none (delta=-0.0170, p=0.784, focus n=762) | F none->none; P none->none; agree=False |  |
| 291 | ChinaHK | ASHR | XAR | 0.00 | none (b=-0.0347, ic=-0.045, p=0.269, n=762) | none (b=-0.0781, ic=-0.071, p=0.105, n=762) | none (delta=-0.0062, p=0.874, focus n=762) | none (delta=-0.0160, p=0.798, focus n=762) | F none->none; P none->none; agree=False |  |
| 292 | ChinaHK | ASHR | XLY | 0.00 | none (b=-0.0324, ic=-0.037, p=0.39, n=762) | none (b=-0.0760, ic=-0.062, p=0.153, n=762) | none (delta=0.0539, p=0.256, focus n=762) | none (delta=0.0569, p=0.443, focus n=762) | F none->none; P negative->none; agree=False |  |
| 293 | ChinaHK | ASHR | XRT | 0.00 | none (b=-0.0078, ic=-0.012, p=0.777, n=762) | none (b=-0.0446, ic=-0.050, p=0.251, n=762) | none (delta=0.0586, p=0.105, focus n=762) | none (delta=0.0453, p=0.408, focus n=762) | F none->none; P none->none; agree=False |  |
| 294 | India | INDA | SMH | 0.00 | none (b=-0.0141, ic=-0.023, p=0.675, n=754) | none (b=-0.1013, ic=-0.105, p=0.0983, n=754) | none (delta=-0.0290, p=0.423, focus n=754) | none (delta=-0.0840, p=0.201, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 295 | India | INDA | SOXX | 0.00 | none (b=-0.0104, ic=-0.017, p=0.751, n=754) | none (b=-0.1114, ic=-0.119, p=0.088, n=754) | none (delta=-0.0306, p=0.387, focus n=754) | none (delta=-0.0996, p=0.151, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 296 | India | INDA | CARZ | 0.00 | none (b=0.0267, ic=0.030, p=0.602, n=754) | none (b=-0.1270, ic=-0.090, p=0.261, n=754) | none (delta=0.0077, p=0.889, focus n=754) | none (delta=-0.0638, p=0.59, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 297 | India | INDA | DRIV | 0.00 | none (b=-0.0054, ic=-0.007, p=0.939, n=754) | none (b=-0.0141, ic=-0.012, p=0.87, n=754) | none (delta=-0.0086, p=0.906, focus n=754) | none (delta=0.0661, p=0.492, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 298 | India | INDA | PBJ | 0.00 | none (b=-0.1508, ic=-0.130, p=0.14, n=754) | none (b=-0.2105, ic=-0.117, p=0.0901, n=754) | none (delta=-0.1643, p=0.121, focus n=754) | none (delta=-0.1623, p=0.223, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 299 | India | INDA | MOO | 0.00 | none (b=-0.0102, ic=-0.009, p=0.9, n=754) | none (b=-0.1684, ic=-0.095, p=0.145, n=754) | none (delta=-0.0547, p=0.522, focus n=754) | none (delta=-0.0783, p=0.53, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 300 | India | INDA | IGV | 0.00 | none (b=-0.0052, ic=-0.008, p=0.87, n=754) | none (b=-0.1333, ic=-0.130, p=0.107, n=754) | none (delta=-0.0076, p=0.83, focus n=754) | none (delta=-0.0722, p=0.409, focus n=754) | F none->none; P negative->none; agree=False | alignment |
| 301 | India | INDA | SKYY | 0.00 | none (b=0.0075, ic=0.011, p=0.825, n=754) | none (b=-0.0479, ic=-0.047, p=0.39, n=754) | none (delta=-0.0031, p=0.933, focus n=754) | none (delta=-0.0087, p=0.889, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 302 | India | INDA | HACK | 0.00 | none (b=0.0107, ic=0.014, p=0.83, n=754) | none (b=-0.0396, ic=-0.032, p=0.602, n=754) | none (delta=0.0126, p=0.812, focus n=754) | none (delta=0.0216, p=0.793, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 303 | India | INDA | IBB | 0.00 | none (b=-0.0292, ic=-0.039, p=0.486, n=754) | none (b=-0.1035, ic=-0.089, p=0.128, n=754) | none (delta=-0.0240, p=0.592, focus n=754) | none (delta=-0.0522, p=0.472, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 304 | India | INDA | XBI | 0.00 | none (b=0.0215, ic=0.042, p=0.363, n=754) | none (b=-0.0273, ic=-0.034, p=0.463, n=754) | none (delta=0.0285, p=0.277, focus n=754) | none (delta=0.0038, p=0.926, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 305 | India | INDA | IHI | 0.00 | none (b=-0.0040, ic=-0.005, p=0.942, n=754) | none (b=-0.1433, ic=-0.103, p=0.0774, n=754) | none (delta=-0.0105, p=0.86, focus n=754) | none (delta=-0.0461, p=0.61, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 306 | India | INDA | XLE | 0.00 | none (b=0.0144, ic=0.024, p=0.722, n=754) | none (b=-0.0463, ic=-0.049, p=0.376, n=754) | none (delta=0.0142, p=0.749, focus n=754) | none (delta=0.0390, p=0.521, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 307 | India | INDA | OIH | 0.00 | none (b=0.0239, ic=0.059, p=0.305, n=754) | none (b=-0.0008, ic=-0.001, p=0.978, n=754) | none (delta=0.0294, p=0.268, focus n=754) | none (delta=0.0598, p=0.107, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 308 | India | INDA | TAN | 0.00 | none (b=0.0198, ic=0.043, p=0.351, n=754) | none (b=0.0174, ic=0.024, p=0.59, n=754) | none (delta=-0.0010, p=0.967, focus n=754) | none (delta=0.0106, p=0.773, focus n=754) | F none->none; P none->positive; agree=False | alignment |
| 309 | India | INDA | ICLN | 0.00 | none (b=0.0148, ic=0.022, p=0.722, n=754) | none (b=-0.0239, ic=-0.023, p=0.749, n=754) | none (delta=-0.0240, p=0.591, focus n=754) | none (delta=-0.0023, p=0.977, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 310 | India | INDA | XME | 0.00 | none (b=-0.0083, ic=-0.015, p=0.831, n=754) | none (b=-0.0208, ic=-0.024, p=0.602, n=754) | none (delta=-0.0181, p=0.653, focus n=754) | none (delta=0.0051, p=0.909, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 311 | India | INDA | PICK | 0.00 | none (b=0.0363, ic=0.041, p=0.59, n=754) | none (b=-0.0705, ic=-0.051, p=0.467, n=754) | none (delta=0.0322, p=0.641, focus n=754) | none (delta=0.0125, p=0.902, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 312 | India | INDA | COPX | 0.00 | none (b=0.0694, ic=0.102, p=0.0863, n=754) | none (b=-0.0698, ic=-0.066, p=0.431, n=754) | none (delta=0.0585, p=0.167, focus n=754) | none (delta=-0.0241, p=0.791, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 313 | India | INDA | REMX | 0.00 | none (b=0.0170, ic=0.028, p=0.683, n=754) | none (b=-0.0995, ic=-0.104, p=0.263, n=754) | none (delta=0.0043, p=0.922, focus n=754) | none (delta=-0.0717, p=0.439, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 314 | India | INDA | XLI | 0.00 | none (b=0.0226, ic=0.023, p=0.764, n=754) | none (b=-0.0966, ic=-0.063, p=0.365, n=754) | none (delta=0.0057, p=0.942, focus n=754) | none (delta=-0.0092, p=0.936, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 315 | India | INDA | ITA | 0.00 | none (b=0.0208, ic=0.028, p=0.743, n=754) | none (b=-0.1153, ic=-0.098, p=0.317, n=754) | none (delta=0.0061, p=0.927, focus n=754) | none (delta=-0.0542, p=0.655, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 316 | India | INDA | XAR | 0.00 | none (b=0.0169, ic=0.022, p=0.721, n=754) | none (b=-0.0747, ic=-0.063, p=0.331, n=754) | none (delta=-0.0003, p=0.995, focus n=754) | none (delta=-0.0114, p=0.89, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 317 | India | INDA | IYT | 0.00 | none (b=-0.0063, ic=-0.008, p=0.937, n=754) | none (b=-0.2061, ic=-0.167, p=0.143, n=754) | none (delta=-0.0058, p=0.943, focus n=754) | none (delta=-0.1494, p=0.302, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 318 | India | INDA | XLF | 0.00 | none (b=-0.0050, ic=-0.006, p=0.945, n=754) | none (b=-0.0794, ic=-0.057, p=0.3, n=754) | none (delta=0.0012, p=0.988, focus n=754) | none (delta=0.0400, p=0.647, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 319 | India | INDA | KRE | 0.00 | none (b=0.0200, ic=0.033, p=0.595, n=754) | none (b=-0.0506, ic=-0.054, p=0.335, n=754) | none (delta=0.0156, p=0.697, focus n=754) | none (delta=-0.0078, p=0.893, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 320 | India | INDA | KBE | 0.00 | none (b=0.0268, ic=0.042, p=0.504, n=754) | none (b=-0.0560, ic=-0.057, p=0.322, n=754) | none (delta=0.0252, p=0.557, focus n=754) | none (delta=-0.0021, p=0.973, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 321 | India | INDA | XLY | 0.00 | none (b=0.0354, ic=0.042, p=0.451, n=754) | none (b=-0.0370, ic=-0.028, p=0.604, n=754) | none (delta=0.0362, p=0.482, focus n=754) | none (delta=0.0552, p=0.493, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 322 | India | INDA | XRT | 0.00 | none (b=0.0250, ic=0.041, p=0.49, n=754) | none (b=-0.0167, ic=-0.017, p=0.762, n=754) | none (delta=0.0079, p=0.842, focus n=754) | none (delta=0.0326, p=0.6, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 323 | India | EPI | CARZ | 0.00 | none (b=0.0267, ic=0.030, p=0.602, n=754) | none (b=-0.0996, ic=-0.075, p=0.283, n=754) | none (delta=0.0111, p=0.841, focus n=754) | none (delta=-0.0288, p=0.774, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 324 | India | EPI | DRIV | 0.00 | none (b=-0.0054, ic=-0.007, p=0.939, n=754) | none (b=-0.0224, ic=-0.020, p=0.764, n=754) | none (delta=-0.0086, p=0.906, focus n=754) | none (delta=0.0547, p=0.527, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 325 | India | EPI | SKYY | 0.00 | none (b=0.0075, ic=0.011, p=0.825, n=754) | none (b=-0.0586, ic=-0.061, p=0.277, n=754) | none (delta=-0.0058, p=0.878, focus n=754) | none (delta=-0.0229, p=0.71, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 326 | India | EPI | HACK | 0.00 | none (b=0.0107, ic=0.014, p=0.83, n=754) | none (b=-0.0600, ic=-0.052, p=0.406, n=754) | none (delta=0.0126, p=0.812, focus n=754) | none (delta=-0.0096, p=0.905, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 327 | India | EPI | XBI | 0.00 | none (b=0.0215, ic=0.042, p=0.363, n=754) | none (b=-0.0264, ic=-0.035, p=0.45, n=754) | none (delta=-0.0482, p=0.0922, focus n=754) | none (delta=0.0322, p=0.45, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 328 | India | EPI | TAN | 0.00 | none (b=0.0198, ic=0.043, p=0.351, n=754) | none (b=0.0142, ic=0.021, p=0.642, n=754) | none (delta=-0.0507, p=0.0556, focus n=754) | none (delta=0.0426, p=0.282, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 329 | India | EPI | ICLN | 0.00 | none (b=0.0148, ic=0.022, p=0.722, n=754) | none (b=-0.0144, ic=-0.015, p=0.827, n=754) | none (delta=-0.0917, p=0.102, focus n=754) | none (delta=0.0185, p=0.825, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 330 | India | EPI | XME | 0.00 | none (b=-0.0083, ic=-0.015, p=0.831, n=754) | none (b=-0.0120, ic=-0.015, p=0.755, n=754) | none (delta=-0.0717, p=0.0882, focus n=754) | none (delta=0.0708, p=0.135, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 331 | India | EPI | PICK | 0.00 | none (b=0.0363, ic=0.041, p=0.59, n=754) | none (b=-0.0498, ic=-0.039, p=0.586, n=754) | none (delta=0.0319, p=0.645, focus n=754) | none (delta=0.0270, p=0.779, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 332 | India | EPI | COPX | 0.00 | none (b=0.0694, ic=0.102, p=0.0863, n=754) | none (b=-0.0220, ic=-0.022, p=0.766, n=754) | none (delta=0.0433, p=0.306, focus n=754) | none (delta=-0.0043, p=0.956, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 333 | India | EPI | REMX | 0.00 | none (b=0.0170, ic=0.028, p=0.683, n=754) | none (b=-0.0748, ic=-0.083, p=0.316, n=754) | none (delta=-0.0029, p=0.948, focus n=754) | none (delta=-0.0491, p=0.536, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 334 | India | EPI | XLI | 0.00 | none (b=0.0226, ic=0.023, p=0.764, n=754) | none (b=-0.0762, ic=-0.053, p=0.434, n=754) | none (delta=-0.1409, p=0.0844, focus n=754) | none (delta=0.0887, p=0.416, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 335 | India | EPI | ITA | 0.00 | none (b=0.0208, ic=0.028, p=0.743, n=754) | none (b=-0.0839, ic=-0.076, p=0.388, n=754) | none (delta=-0.1138, p=0.111, focus n=754) | none (delta=0.0761, p=0.48, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 336 | India | EPI | XAR | 0.00 | none (b=0.0169, ic=0.022, p=0.721, n=754) | none (b=-0.0607, ic=-0.055, p=0.394, n=754) | none (delta=0.0020, p=0.968, focus n=754) | none (delta=0.0100, p=0.898, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 337 | India | EPI | IYT | 0.00 | none (b=-0.0063, ic=-0.008, p=0.937, n=754) | none (b=-0.1692, ic=-0.146, p=0.135, n=754) | none (delta=-0.1362, p=0.103, focus n=754) | none (delta=-0.0526, p=0.661, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 338 | India | EPI | XLF | 0.00 | none (b=-0.0050, ic=-0.006, p=0.945, n=754) | none (b=-0.0730, ic=-0.056, p=0.314, n=754) | none (delta=-0.1264, p=0.104, focus n=754) | none (delta=0.0820, p=0.315, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 339 | India | EPI | KRE | 0.00 | none (b=0.0200, ic=0.033, p=0.595, n=754) | none (b=-0.0397, ic=-0.045, p=0.423, n=754) | none (delta=-0.0798, p=0.0635, focus n=754) | none (delta=0.0622, p=0.289, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 340 | India | EPI | KBE | 0.00 | none (b=0.0268, ic=0.042, p=0.504, n=754) | none (b=-0.0410, ic=-0.044, p=0.438, n=754) | none (delta=-0.0638, p=0.156, focus n=754) | none (delta=0.0759, p=0.208, focus n=754) | F none->none; P none->none; agree=False | alignment |
| 341 | India | EPI | XLY | 0.00 | none (b=0.0354, ic=0.042, p=0.451, n=754) | none (b=-0.0463, ic=-0.038, p=0.479, n=754) | none (delta=-0.1067, p=0.073, focus n=754) | none (delta=0.0955, p=0.249, focus n=754) | F none->none; P none->none; agree=False | alignment |

## Bin Details

### ChinaHK

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWH | FTXG | foreign | none | none | none (b=0.042, p=0.375) | none (b=-0.035, p=0.32) | none (b=-0.016, p=0.796) |
| EWH | FTXG | proxy | none | none | positive (b=0.141, p=0.0216) | negative (b=-0.153, p=0.00573) | none (b=0.046, p=0.555) |
| ASHR | XLE | foreign | none | none (b=-0.024, p=0.584) | negative (b=-0.071, p=0.044) | none (b=-0.007, p=0.818) | none (b=0.060, p=0.283) |
| ASHR | XLE | proxy | none | none (b=0.012, p=0.916) | none (b=-0.083, p=0.249) | negative (b=-0.135, p=5.58e-05) | none (b=0.052, p=0.368) |
| FXI | XLE | foreign | negative (b=-0.078, p=0.0202) | none (b=-0.021, p=0.588) | negative (b=-0.071, p=0.044) | none (b=-0.007, p=0.818) | none (b=0.060, p=0.283) |
| FXI | XLE | proxy | negative (b=-0.319, p=4.17e-07) | none (b=-0.076, p=0.216) | none (b=-0.088, p=0.131) | negative (b=-0.090, p=0.0192) | none (b=-0.047, p=0.545) |
| FXI | MOO | foreign | none (b=-0.023, p=0.543) | none (b=-0.038, p=0.511) | none (b=-0.084, p=0.141) | none (b=-0.053, p=0.346) | none (b=0.024, p=0.734) |
| FXI | MOO | proxy | negative (b=-0.191, p=0.0253) | none (b=-0.151, p=0.107) | negative (b=-0.190, p=0.046) | negative (b=-0.187, p=0.0233) | none (b=-0.150, p=0.151) |
| FXI | IHI | foreign | none (b=-0.055, p=0.255) | negative (b=-0.095, p=0.0472) | negative (b=-0.100, p=0.0368) | none (b=-0.026, p=0.446) | none (b=-0.079, p=0.0971) |
| FXI | IHI | proxy | negative (b=-0.271, p=0.0241) | negative (b=-0.242, p=0.00186) | negative (b=-0.210, p=0.00467) | negative (b=-0.134, p=0.0464) | negative (b=-0.199, p=0.0118) |
| FXI | IYT | foreign | none (b=-0.048, p=0.0912) | none (b=-0.037, p=0.318) | negative (b=-0.135, p=0.000574) | none (b=-0.060, p=0.228) | none (b=-0.048, p=0.22) |
| FXI | IYT | proxy | negative (b=-0.187, p=0.00279) | none (b=-0.078, p=0.206) | negative (b=-0.152, p=0.0245) | negative (b=-0.180, p=0.0142) | negative (b=-0.134, p=0.0288) |
| FXI | XLF | foreign | negative (b=-0.061, p=0.0184) | none (b=-0.042, p=0.401) | negative (b=-0.133, p=0.0031) | none (b=-0.034, p=0.329) | none (b=0.028, p=0.679) |
| FXI | XLF | proxy | negative (b=-0.225, p=1.21e-05) | none (b=-0.141, p=0.0572) | negative (b=-0.232, p=0.00257) | negative (b=-0.138, p=0.0109) | none (b=-0.091, p=0.33) |
| FXI | KRE | foreign | none (b=-0.027, p=0.208) | none (b=-0.000, p=0.998) | negative (b=-0.064, p=0.0255) | none (b=0.002, p=0.905) | none (b=0.033, p=0.276) |
| FXI | KRE | proxy | negative (b=-0.154, p=0.00494) | none (b=-0.017, p=0.767) | negative (b=-0.144, p=0.00502) | negative (b=-0.089, p=0.0297) | none (b=-0.029, p=0.558) |
| FXI | KBE | foreign | none (b=-0.037, p=0.0855) | none (b=-0.007, p=0.833) | negative (b=-0.072, p=0.0225) | none (b=0.001, p=0.963) | none (b=0.034, p=0.352) |
| FXI | KBE | proxy | negative (b=-0.174, p=0.000134) | none (b=-0.048, p=0.454) | negative (b=-0.152, p=0.00607) | negative (b=-0.098, p=0.0248) | none (b=-0.046, p=0.426) |
| FXI | XLP | foreign | none (b=-0.108, p=0.121) | none (b=-0.065, p=0.348) | none (b=-0.106, p=0.0974) | none (b=-0.078, p=0.195) | none (b=-0.054, p=0.459) |
| FXI | XLP | proxy | negative (b=-0.325, p=0.0487) | none (b=-0.199, p=0.0704) | none (b=-0.133, p=0.218) | negative (b=-0.206, p=0.0338) | none (b=-0.122, p=0.316) |
| EWH | PBJ | foreign | none (b=0.027, p=0.622) | none (b=-0.092, p=0.0524) | none (b=-0.096, p=0.0887) | none (b=-0.074, p=0.201) | none (b=-0.000, p=0.995) |
| EWH | PBJ | proxy | none (b=-0.092, p=0.336) | none (b=-0.050, p=0.462) | none (b=-0.044, p=0.488) | negative (b=-0.137, p=0.0346) | none (b=0.013, p=0.871) |
| EWH | IHI | foreign | none (b=-0.055, p=0.255) | negative (b=-0.095, p=0.0472) | negative (b=-0.100, p=0.0368) | none (b=-0.026, p=0.446) | none (b=-0.079, p=0.0971) |
| EWH | IHI | proxy | negative (b=-0.195, p=0.0239) | none (b=-0.071, p=0.282) | none (b=-0.084, p=0.151) | negative (b=-0.105, p=0.0493) | none (b=-0.069, p=0.251) |
| EWH | XLP | foreign | none (b=-0.060, p=0.114) | none (b=-0.065, p=0.348) | none (b=-0.106, p=0.0974) | none (b=-0.078, p=0.195) | none (b=-0.054, p=0.459) |
| EWH | XLP | proxy | negative (b=-0.150, p=0.0193) | none (b=-0.034, p=0.706) | none (b=-0.024, p=0.732) | negative (b=-0.157, p=0.0301) | none (b=0.026, p=0.771) |
| ASHR | PBJ | foreign | none | none (b=-0.084, p=0.148) | none (b=-0.096, p=0.0887) | none (b=-0.074, p=0.201) | none (b=-0.000, p=0.995) |
| ASHR | PBJ | proxy | none | negative (b=-0.387, p=0.0239) | none (b=-0.097, p=0.332) | negative (b=-0.167, p=0.0255) | none (b=0.001, p=0.987) |
| ASHR | FTXG | foreign | none | none | none (b=0.042, p=0.375) | none (b=-0.035, p=0.32) | none (b=-0.016, p=0.796) |
| ASHR | FTXG | proxy | none | none | none (b=-0.099, p=0.324) | negative (b=-0.144, p=0.017) | none (b=-0.018, p=0.804) |
| ASHR | MOO | foreign | none | none (b=-0.037, p=0.644) | none (b=-0.084, p=0.141) | none (b=-0.053, p=0.346) | none (b=0.024, p=0.734) |
| ASHR | MOO | proxy | none | none (b=-0.398, p=0.119) | none (b=-0.170, p=0.156) | negative (b=-0.183, p=0.00985) | none (b=-0.036, p=0.658) |
| ASHR | OIH | foreign | none | none (b=-0.029, p=0.472) | negative (b=-0.043, p=0.0475) | none (b=-0.002, p=0.898) | none (b=0.022, p=0.53) |
| ASHR | OIH | proxy | none | none (b=0.011, p=0.915) | none (b=-0.039, p=0.328) | negative (b=-0.063, p=0.00619) | none (b=0.032, p=0.396) |
| ASHR | PICK | foreign | none | none (b=-0.018, p=0.564) | negative (b=-0.070, p=0.0377) | none (b=0.011, p=0.78) | none (b=0.013, p=0.798) |
| ASHR | PICK | proxy | none | none (b=-0.160, p=0.0923) | none (b=-0.060, p=0.358) | negative (b=-0.145, p=0.0148) | none (b=0.036, p=0.526) |
| ASHR | COPX | foreign | none | none (b=0.018, p=0.591) | none (b=-0.012, p=0.612) | none (b=-0.043, p=0.147) | none (b=0.009, p=0.791) |
| ASHR | COPX | proxy | none | none (b=-0.049, p=0.525) | none (b=-0.042, p=0.326) | negative (b=-0.133, p=0.00801) | none (b=0.024, p=0.528) |
| ASHR | XLI | foreign | none | none (b=-0.022, p=0.729) | negative (b=-0.109, p=0.0284) | none (b=-0.048, p=0.219) | none (b=-0.033, p=0.519) |
| ASHR | XLI | proxy | none | none (b=-0.218, p=0.203) | negative (b=-0.190, p=0.0456) | negative (b=-0.153, p=0.0118) | none (b=0.002, p=0.979) |
| ASHR | ITA | foreign | none | none (b=-0.046, p=0.294) | none (b=-0.076, p=0.102) | none (b=-0.054, p=0.219) | none (b=0.013, p=0.762) |
| ASHR | ITA | proxy | none | none (b=-0.122, p=0.342) | none (b=-0.156, p=0.058) | negative (b=-0.113, p=0.0476) | none (b=0.090, p=0.0758) |
| ASHR | IYT | foreign | none | none (b=-0.042, p=0.385) | negative (b=-0.135, p=0.000574) | none (b=-0.060, p=0.228) | none (b=-0.048, p=0.22) |
| ASHR | IYT | proxy | none | none (b=-0.122, p=0.424) | none (b=-0.148, p=0.0504) | negative (b=-0.179, p=0.00434) | none (b=-0.050, p=0.302) |
| ASHR | XLF | foreign | none | none (b=-0.055, p=0.394) | negative (b=-0.133, p=0.0031) | none (b=-0.034, p=0.329) | none (b=0.028, p=0.679) |
| ASHR | XLF | proxy | none | none (b=-0.124, p=0.377) | none (b=-0.142, p=0.0921) | negative (b=-0.149, p=0.00287) | none (b=0.048, p=0.505) |
| ASHR | KRE | foreign | none | none (b=-0.003, p=0.92) | negative (b=-0.064, p=0.0255) | none (b=0.002, p=0.905) | none (b=0.033, p=0.276) |
| ASHR | KRE | proxy | none | none (b=0.017, p=0.859) | none (b=-0.075, p=0.166) | negative (b=-0.098, p=0.00963) | none (b=0.006, p=0.879) |
| ASHR | KBE | foreign | none | none (b=-0.021, p=0.6) | negative (b=-0.072, p=0.0225) | none (b=0.001, p=0.963) | none (b=0.034, p=0.352) |
| ASHR | KBE | proxy | none | none (b=0.023, p=0.835) | none (b=-0.092, p=0.116) | negative (b=-0.114, p=0.00505) | none (b=-0.001, p=0.991) |
| ASHR | XLP | foreign | none | none (b=-0.069, p=0.452) | none (b=-0.106, p=0.0974) | none (b=-0.078, p=0.195) | none (b=-0.054, p=0.459) |
| ASHR | XLP | proxy | none | negative (b=-0.483, p=0.0336) | none (b=-0.109, p=0.318) | negative (b=-0.154, p=0.0399) | none (b=-0.067, p=0.492) |
| FXI | DRIV | foreign | none | none | negative (b=-0.213, p=0.0259) | none (b=-0.034, p=0.46) | none (b=-0.051, p=0.206) |
| FXI | DRIV | proxy | none | none | negative (b=-0.306, p=0.0199) | none (b=-0.012, p=0.843) | negative (b=-0.178, p=0.0034) |
| FXI | IBB | foreign | none (b=-0.049, p=0.126) | none (b=-0.019, p=0.437) | none (b=-0.047, p=0.107) | none (b=-0.010, p=0.766) | none (b=-0.038, p=0.408) |
| FXI | IBB | proxy | negative (b=-0.283, p=0.000196) | none (b=-0.040, p=0.342) | negative (b=-0.112, p=0.0169) | none (b=-0.033, p=0.525) | none (b=-0.135, p=0.0633) |
| FXI | XBI | foreign | none (b=-0.043, p=0.168) | none (b=-0.009, p=0.597) | none (b=-0.033, p=0.141) | none (b=-0.005, p=0.784) | none (b=-0.041, p=0.201) |
| FXI | XBI | proxy | negative (b=-0.262, p=0.000405) | none (b=-0.024, p=0.437) | negative (b=-0.072, p=0.0423) | none (b=-0.012, p=0.717) | negative (b=-0.109, p=0.0427) |
| FXI | OIH | foreign | none (b=-0.048, p=0.0526) | none (b=-0.027, p=0.441) | negative (b=-0.043, p=0.0475) | none (b=-0.002, p=0.898) | none (b=0.022, p=0.53) |
| FXI | OIH | proxy | negative (b=-0.234, p=3.15e-06) | none (b=-0.057, p=0.308) | none (b=-0.040, p=0.288) | none (b=-0.029, p=0.232) | none (b=-0.045, p=0.372) |
| FXI | TAN | foreign | none (b=-0.038, p=0.144) | none (b=0.003, p=0.817) | none (b=-0.021, p=0.445) | none (b=-0.022, p=0.285) | none (b=-0.014, p=0.618) |
| FXI | TAN | proxy | negative (b=-0.148, p=0.00624) | none (b=-0.006, p=0.815) | none (b=-0.017, p=0.714) | none (b=0.014, p=0.707) | negative (b=-0.092, p=0.0399) |
| FXI | XME | foreign | none (b=-0.031, p=0.205) | none (b=0.005, p=0.868) | none (b=-0.026, p=0.233) | none (b=0.008, p=0.749) | none (b=-0.010, p=0.754) |
| FXI | XME | proxy | negative (b=-0.194, p=0.000156) | none (b=-0.055, p=0.207) | none (b=0.008, p=0.831) | none (b=-0.009, p=0.849) | none (b=-0.070, p=0.175) |
| EWH | XLE | foreign | negative (b=-0.057, p=0.0224) | none (b=-0.021, p=0.588) | negative (b=-0.071, p=0.044) | none (b=-0.007, p=0.818) | none (b=0.060, p=0.283) |
| EWH | XLE | proxy | negative (b=-0.166, p=8.46e-06) | none (b=-0.065, p=0.166) | negative (b=-0.078, p=0.0499) | none (b=-0.034, p=0.345) | none (b=0.008, p=0.883) |
| EWH | OIH | foreign | none (b=-0.031, p=0.0954) | none (b=-0.027, p=0.441) | negative (b=-0.043, p=0.0475) | none (b=-0.002, p=0.898) | none (b=0.022, p=0.53) |
| EWH | OIH | proxy | negative (b=-0.123, p=1.38e-05) | none (b=-0.056, p=0.144) | none (b=-0.040, p=0.115) | none (b=0.000, p=0.987) | none (b=-0.002, p=0.948) |
| EWH | XME | foreign | none (b=-0.031, p=0.205) | none (b=0.005, p=0.868) | none (b=-0.026, p=0.233) | none (b=0.008, p=0.749) | none (b=-0.010, p=0.754) |
| EWH | XME | proxy | negative (b=-0.140, p=0.000267) | none (b=-0.014, p=0.639) | none (b=0.003, p=0.918) | none (b=0.023, p=0.456) | none (b=-0.041, p=0.305) |
| FXI | SMH | foreign | none (b=-0.046, p=0.144) | none (b=0.000, p=0.994) | none (b=-0.047, p=0.196) | none (b=-0.015, p=0.628) | negative (b=-0.056, p=0.0328) |
| FXI | SMH | proxy | negative (b=-0.170, p=0.0169) | none (b=0.005, p=0.946) | negative (b=-0.129, p=0.0288) | none (b=-0.038, p=0.47) | negative (b=-0.130, p=0.000588) |
| FXI | SOXX | foreign | none (b=-0.038, p=0.19) | none (b=-0.012, p=0.776) | none (b=-0.041, p=0.25) | none (b=-0.013, p=0.662) | none (b=-0.048, p=0.0551) |
| FXI | SOXX | proxy | negative (b=-0.169, p=0.00433) | none (b=-0.042, p=0.531) | none (b=-0.093, p=0.101) | none (b=-0.045, p=0.413) | negative (b=-0.126, p=0.000574) |
| FXI | CARZ | foreign | none (b=-0.037, p=0.594) | none (b=0.013, p=0.72) | none (b=-0.125, p=0.0507) | none (b=-0.046, p=0.347) | none (b=-0.055, p=0.113) |
| FXI | CARZ | proxy | none (b=-0.282, p=0.119) | none (b=-0.029, p=0.626) | none (b=-0.182, p=0.135) | none (b=-0.115, p=0.226) | negative (b=-0.156, p=0.00309) |
| FXI | PBJ | foreign | none (b=0.027, p=0.622) | none (b=-0.092, p=0.0524) | none (b=-0.096, p=0.0887) | none (b=-0.074, p=0.201) | none (b=-0.000, p=0.995) |
| FXI | PBJ | proxy | none (b=-0.130, p=0.329) | none (b=-0.163, p=0.0584) | none (b=-0.125, p=0.19) | none (b=-0.167, p=0.0699) | none (b=-0.092, p=0.4) |
| FXI | FTXG | foreign | none | none | none (b=0.042, p=0.375) | none (b=-0.035, p=0.32) | none (b=-0.016, p=0.796) |
| FXI | FTXG | proxy | none | none | positive (b=0.199, p=0.0221) | none (b=-0.134, p=0.0544) | none (b=-0.097, p=0.351) |
| FXI | IGV | foreign | none (b=-0.054, p=0.11) | none (b=-0.002, p=0.953) | none (b=-0.057, p=0.122) | none (b=-0.024, p=0.387) | none (b=-0.047, p=0.188) |
| FXI | IGV | proxy | negative (b=-0.240, p=0.00296) | none (b=-0.064, p=0.296) | negative (b=-0.131, p=0.0304) | none (b=-0.089, p=0.128) | negative (b=-0.113, p=0.0319) |
| FXI | SKYY | foreign | none (b=0.023, p=0.604) | none (b=0.016, p=0.645) | negative (b=-0.082, p=0.0452) | none (b=-0.022, p=0.424) | none (b=-0.052, p=0.117) |
| FXI | SKYY | proxy | none (b=0.009, p=0.928) | none (b=-0.043, p=0.48) | negative (b=-0.205, p=0.00275) | none (b=-0.016, p=0.748) | negative (b=-0.128, p=0.0109) |
| FXI | HACK | foreign | none | none (b=0.074, p=0.161) | none (b=-0.059, p=0.119) | none (b=-0.029, p=0.371) | none (b=-0.031, p=0.391) |
| FXI | HACK | proxy | none | none (b=0.134, p=0.161) | negative (b=-0.138, p=0.034) | none (b=-0.027, p=0.641) | none (b=-0.101, p=0.0606) |
| FXI | ICLN | foreign | none (b=-0.032, p=0.338) | none (b=0.029, p=0.372) | none (b=-0.004, p=0.924) | none (b=-0.057, p=0.0975) | none (b=0.016, p=0.695) |
| FXI | ICLN | proxy | none (b=-0.081, p=0.272) | none (b=0.030, p=0.563) | none (b=0.004, p=0.957) | none (b=-0.030, p=0.583) | none (b=-0.063, p=0.347) |
| FXI | PICK | foreign | none (b=-0.031, p=0.494) | none (b=-0.020, p=0.447) | negative (b=-0.070, p=0.0377) | none (b=0.011, p=0.78) | none (b=0.013, p=0.798) |
| FXI | PICK | proxy | none (b=-0.035, p=0.672) | none (b=-0.091, p=0.0657) | none (b=-0.051, p=0.404) | none (b=-0.105, p=0.122) | none (b=-0.081, p=0.299) |
| FXI | COPX | foreign | none (b=0.026, p=0.288) | none (b=0.003, p=0.92) | none (b=-0.012, p=0.612) | none (b=-0.043, p=0.147) | none (b=0.009, p=0.791) |
| FXI | COPX | proxy | none (b=0.049, p=0.368) | none (b=-0.023, p=0.619) | none (b=-0.005, p=0.901) | none (b=-0.111, p=0.0556) | none (b=-0.038, p=0.473) |
| FXI | REMX | foreign | none (b=0.053, p=0.0629) | none (b=0.026, p=0.367) | none (b=0.015, p=0.701) | none (b=-0.051, p=0.113) | none (b=-0.029, p=0.464) |
| FXI | REMX | proxy | none (b=0.034, p=0.608) | none (b=-0.029, p=0.608) | none (b=0.010, p=0.89) | none (b=-0.088, p=0.108) | none (b=-0.093, p=0.092) |
| FXI | XLI | foreign | negative (b=-0.083, p=0.0142) | none (b=-0.014, p=0.781) | negative (b=-0.109, p=0.0284) | none (b=-0.048, p=0.219) | none (b=-0.033, p=0.519) |
| FXI | XLI | proxy | negative (b=-0.323, p=6.28e-05) | none (b=-0.097, p=0.219) | negative (b=-0.196, p=0.0192) | none (b=-0.134, p=0.0663) | none (b=-0.139, p=0.0742) |
| FXI | ITA | foreign | negative (b=-0.089, p=0.0232) | none (b=0.001, p=0.987) | none (b=-0.076, p=0.102) | none (b=-0.054, p=0.219) | none (b=0.013, p=0.762) |
| FXI | ITA | proxy | negative (b=-0.326, p=0.000312) | none (b=-0.054, p=0.41) | negative (b=-0.182, p=0.0166) | none (b=-0.096, p=0.155) | none (b=-0.011, p=0.871) |
| FXI | XAR | foreign | none (b=-0.019, p=0.802) | none (b=-0.019, p=0.584) | negative (b=-0.087, p=0.0415) | none (b=-0.035, p=0.269) | none (b=0.005, p=0.898) |
| FXI | XAR | proxy | none (b=-0.218, p=0.212) | none (b=-0.100, p=0.121) | negative (b=-0.191, p=0.00673) | none (b=-0.067, p=0.242) | none (b=-0.048, p=0.381) |
| FXI | XLY | foreign | none (b=-0.059, p=0.138) | none (b=-0.072, p=0.142) | negative (b=-0.129, p=0.0128) | none (b=-0.032, p=0.39) | none (b=-0.074, p=0.0751) |
| FXI | XLY | proxy | negative (b=-0.235, p=0.00458) | negative (b=-0.170, p=0.0338) | negative (b=-0.189, p=0.0356) | none (b=-0.049, p=0.487) | negative (b=-0.165, p=0.0107) |
| FXI | XRT | foreign | none (b=-0.006, p=0.841) | none (b=-0.076, p=0.0569) | negative (b=-0.082, p=0.0122) | none (b=-0.008, p=0.777) | none (b=-0.052, p=0.19) |
| FXI | XRT | proxy | none (b=-0.114, p=0.116) | negative (b=-0.184, p=0.00371) | none (b=-0.094, p=0.123) | none (b=-0.014, p=0.776) | negative (b=-0.171, p=0.00497) |
| EWH | SMH | foreign | none (b=-0.003, p=0.804) | none (b=0.000, p=0.994) | none (b=-0.047, p=0.196) | none (b=-0.015, p=0.628) | negative (b=-0.056, p=0.0328) |
| EWH | SMH | proxy | negative (b=-0.084, p=0.000401) | none (b=0.053, p=0.372) | none (b=-0.048, p=0.248) | none (b=-0.038, p=0.32) | negative (b=-0.100, p=0.000723) |
| EWH | SOXX | foreign | none (b=-0.016, p=0.393) | none (b=-0.012, p=0.776) | none (b=-0.041, p=0.25) | none (b=-0.013, p=0.662) | none (b=-0.048, p=0.0551) |
| EWH | SOXX | proxy | negative (b=-0.097, p=0.000403) | none (b=0.012, p=0.809) | none (b=-0.021, p=0.593) | none (b=-0.042, p=0.304) | negative (b=-0.089, p=0.00176) |
| EWH | CARZ | foreign | none (b=-0.037, p=0.594) | none (b=0.013, p=0.72) | none (b=-0.125, p=0.0507) | none (b=-0.046, p=0.347) | none (b=-0.055, p=0.113) |
| EWH | CARZ | proxy | none (b=-0.123, p=0.418) | none (b=0.030, p=0.605) | none (b=-0.129, p=0.0948) | none (b=-0.062, p=0.385) | none (b=-0.080, p=0.111) |
| EWH | DRIV | foreign | none | none | negative (b=-0.213, p=0.0259) | none (b=-0.034, p=0.46) | none (b=-0.051, p=0.206) |
| EWH | DRIV | proxy | none | none | none (b=-0.155, p=0.14) | none (b=0.001, p=0.986) | none (b=-0.081, p=0.0746) |
| EWH | MOO | foreign | none (b=-0.023, p=0.543) | none (b=-0.038, p=0.511) | none (b=-0.084, p=0.141) | none (b=-0.053, p=0.346) | none (b=0.024, p=0.734) |
| EWH | MOO | proxy | negative (b=-0.151, p=0.0158) | none (b=0.009, p=0.904) | none (b=-0.105, p=0.102) | none (b=-0.098, p=0.136) | none (b=0.019, p=0.81) |
| EWH | IGV | foreign | none (b=-0.027, p=0.21) | none (b=-0.002, p=0.953) | none (b=-0.057, p=0.122) | none (b=-0.024, p=0.387) | none (b=-0.047, p=0.188) |
| EWH | IGV | proxy | negative (b=-0.132, p=0.000309) | none (b=0.002, p=0.974) | none (b=-0.047, p=0.307) | none (b=-0.092, p=0.0596) | negative (b=-0.096, p=0.0123) |
| EWH | SKYY | foreign | none (b=0.023, p=0.604) | none (b=0.016, p=0.645) | negative (b=-0.082, p=0.0452) | none (b=-0.022, p=0.424) | none (b=-0.052, p=0.117) |
| EWH | SKYY | proxy | none (b=0.056, p=0.486) | none (b=0.028, p=0.546) | none (b=-0.090, p=0.0765) | none (b=-0.048, p=0.196) | negative (b=-0.095, p=0.0127) |
| EWH | HACK | foreign | none | none (b=0.074, p=0.161) | none (b=-0.059, p=0.119) | none (b=-0.029, p=0.371) | none (b=-0.031, p=0.391) |
| EWH | HACK | proxy | none | none (b=0.151, p=0.0616) | none (b=-0.063, p=0.213) | none (b=-0.040, p=0.353) | negative (b=-0.080, p=0.0495) |
| EWH | IBB | foreign | none (b=-0.012, p=0.469) | none (b=-0.019, p=0.437) | none (b=-0.047, p=0.107) | none (b=-0.010, p=0.766) | none (b=-0.038, p=0.408) |
| EWH | IBB | proxy | negative (b=-0.109, p=0.000603) | none (b=0.028, p=0.406) | none (b=-0.044, p=0.181) | none (b=-0.046, p=0.263) | none (b=-0.056, p=0.276) |
| EWH | XBI | foreign | none (b=-0.043, p=0.168) | none (b=-0.009, p=0.597) | none (b=-0.033, p=0.141) | none (b=-0.005, p=0.784) | none (b=-0.041, p=0.201) |
| EWH | XBI | proxy | negative (b=-0.190, p=0.0008) | none (b=0.022, p=0.407) | none (b=-0.029, p=0.241) | none (b=-0.018, p=0.471) | none (b=-0.048, p=0.209) |
| EWH | TAN | foreign | none (b=-0.038, p=0.144) | none (b=0.003, p=0.817) | none (b=-0.021, p=0.445) | none (b=-0.022, p=0.285) | none (b=-0.014, p=0.618) |
| EWH | TAN | proxy | negative (b=-0.103, p=0.0113) | none (b=0.013, p=0.56) | none (b=-0.001, p=0.985) | none (b=-0.022, p=0.367) | none (b=-0.033, p=0.32) |
| EWH | ICLN | foreign | none (b=-0.032, p=0.338) | none (b=0.029, p=0.372) | none (b=-0.004, p=0.924) | none (b=-0.057, p=0.0975) | none (b=0.016, p=0.695) |
| EWH | ICLN | proxy | none (b=-0.051, p=0.349) | none (b=0.039, p=0.374) | none (b=0.024, p=0.638) | none (b=-0.065, p=0.143) | none (b=0.006, p=0.909) |
| EWH | PICK | foreign | none (b=-0.031, p=0.494) | none (b=-0.020, p=0.447) | negative (b=-0.070, p=0.0377) | none (b=0.011, p=0.78) | none (b=0.013, p=0.798) |
| EWH | PICK | proxy | none (b=-0.059, p=0.365) | none (b=-0.040, p=0.293) | none (b=-0.047, p=0.242) | none (b=0.000, p=0.998) | none (b=0.009, p=0.877) |
| EWH | COPX | foreign | none (b=0.026, p=0.288) | none (b=0.003, p=0.92) | none (b=-0.012, p=0.612) | none (b=-0.043, p=0.147) | none (b=0.009, p=0.791) |
| EWH | COPX | proxy | none (b=0.050, p=0.247) | none (b=0.016, p=0.602) | none (b=-0.013, p=0.637) | none (b=-0.063, p=0.248) | none (b=0.004, p=0.913) |
| EWH | REMX | foreign | none (b=0.053, p=0.0629) | none (b=0.026, p=0.367) | none (b=0.015, p=0.701) | none (b=-0.051, p=0.113) | none (b=-0.029, p=0.464) |
| EWH | REMX | proxy | none (b=0.047, p=0.368) | none (b=0.020, p=0.618) | none (b=0.013, p=0.778) | none (b=-0.064, p=0.183) | none (b=-0.045, p=0.258) |
| EWH | XLI | foreign | none (b=-0.040, p=0.09) | none (b=-0.014, p=0.781) | negative (b=-0.109, p=0.0284) | none (b=-0.048, p=0.219) | none (b=-0.033, p=0.519) |
| EWH | XLI | proxy | negative (b=-0.200, p=8.74e-07) | none (b=0.020, p=0.768) | none (b=-0.090, p=0.0954) | none (b=-0.076, p=0.212) | none (b=-0.027, p=0.672) |
| EWH | ITA | foreign | negative (b=-0.089, p=0.0232) | none (b=0.001, p=0.987) | none (b=-0.076, p=0.102) | none (b=-0.054, p=0.219) | none (b=0.013, p=0.762) |
| EWH | ITA | proxy | negative (b=-0.225, p=0.00089) | none (b=0.030, p=0.593) | none (b=-0.077, p=0.126) | none (b=-0.051, p=0.425) | none (b=0.014, p=0.796) |
| EWH | XAR | foreign | none (b=-0.019, p=0.802) | none (b=-0.019, p=0.584) | negative (b=-0.087, p=0.0415) | none (b=-0.035, p=0.269) | none (b=0.005, p=0.898) |
| EWH | XAR | proxy | none (b=-0.094, p=0.397) | none (b=0.011, p=0.823) | none (b=-0.081, p=0.0923) | none (b=-0.021, p=0.658) | none (b=-0.003, p=0.95) |
| EWH | IYT | foreign | none (b=-0.050, p=0.0774) | none (b=-0.037, p=0.318) | negative (b=-0.135, p=0.000574) | none (b=-0.060, p=0.228) | none (b=-0.048, p=0.22) |
| EWH | IYT | proxy | negative (b=-0.129, p=0.00311) | none (b=-0.011, p=0.804) | negative (b=-0.098, p=0.0198) | none (b=-0.112, p=0.123) | none (b=-0.028, p=0.539) |
| EWH | XLF | foreign | none (b=-0.034, p=0.101) | none (b=-0.042, p=0.401) | negative (b=-0.133, p=0.0031) | none (b=-0.034, p=0.329) | none (b=0.028, p=0.679) |
| EWH | XLF | proxy | negative (b=-0.141, p=2.8e-06) | none (b=-0.021, p=0.713) | negative (b=-0.142, p=0.00436) | none (b=-0.050, p=0.299) | none (b=0.011, p=0.885) |
| EWH | KRE | foreign | none (b=-0.027, p=0.208) | none (b=-0.000, p=0.998) | negative (b=-0.064, p=0.0255) | none (b=0.002, p=0.905) | none (b=0.033, p=0.276) |
| EWH | KRE | proxy | negative (b=-0.118, p=0.000521) | none (b=0.017, p=0.682) | negative (b=-0.100, p=0.00237) | none (b=-0.034, p=0.354) | none (b=0.038, p=0.295) |
| EWH | KBE | foreign | none (b=-0.037, p=0.0855) | none (b=-0.007, p=0.833) | negative (b=-0.072, p=0.0225) | none (b=0.001, p=0.963) | none (b=0.034, p=0.352) |
| EWH | KBE | proxy | negative (b=-0.126, p=6.25e-05) | none (b=0.002, p=0.963) | negative (b=-0.104, p=0.00368) | none (b=-0.035, p=0.379) | none (b=0.035, p=0.398) |
| EWH | XLY | foreign | none (b=-0.017, p=0.533) | none (b=-0.072, p=0.142) | negative (b=-0.129, p=0.0128) | none (b=-0.032, p=0.39) | none (b=-0.074, p=0.0751) |
| EWH | XLY | proxy | negative (b=-0.139, p=0.00052) | none (b=0.010, p=0.872) | none (b=-0.071, p=0.235) | none (b=-0.036, p=0.434) | none (b=-0.092, p=0.0561) |
| EWH | XRT | foreign | none (b=-0.006, p=0.841) | none (b=-0.076, p=0.0569) | negative (b=-0.082, p=0.0122) | none (b=-0.008, p=0.777) | none (b=-0.052, p=0.19) |
| EWH | XRT | proxy | none (b=-0.095, p=0.0525) | none (b=-0.037, p=0.454) | none (b=-0.058, p=0.139) | none (b=-0.012, p=0.728) | none (b=-0.071, p=0.127) |
| ASHR | SMH | foreign | none | none (b=0.001, p=0.983) | none (b=-0.047, p=0.196) | none (b=-0.015, p=0.628) | negative (b=-0.056, p=0.0328) |
| ASHR | SMH | proxy | none | none (b=-0.060, p=0.701) | none (b=-0.119, p=0.0756) | none (b=-0.062, p=0.134) | none (b=-0.054, p=0.0735) |
| ASHR | SOXX | foreign | none | none (b=-0.012, p=0.806) | none (b=-0.041, p=0.25) | none (b=-0.013, p=0.662) | none (b=-0.048, p=0.0551) |
| ASHR | SOXX | proxy | none | none (b=-0.057, p=0.682) | none (b=-0.093, p=0.142) | none (b=-0.072, p=0.096) | none (b=-0.045, p=0.118) |
| ASHR | CARZ | foreign | none | none (b=0.014, p=0.733) | none (b=-0.125, p=0.0507) | none (b=-0.046, p=0.347) | none (b=-0.055, p=0.113) |
| ASHR | CARZ | proxy | none | none (b=-0.236, p=0.155) | none (b=-0.211, p=0.0772) | none (b=-0.092, p=0.203) | none (b=-0.054, p=0.197) |
| ASHR | DRIV | foreign | none | none | negative (b=-0.213, p=0.0259) | none (b=-0.034, p=0.46) | none (b=-0.051, p=0.206) |
| ASHR | DRIV | proxy | none | none | negative (b=-0.389, p=0.0256) | none (b=-0.027, p=0.616) | none (b=-0.080, p=0.0863) |
| ASHR | IGV | foreign | none | none (b=0.002, p=0.957) | none (b=-0.057, p=0.122) | none (b=-0.024, p=0.387) | none (b=-0.047, p=0.188) |
| ASHR | IGV | proxy | none | none (b=-0.015, p=0.905) | none (b=-0.114, p=0.123) | none (b=-0.094, p=0.0546) | none (b=-0.075, p=0.0809) |
| ASHR | SKYY | foreign | none | none (b=0.019, p=0.637) | negative (b=-0.082, p=0.0452) | none (b=-0.022, p=0.424) | none (b=-0.052, p=0.117) |
| ASHR | SKYY | proxy | none | none (b=-0.033, p=0.796) | negative (b=-0.169, p=0.0466) | none (b=-0.036, p=0.332) | none (b=-0.076, p=0.0595) |
| ASHR | HACK | foreign | none | none (b=0.074, p=0.161) | none (b=-0.059, p=0.119) | none (b=-0.029, p=0.371) | none (b=-0.031, p=0.391) |
| ASHR | HACK | proxy | none | none (b=0.121, p=0.485) | none (b=-0.128, p=0.0753) | none (b=-0.057, p=0.221) | none (b=-0.071, p=0.102) |
| ASHR | IBB | foreign | none | none (b=-0.005, p=0.854) | none (b=-0.047, p=0.107) | none (b=-0.010, p=0.766) | none (b=-0.038, p=0.408) |
| ASHR | IBB | proxy | none | none (b=-0.069, p=0.356) | none (b=-0.103, p=0.0689) | none (b=-0.038, p=0.394) | none (b=-0.080, p=0.12) |
| ASHR | XBI | foreign | none | none (b=0.002, p=0.933) | none (b=-0.033, p=0.141) | none (b=-0.005, p=0.784) | none (b=-0.041, p=0.201) |
| ASHR | XBI | proxy | none | none (b=-0.020, p=0.717) | none (b=-0.070, p=0.0932) | none (b=-0.020, p=0.498) | none (b=-0.048, p=0.201) |
| ASHR | IHI | foreign | none | none (b=-0.090, p=0.11) | negative (b=-0.100, p=0.0368) | none (b=-0.026, p=0.446) | none (b=-0.079, p=0.0971) |
| ASHR | IHI | proxy | none | negative (b=-0.303, p=0.0448) | negative (b=-0.239, p=0.0117) | none (b=-0.102, p=0.0557) | none (b=-0.116, p=0.0515) |
| ASHR | TAN | foreign | none | none (b=-0.017, p=0.42) | none (b=-0.021, p=0.445) | none (b=-0.022, p=0.285) | none (b=-0.014, p=0.618) |
| ASHR | TAN | proxy | none | none (b=-0.064, p=0.358) | none (b=-0.035, p=0.507) | none (b=-0.002, p=0.932) | negative (b=-0.084, p=0.00605) |
| ASHR | ICLN | foreign | none | none (b=0.023, p=0.566) | none (b=-0.004, p=0.924) | none (b=-0.057, p=0.0975) | none (b=0.016, p=0.695) |
| ASHR | ICLN | proxy | none | none (b=-0.066, p=0.586) | none (b=-0.033, p=0.66) | none (b=-0.045, p=0.363) | none (b=-0.068, p=0.132) |
| ASHR | XME | foreign | none | none (b=-0.002, p=0.961) | none (b=-0.026, p=0.233) | none (b=0.008, p=0.749) | none (b=-0.010, p=0.754) |
| ASHR | XME | proxy | none | none (b=-0.098, p=0.243) | none (b=-0.027, p=0.491) | none (b=-0.041, p=0.26) | none (b=0.015, p=0.69) |
| ASHR | REMX | foreign | none | none (b=0.022, p=0.53) | none (b=0.015, p=0.701) | none (b=-0.051, p=0.113) | none (b=-0.029, p=0.464) |
| ASHR | REMX | proxy | none | none (b=-0.133, p=0.209) | none (b=0.008, p=0.922) | none (b=-0.080, p=0.0901) | none (b=-0.066, p=0.195) |
| ASHR | XAR | foreign | none | none (b=-0.033, p=0.435) | negative (b=-0.087, p=0.0415) | none (b=-0.035, p=0.269) | none (b=0.005, p=0.898) |
| ASHR | XAR | proxy | none | none (b=-0.195, p=0.125) | negative (b=-0.174, p=0.0254) | none (b=-0.078, p=0.105) | none (b=0.049, p=0.225) |
| ASHR | XLY | foreign | none | none (b=-0.061, p=0.301) | negative (b=-0.129, p=0.0128) | none (b=-0.032, p=0.39) | none (b=-0.074, p=0.0751) |
| ASHR | XLY | proxy | none | none (b=-0.282, p=0.121) | none (b=-0.175, p=0.0921) | none (b=-0.076, p=0.153) | none (b=-0.063, p=0.2) |
| ASHR | XRT | foreign | none | none (b=-0.072, p=0.13) | negative (b=-0.082, p=0.0122) | none (b=-0.008, p=0.777) | none (b=-0.052, p=0.19) |
| ASHR | XRT | proxy | none | none (b=-0.197, p=0.12) | none (b=-0.066, p=0.301) | none (b=-0.045, p=0.251) | none (b=-0.070, p=0.142) |

### India

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| INDA | FTXG | foreign | none | none | positive (b=0.174, p=0.0434) | negative (b=-0.111, p=0.0222) | none (b=0.033, p=0.305) |
| INDA | FTXG | proxy | none | none | positive (b=0.413, p=0.0352) | negative (b=-0.246, p=0.00393) | none (b=-0.056, p=0.316) |
| INDA | XLP | foreign | none (b=0.114, p=0.363) | none (b=0.039, p=0.526) | none (b=0.007, p=0.909) | negative (b=-0.204, p=0.0319) | none (b=0.006, p=0.867) |
| INDA | XLP | proxy | none (b=0.406, p=0.162) | none (b=-0.099, p=0.362) | none (b=-0.109, p=0.36) | negative (b=-0.321, p=0.00736) | none (b=-0.091, p=0.163) |
| EPI | FTXG | foreign | none | none | positive (b=0.174, p=0.0434) | negative (b=-0.111, p=0.0222) | none (b=0.033, p=0.305) |
| EPI | FTXG | proxy | none | none | none (b=0.338, p=0.0555) | negative (b=-0.209, p=0.00501) | none (b=-0.078, p=0.197) |
| EPI | XLP | foreign | positive (b=0.330, p=0.00036) | none (b=0.039, p=0.526) | none (b=0.007, p=0.909) | negative (b=-0.204, p=0.0319) | none (b=0.006, p=0.867) |
| EPI | XLP | proxy | none (b=-0.191, p=0.251) | none (b=-0.116, p=0.326) | none (b=-0.115, p=0.26) | negative (b=-0.298, p=0.011) | none (b=-0.122, p=0.0703) |
| EPI | SMH | foreign | positive (b=0.225, p=2.37e-08) | none (b=0.059, p=0.0827) | none (b=0.004, p=0.903) | none (b=-0.014, p=0.675) | none (b=0.005, p=0.715) |
| EPI | SMH | proxy | none (b=-0.091, p=0.187) | none (b=0.073, p=0.402) | none (b=-0.088, p=0.0844) | none (b=-0.093, p=0.0832) | none (b=-0.017, p=0.555) |
| EPI | SOXX | foreign | positive (b=0.187, p=1.16e-06) | none (b=0.062, p=0.0594) | none (b=0.009, p=0.752) | none (b=-0.010, p=0.751) | none (b=0.013, p=0.38) |
| EPI | SOXX | proxy | negative (b=-0.123, p=0.0262) | none (b=0.026, p=0.717) | none (b=-0.059, p=0.204) | none (b=-0.101, p=0.0672) | none (b=-0.004, p=0.902) |
| EPI | PBJ | foreign | positive (b=0.306, p=2.42e-06) | none (b=0.024, p=0.676) | none (b=-0.003, p=0.959) | none (b=-0.151, p=0.14) | none (b=0.025, p=0.446) |
| EPI | PBJ | proxy | none (b=-0.090, p=0.458) | none (b=-0.093, p=0.382) | none (b=-0.103, p=0.2) | none (b=-0.199, p=0.09) | none (b=-0.101, p=0.13) |
| EPI | MOO | foreign | positive (b=0.207, p=4.85e-06) | none (b=0.101, p=0.111) | none (b=0.018, p=0.755) | none (b=-0.010, p=0.9) | none (b=0.054, p=0.0773) |
| EPI | MOO | proxy | none (b=-0.113, p=0.109) | none (b=-0.062, p=0.581) | negative (b=-0.228, p=0.00643) | none (b=-0.139, p=0.179) | none (b=-0.053, p=0.433) |
| EPI | IGV | foreign | positive (b=0.179, p=0.000135) | none (b=0.032, p=0.451) | none (b=0.005, p=0.857) | none (b=-0.005, p=0.87) | none (b=-0.008, p=0.678) |
| EPI | IGV | proxy | negative (b=-0.194, p=0.00817) | none (b=-0.158, p=0.0595) | none (b=-0.079, p=0.142) | none (b=-0.122, p=0.0737) | none (b=-0.055, p=0.112) |
| EPI | IBB | foreign | positive (b=0.249, p=2.76e-07) | none (b=0.022, p=0.444) | none (b=-0.024, p=0.336) | none (b=-0.029, p=0.486) | none (b=-0.010, p=0.684) |
| EPI | IBB | proxy | negative (b=-0.196, p=0.00883) | none (b=0.013, p=0.809) | negative (b=-0.114, p=0.00376) | none (b=-0.098, p=0.125) | none (b=-0.069, p=0.129) |
| EPI | IHI | foreign | positive (b=0.288, p=6.13e-05) | none (b=0.010, p=0.856) | none (b=-0.028, p=0.541) | none (b=-0.004, p=0.942) | none (b=0.039, p=0.123) |
| EPI | IHI | proxy | none (b=-0.108, p=0.321) | negative (b=-0.204, p=0.0479) | negative (b=-0.169, p=0.026) | none (b=-0.134, p=0.0754) | none (b=-0.076, p=0.133) |
| EPI | XLE | foreign | positive (b=0.102, p=0.024) | none (b=0.019, p=0.601) | none (b=-0.054, p=0.0913) | none (b=0.014, p=0.722) | none (b=0.035, p=0.164) |
| EPI | XLE | proxy | negative (b=-0.290, p=1.35e-06) | none (b=-0.093, p=0.186) | negative (b=-0.175, p=0.0017) | none (b=-0.022, p=0.643) | none (b=-0.012, p=0.813) |
| EPI | OIH | foreign | positive (b=0.102, p=0.00184) | none (b=0.001, p=0.974) | none (b=-0.031, p=0.119) | none (b=0.024, p=0.305) | none (b=0.014, p=0.52) |
| EPI | OIH | proxy | negative (b=-0.209, p=2.75e-05) | none (b=-0.083, p=0.122) | negative (b=-0.084, p=0.018) | none (b=0.014, p=0.628) | none (b=-0.005, p=0.908) |
| EPI | XRT | foreign | positive (b=0.272, p=1.29e-11) | none (b=0.013, p=0.762) | none (b=0.001, p=0.958) | none (b=0.025, p=0.49) | none (b=0.030, p=0.135) |
| EPI | XRT | proxy | none (b=-0.051, p=0.413) | none (b=-0.086, p=0.284) | none (b=-0.069, p=0.133) | none (b=-0.016, p=0.751) | none (b=-0.045, p=0.292) |
| INDA | SMH | foreign | none (b=0.016, p=0.817) | none (b=0.059, p=0.0827) | none (b=0.004, p=0.903) | none (b=-0.014, p=0.675) | none (b=0.005, p=0.715) |
| INDA | SMH | proxy | none (b=0.204, p=0.0715) | none (b=0.016, p=0.78) | none (b=-0.085, p=0.129) | none (b=-0.101, p=0.0983) | none (b=-0.024, p=0.384) |
| INDA | SOXX | foreign | none (b=0.005, p=0.933) | none (b=0.062, p=0.0594) | none (b=0.009, p=0.752) | none (b=-0.010, p=0.751) | none (b=0.013, p=0.38) |
| INDA | SOXX | proxy | none (b=0.145, p=0.142) | none (b=-0.007, p=0.898) | none (b=-0.058, p=0.261) | none (b=-0.111, p=0.088) | none (b=-0.012, p=0.676) |
| INDA | CARZ | foreign | none (b=0.042, p=0.583) | none (b=-0.015, p=0.728) | none (b=0.030, p=0.614) | none (b=0.027, p=0.602) | none (b=0.031, p=0.146) |
| INDA | CARZ | proxy | none (b=0.082, p=0.643) | none (b=-0.116, p=0.0864) | none (b=-0.189, p=0.0662) | none (b=-0.127, p=0.261) | none (b=-0.004, p=0.933) |
| INDA | DRIV | foreign | none | none | none (b=-0.056, p=0.428) | none (b=-0.005, p=0.939) | none (b=0.011, p=0.561) |
| INDA | DRIV | proxy | none | none | none (b=-0.223, p=0.102) | none (b=-0.014, p=0.87) | none (b=-0.055, p=0.218) |
| INDA | PBJ | foreign | none (b=-0.023, p=0.858) | none (b=0.024, p=0.676) | none (b=-0.003, p=0.959) | none (b=-0.151, p=0.14) | none (b=0.025, p=0.446) |
| INDA | PBJ | proxy | none (b=0.181, p=0.39) | none (b=-0.027, p=0.784) | none (b=-0.094, p=0.301) | none (b=-0.211, p=0.0901) | none (b=-0.074, p=0.234) |
| INDA | MOO | foreign | none (b=-0.052, p=0.575) | none (b=0.101, p=0.111) | none (b=0.018, p=0.755) | none (b=-0.010, p=0.9) | none (b=0.054, p=0.0773) |
| INDA | MOO | proxy | none (b=0.177, p=0.301) | none (b=-0.104, p=0.306) | negative (b=-0.235, p=0.00952) | none (b=-0.168, p=0.145) | none (b=-0.062, p=0.328) |
| INDA | IGV | foreign | none (b=-0.028, p=0.702) | none (b=0.032, p=0.451) | none (b=0.005, p=0.857) | none (b=-0.005, p=0.87) | none (b=-0.008, p=0.678) |
| INDA | IGV | proxy | none (b=0.054, p=0.671) | none (b=-0.109, p=0.114) | none (b=-0.071, p=0.213) | none (b=-0.133, p=0.107) | none (b=-0.052, p=0.117) |
| INDA | SKYY | foreign | none (b=-0.029, p=0.665) | none (b=0.058, p=0.158) | none (b=-0.027, p=0.451) | none (b=0.007, p=0.825) | none (b=0.015, p=0.39) |
| INDA | SKYY | proxy | none (b=0.127, p=0.285) | none (b=-0.021, p=0.753) | negative (b=-0.146, p=0.026) | none (b=-0.048, p=0.39) | none (b=-0.025, p=0.45) |
| INDA | HACK | foreign | none | none (b=0.026, p=0.559) | none (b=-0.036, p=0.24) | none (b=0.011, p=0.83) | none (b=0.009, p=0.667) |
| INDA | HACK | proxy | none | none (b=0.004, p=0.962) | negative (b=-0.132, p=0.0325) | none (b=-0.040, p=0.602) | none (b=-0.029, p=0.417) |
| INDA | IBB | foreign | none (b=-0.046, p=0.552) | none (b=0.022, p=0.444) | none (b=-0.024, p=0.336) | none (b=-0.029, p=0.486) | none (b=-0.010, p=0.684) |
| INDA | IBB | proxy | none (b=0.026, p=0.826) | none (b=-0.006, p=0.885) | negative (b=-0.109, p=0.00825) | none (b=-0.103, p=0.128) | none (b=-0.053, p=0.211) |
| INDA | XBI | foreign | none (b=-0.041, p=0.498) | none (b=0.017, p=0.44) | none (b=-0.014, p=0.456) | none (b=0.021, p=0.363) | none (b=-0.026, p=0.155) |
| INDA | XBI | proxy | none (b=0.040, p=0.679) | none (b=-0.000, p=0.991) | negative (b=-0.066, p=0.0204) | none (b=-0.027, p=0.463) | none (b=-0.038, p=0.205) |
| INDA | IHI | foreign | none (b=-0.011, p=0.915) | none (b=0.010, p=0.856) | none (b=-0.028, p=0.541) | none (b=-0.004, p=0.942) | none (b=0.039, p=0.123) |
| INDA | IHI | proxy | none (b=0.146, p=0.405) | none (b=-0.151, p=0.0714) | negative (b=-0.167, p=0.0408) | none (b=-0.143, p=0.0774) | none (b=-0.051, p=0.298) |
| INDA | XLE | foreign | none (b=-0.019, p=0.803) | none (b=0.019, p=0.601) | none (b=-0.054, p=0.0913) | none (b=0.014, p=0.722) | none (b=0.035, p=0.164) |
| INDA | XLE | proxy | none (b=0.101, p=0.48) | none (b=-0.109, p=0.0985) | negative (b=-0.176, p=0.00173) | none (b=-0.046, p=0.376) | none (b=-0.027, p=0.547) |
| INDA | OIH | foreign | none (b=-0.014, p=0.807) | none (b=0.001, p=0.974) | none (b=-0.031, p=0.119) | none (b=0.024, p=0.305) | none (b=0.014, p=0.52) |
| INDA | OIH | proxy | none (b=0.007, p=0.95) | negative (b=-0.100, p=0.0496) | negative (b=-0.092, p=0.00894) | none (b=-0.001, p=0.978) | none (b=-0.020, p=0.567) |
| INDA | TAN | foreign | none (b=0.022, p=0.574) | none (b=0.027, p=0.0898) | none (b=0.002, p=0.914) | none (b=0.020, p=0.351) | none (b=0.024, p=0.116) |
| INDA | TAN | proxy | none (b=0.140, p=0.0529) | none (b=0.008, p=0.777) | none (b=-0.048, p=0.217) | none (b=0.017, p=0.59) | none (b=-0.016, p=0.528) |
| INDA | ICLN | foreign | none (b=0.041, p=0.522) | positive (b=0.070, p=0.0279) | none (b=0.002, p=0.944) | none (b=0.015, p=0.722) | none (b=0.036, p=0.0891) |
| INDA | ICLN | proxy | none (b=0.153, p=0.158) | none (b=0.002, p=0.976) | none (b=-0.114, p=0.0698) | none (b=-0.024, p=0.749) | none (b=-0.021, p=0.572) |
| INDA | XME | foreign | none (b=-0.003, p=0.956) | none (b=0.022, p=0.376) | none (b=0.005, p=0.781) | none (b=-0.008, p=0.831) | none (b=0.006, p=0.714) |
| INDA | XME | proxy | none (b=0.098, p=0.334) | none (b=-0.067, p=0.106) | none (b=-0.017, p=0.582) | none (b=-0.021, p=0.602) | none (b=-0.032, p=0.292) |
| INDA | PICK | foreign | none (b=0.014, p=0.747) | none (b=-0.009, p=0.774) | none (b=0.012, p=0.666) | none (b=0.036, p=0.59) | none (b=0.009, p=0.673) |
| INDA | PICK | proxy | none (b=0.008, p=0.925) | negative (b=-0.151, p=0.00678) | none (b=-0.082, p=0.0935) | none (b=-0.071, p=0.467) | none (b=-0.040, p=0.413) |
| INDA | COPX | foreign | none (b=-0.017, p=0.753) | none (b=0.008, p=0.778) | none (b=0.016, p=0.433) | none (b=0.069, p=0.0863) | none (b=0.014, p=0.389) |
| INDA | COPX | proxy | none (b=0.057, p=0.612) | none (b=-0.089, p=0.0618) | none (b=-0.067, p=0.0515) | none (b=-0.070, p=0.431) | none (b=-0.008, p=0.815) |
| INDA | REMX | foreign | none (b=-0.014, p=0.784) | none (b=0.070, p=0.0548) | none (b=0.005, p=0.883) | none (b=0.017, p=0.683) | none (b=-0.004, p=0.763) |
| INDA | REMX | proxy | none (b=0.146, p=0.108) | none (b=-0.047, p=0.458) | none (b=-0.076, p=0.218) | none (b=-0.100, p=0.263) | none (b=-0.039, p=0.203) |
| INDA | XLI | foreign | none (b=-0.025, p=0.766) | none (b=0.047, p=0.362) | none (b=-0.038, p=0.382) | none (b=0.023, p=0.764) | none (b=0.060, p=0.1) |
| INDA | XLI | proxy | none (b=0.072, p=0.655) | none (b=-0.116, p=0.165) | negative (b=-0.236, p=0.00264) | none (b=-0.097, p=0.365) | none (b=0.032, p=0.623) |
| INDA | ITA | foreign | none (b=0.011, p=0.901) | none (b=0.043, p=0.358) | none (b=-0.025, p=0.516) | none (b=0.021, p=0.743) | none (b=0.027, p=0.262) |
| INDA | ITA | proxy | none (b=0.127, p=0.466) | none (b=-0.078, p=0.37) | negative (b=-0.184, p=0.0072) | none (b=-0.115, p=0.317) | none (b=0.028, p=0.521) |
| INDA | XAR | foreign | none (b=0.082, p=0.329) | none (b=0.031, p=0.417) | none (b=-0.012, p=0.746) | none (b=0.017, p=0.721) | none (b=0.023, p=0.246) |
| INDA | XAR | proxy | positive (b=0.289, p=0.045) | none (b=-0.075, p=0.306) | negative (b=-0.179, p=0.00594) | none (b=-0.075, p=0.331) | none (b=-0.002, p=0.947) |
| INDA | IYT | foreign | none (b=-0.044, p=0.597) | none (b=0.018, p=0.675) | none (b=-0.024, p=0.478) | none (b=-0.006, p=0.937) | none (b=0.013, p=0.594) |
| INDA | IYT | proxy | none (b=0.069, p=0.616) | none (b=-0.104, p=0.132) | negative (b=-0.149, p=0.00901) | none (b=-0.206, p=0.143) | none (b=0.018, p=0.717) |
| INDA | XLF | foreign | none (b=-0.007, p=0.934) | none (b=0.062, p=0.228) | negative (b=-0.078, p=0.038) | none (b=-0.005, p=0.945) | none (b=0.016, p=0.607) |
| INDA | XLF | proxy | none (b=0.186, p=0.245) | none (b=-0.101, p=0.225) | negative (b=-0.284, p=8.93e-05) | none (b=-0.079, p=0.3) | none (b=-0.054, p=0.369) |
| INDA | KRE | foreign | none (b=-0.012, p=0.851) | none (b=0.018, p=0.635) | negative (b=-0.053, p=0.0398) | none (b=0.020, p=0.595) | none (b=0.031, p=0.0821) |
| INDA | KRE | proxy | none (b=0.099, p=0.426) | none (b=-0.046, p=0.469) | negative (b=-0.200, p=4.84e-05) | none (b=-0.051, p=0.335) | none (b=0.024, p=0.403) |
| INDA | KBE | foreign | none (b=-0.019, p=0.797) | none (b=0.024, p=0.539) | negative (b=-0.057, p=0.0423) | none (b=0.027, p=0.504) | none (b=0.028, p=0.126) |
| INDA | KBE | proxy | none (b=0.144, p=0.293) | none (b=-0.050, p=0.468) | negative (b=-0.213, p=6.26e-05) | none (b=-0.056, p=0.322) | none (b=0.011, p=0.734) |
| INDA | XLY | foreign | none (b=-0.020, p=0.851) | none (b=0.059, p=0.276) | none (b=-0.027, p=0.513) | none (b=0.035, p=0.451) | none (b=-0.012, p=0.587) |
| INDA | XLY | proxy | none (b=0.073, p=0.651) | none (b=-0.101, p=0.251) | none (b=-0.153, p=0.0593) | none (b=-0.037, p=0.604) | none (b=-0.079, p=0.0818) |
| INDA | XRT | foreign | none (b=0.022, p=0.81) | none (b=0.013, p=0.762) | none (b=0.001, p=0.958) | none (b=0.025, p=0.49) | none (b=0.030, p=0.135) |
| INDA | XRT | proxy | none (b=0.158, p=0.235) | none (b=-0.119, p=0.0808) | none (b=-0.069, p=0.182) | none (b=-0.017, p=0.762) | none (b=-0.038, p=0.348) |
| EPI | CARZ | foreign | none (b=0.007, p=0.934) | none (b=-0.015, p=0.728) | none (b=0.030, p=0.614) | none (b=0.027, p=0.602) | none (b=0.031, p=0.146) |
| EPI | CARZ | proxy | none (b=-0.167, p=0.281) | none (b=-0.089, p=0.251) | none (b=-0.152, p=0.106) | none (b=-0.100, p=0.283) | none (b=-0.012, p=0.802) |
| EPI | DRIV | foreign | none | none | none (b=-0.056, p=0.428) | none (b=-0.005, p=0.939) | none (b=0.011, p=0.561) |
| EPI | DRIV | proxy | none | none | none (b=-0.230, p=0.0647) | none (b=-0.022, p=0.764) | none (b=-0.052, p=0.274) |
| EPI | SKYY | foreign | none (b=0.010, p=0.846) | none (b=0.058, p=0.158) | none (b=-0.027, p=0.451) | none (b=0.007, p=0.825) | none (b=0.015, p=0.39) |
| EPI | SKYY | proxy | none (b=0.039, p=0.657) | none (b=-0.011, p=0.885) | negative (b=-0.157, p=0.0114) | none (b=-0.059, p=0.277) | none (b=-0.026, p=0.462) |
| EPI | HACK | foreign | none | none (b=0.026, p=0.559) | none (b=-0.036, p=0.24) | none (b=0.011, p=0.83) | none (b=0.009, p=0.667) |
| EPI | HACK | proxy | none | none (b=0.081, p=0.518) | negative (b=-0.140, p=0.0178) | none (b=-0.060, p=0.406) | none (b=-0.027, p=0.469) |
| EPI | XBI | foreign | positive (b=0.232, p=1.97e-08) | none (b=0.017, p=0.44) | none (b=-0.014, p=0.456) | none (b=0.021, p=0.363) | none (b=-0.026, p=0.155) |
| EPI | XBI | proxy | negative (b=-0.126, p=0.0367) | none (b=0.026, p=0.568) | negative (b=-0.066, p=0.0154) | none (b=-0.026, p=0.45) | none (b=-0.049, p=0.13) |
| EPI | TAN | foreign | positive (b=0.109, p=4.5e-05) | none (b=0.027, p=0.0898) | none (b=0.002, p=0.914) | none (b=0.020, p=0.351) | none (b=0.024, p=0.116) |
| EPI | TAN | proxy | none (b=-0.047, p=0.249) | none (b=0.018, p=0.593) | none (b=-0.034, p=0.352) | none (b=0.014, p=0.642) | none (b=-0.021, p=0.443) |
| EPI | ICLN | foreign | positive (b=0.129, p=0.00458) | positive (b=0.070, p=0.0279) | none (b=0.002, p=0.944) | none (b=0.015, p=0.722) | none (b=0.036, p=0.0891) |
| EPI | ICLN | proxy | none (b=-0.036, p=0.585) | none (b=0.033, p=0.634) | none (b=-0.091, p=0.137) | none (b=-0.014, p=0.827) | none (b=-0.033, p=0.399) |
| EPI | XME | foreign | positive (b=0.098, p=0.000138) | none (b=0.022, p=0.376) | none (b=0.005, p=0.781) | none (b=-0.008, p=0.831) | none (b=0.006, p=0.714) |
| EPI | XME | proxy | negative (b=-0.118, p=0.0062) | none (b=-0.061, p=0.16) | none (b=-0.009, p=0.776) | none (b=-0.012, p=0.755) | none (b=-0.019, p=0.563) |
| EPI | PICK | foreign | none (b=0.017, p=0.694) | none (b=-0.009, p=0.774) | none (b=0.012, p=0.666) | none (b=0.036, p=0.59) | none (b=0.009, p=0.673) |
| EPI | PICK | proxy | none (b=0.009, p=0.911) | negative (b=-0.155, p=0.0119) | none (b=-0.068, p=0.165) | none (b=-0.050, p=0.586) | none (b=-0.028, p=0.592) |
| EPI | COPX | foreign | positive (b=0.059, p=0.0406) | none (b=0.008, p=0.778) | none (b=0.016, p=0.433) | none (b=0.069, p=0.0863) | none (b=0.014, p=0.389) |
| EPI | COPX | proxy | none (b=0.036, p=0.488) | none (b=-0.075, p=0.127) | none (b=-0.056, p=0.101) | none (b=-0.022, p=0.766) | none (b=0.007, p=0.848) |
| EPI | REMX | foreign | none (b=0.030, p=0.404) | none (b=0.070, p=0.0548) | none (b=0.005, p=0.883) | none (b=0.017, p=0.683) | none (b=-0.004, p=0.763) |
| EPI | REMX | proxy | none (b=0.024, p=0.705) | none (b=-0.069, p=0.303) | none (b=-0.052, p=0.384) | none (b=-0.075, p=0.316) | none (b=-0.035, p=0.282) |
| EPI | XLI | foreign | positive (b=0.246, p=4.97e-08) | none (b=0.047, p=0.362) | none (b=-0.038, p=0.382) | none (b=0.023, p=0.764) | none (b=0.060, p=0.1) |
| EPI | XLI | proxy | negative (b=-0.214, p=0.00302) | none (b=-0.067, p=0.551) | negative (b=-0.219, p=0.00169) | none (b=-0.076, p=0.434) | none (b=0.043, p=0.546) |
| EPI | ITA | foreign | positive (b=0.228, p=3.43e-05) | none (b=0.043, p=0.358) | none (b=-0.025, p=0.516) | none (b=0.021, p=0.743) | none (b=0.027, p=0.262) |
| EPI | ITA | proxy | negative (b=-0.224, p=0.00382) | none (b=-0.122, p=0.213) | negative (b=-0.177, p=0.00344) | none (b=-0.084, p=0.388) | none (b=0.039, p=0.408) |
| EPI | XAR | foreign | none (b=0.006, p=0.923) | none (b=0.031, p=0.417) | none (b=-0.012, p=0.746) | none (b=0.017, p=0.721) | none (b=0.023, p=0.246) |
| EPI | XAR | proxy | none (b=-0.020, p=0.869) | none (b=-0.095, p=0.254) | negative (b=-0.174, p=0.00282) | none (b=-0.061, p=0.394) | none (b=0.002, p=0.957) |
| EPI | IYT | foreign | positive (b=0.217, p=1.23e-07) | none (b=0.018, p=0.675) | none (b=-0.024, p=0.478) | none (b=-0.006, p=0.937) | none (b=0.013, p=0.594) |
| EPI | IYT | proxy | negative (b=-0.155, p=0.0105) | none (b=-0.098, p=0.175) | negative (b=-0.137, p=0.00771) | none (b=-0.169, p=0.135) | none (b=0.024, p=0.66) |
| EPI | XLF | foreign | positive (b=0.148, p=1.94e-06) | none (b=0.062, p=0.228) | negative (b=-0.078, p=0.038) | none (b=-0.005, p=0.945) | none (b=0.016, p=0.607) |
| EPI | XLF | proxy | negative (b=-0.158, p=0.000325) | none (b=-0.077, p=0.407) | negative (b=-0.254, p=0.000146) | none (b=-0.073, p=0.314) | none (b=-0.064, p=0.315) |
| EPI | KRE | foreign | positive (b=0.148, p=4.08e-07) | none (b=0.018, p=0.635) | negative (b=-0.053, p=0.0398) | none (b=0.020, p=0.595) | none (b=0.031, p=0.0821) |
| EPI | KRE | proxy | negative (b=-0.131, p=0.00386) | none (b=-0.030, p=0.652) | negative (b=-0.186, p=8.57e-05) | none (b=-0.040, p=0.423) | none (b=0.024, p=0.434) |
| EPI | KBE | foreign | positive (b=0.121, p=5.89e-06) | none (b=0.024, p=0.539) | negative (b=-0.057, p=0.0423) | none (b=0.027, p=0.504) | none (b=0.028, p=0.126) |
| EPI | KBE | proxy | negative (b=-0.137, p=0.00022) | none (b=-0.031, p=0.678) | negative (b=-0.198, p=9.35e-05) | none (b=-0.041, p=0.438) | none (b=0.011, p=0.761) |
| EPI | XLY | foreign | positive (b=0.221, p=9.18e-05) | none (b=0.059, p=0.276) | none (b=-0.027, p=0.513) | none (b=0.035, p=0.451) | none (b=-0.012, p=0.587) |
| EPI | XLY | proxy | negative (b=-0.165, p=0.0296) | none (b=-0.078, p=0.438) | none (b=-0.138, p=0.0521) | none (b=-0.046, p=0.479) | none (b=-0.091, p=0.0534) |

### Japan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWJ | TAN | foreign | positive (b=0.116, p=9.18e-06) | none (b=0.045, p=0.12) | positive (b=0.077, p=0.0306) | positive (b=0.044, p=0.00653) | positive (b=0.105, p=0.00549) |
| EWJ | TAN | proxy | negative (b=-0.064, p=0.0459) | none (b=0.022, p=0.353) | none (b=0.029, p=0.42) | none (b=0.032, p=0.127) | none (b=-0.067, p=0.107) |
| EWJ | XLY | foreign | positive (b=0.142, p=4.89e-06) | none (b=0.053, p=0.494) | none (b=0.105, p=0.0766) | positive (b=0.116, p=0.00092) | positive (b=0.217, p=0.0114) |
| EWJ | XLY | proxy | negative (b=-0.098, p=0.00333) | none (b=-0.066, p=0.382) | none (b=-0.031, p=0.622) | none (b=0.022, p=0.596) | none (b=-0.139, p=0.0729) |
| EWJ | DRIV | foreign | none | none | none (b=0.030, p=0.802) | positive (b=0.113, p=0.000763) | positive (b=0.238, p=0.000872) |
| EWJ | DRIV | proxy | none | none | none (b=-0.030, p=0.835) | none (b=0.024, p=0.528) | none (b=-0.120, p=0.106) |
| EWJ | XBI | foreign | positive (b=0.165, p=0.000557) | none (b=0.034, p=0.24) | none (b=0.022, p=0.392) | positive (b=0.047, p=0.00707) | positive (b=0.122, p=0.019) |
| EWJ | XBI | proxy | negative (b=-0.132, p=0.00221) | none (b=-0.001, p=0.967) | none (b=-0.025, p=0.335) | none (b=0.003, p=0.908) | none (b=-0.067, p=0.196) |
| EWJ | OIH | foreign | positive (b=0.095, p=0.000918) | none (b=0.030, p=0.401) | positive (b=0.071, p=0.0113) | positive (b=0.043, p=0.0123) | positive (b=0.111, p=0.033) |
| EWJ | OIH | proxy | negative (b=-0.085, p=0.00015) | none (b=-0.006, p=0.895) | none (b=0.015, p=0.622) | none (b=0.000, p=0.992) | none (b=-0.035, p=0.531) |
| EWJ | ICLN | foreign | positive (b=0.151, p=7.87e-09) | none (b=0.052, p=0.372) | none (b=0.081, p=0.119) | positive (b=0.063, p=0.0173) | positive (b=0.173, p=0.00158) |
| EWJ | ICLN | proxy | none (b=-0.024, p=0.591) | none (b=-0.002, p=0.965) | none (b=0.008, p=0.873) | none (b=0.018, p=0.657) | none (b=-0.088, p=0.132) |
| EWJ | XME | foreign | positive (b=0.127, p=1.63e-06) | none (b=-0.005, p=0.881) | none (b=0.034, p=0.245) | positive (b=0.048, p=0.0163) | positive (b=0.150, p=0.00428) |
| EWJ | XME | proxy | negative (b=-0.091, p=0.00196) | none (b=-0.044, p=0.188) | none (b=0.019, p=0.539) | none (b=-0.000, p=0.993) | none (b=-0.049, p=0.366) |
| EWJ | XRT | foreign | positive (b=0.187, p=7.72e-06) | none (b=0.043, p=0.49) | none (b=0.068, p=0.124) | positive (b=0.089, p=0.000216) | positive (b=0.171, p=0.0182) |
| EWJ | XRT | proxy | none (b=-0.057, p=0.189) | none (b=-0.053, p=0.363) | none (b=-0.012, p=0.761) | none (b=0.025, p=0.458) | none (b=-0.091, p=0.202) |
| DXJ | SMH | foreign | positive (b=0.191, p=4.38e-07) | none (b=0.030, p=0.621) | none (b=0.031, p=0.456) | positive (b=0.072, p=0.00629) | positive (b=0.181, p=0.000534) |
| DXJ | SMH | proxy | none (b=-0.020, p=0.626) | none (b=-0.036, p=0.613) | none (b=-0.099, p=0.0757) | none (b=-0.029, p=0.419) | none (b=-0.087, p=0.195) |
| DXJ | SOXX | foreign | positive (b=0.184, p=1.29e-06) | none (b=0.029, p=0.642) | none (b=0.044, p=0.254) | positive (b=0.071, p=0.0085) | positive (b=0.177, p=0.000199) |
| DXJ | SOXX | proxy | none (b=-0.026, p=0.458) | none (b=-0.049, p=0.505) | none (b=-0.073, p=0.157) | none (b=-0.041, p=0.304) | none (b=-0.085, p=0.214) |
| DXJ | DRIV | foreign | none | none | none (b=0.030, p=0.802) | positive (b=0.113, p=0.000763) | positive (b=0.238, p=0.000872) |
| DXJ | DRIV | proxy | none | none | none (b=-0.094, p=0.566) | none (b=0.003, p=0.946) | none (b=-0.157, p=0.126) |
| DXJ | IGV | foreign | positive (b=0.277, p=9.14e-08) | none (b=0.104, p=0.108) | none (b=0.030, p=0.488) | none (b=0.034, p=0.195) | positive (b=0.160, p=0.0232) |
| DXJ | IGV | proxy | none (b=-0.024, p=0.652) | none (b=-0.069, p=0.389) | none (b=-0.094, p=0.104) | negative (b=-0.122, p=0.014) | none (b=-0.146, p=0.0618) |
| DXJ | IHI | foreign | positive (b=0.195, p=0.00058) | none (b=0.140, p=0.0506) | none (b=0.031, p=0.571) | none (b=0.031, p=0.466) | none (b=0.142, p=0.177) |
| DXJ | IHI | proxy | none (b=-0.057, p=0.377) | none (b=-0.098, p=0.271) | negative (b=-0.157, p=0.0347) | negative (b=-0.131, p=0.0164) | negative (b=-0.253, p=0.0181) |
| DXJ | XLE | foreign | positive (b=0.190, p=0.000542) | none (b=0.030, p=0.572) | positive (b=0.117, p=0.00706) | positive (b=0.066, p=0.00825) | none (b=0.127, p=0.106) |
| DXJ | XLE | proxy | none (b=-0.053, p=0.295) | none (b=-0.033, p=0.681) | none (b=0.018, p=0.781) | none (b=-0.033, p=0.463) | none (b=-0.082, p=0.431) |
| DXJ | OIH | foreign | positive (b=0.153, p=0.000434) | none (b=0.030, p=0.401) | positive (b=0.071, p=0.0113) | positive (b=0.043, p=0.0123) | positive (b=0.111, p=0.033) |
| DXJ | OIH | proxy | none (b=-0.047, p=0.163) | none (b=-0.008, p=0.889) | none (b=0.029, p=0.48) | none (b=0.012, p=0.673) | none (b=-0.042, p=0.581) |
| DXJ | TAN | foreign | positive (b=0.116, p=9.18e-06) | none (b=0.045, p=0.12) | positive (b=0.077, p=0.0306) | positive (b=0.044, p=0.00653) | positive (b=0.105, p=0.00549) |
| DXJ | TAN | proxy | none (b=-0.041, p=0.165) | none (b=0.025, p=0.387) | none (b=0.021, p=0.662) | none (b=0.008, p=0.72) | none (b=-0.074, p=0.163) |
| DXJ | ICLN | foreign | positive (b=0.151, p=7.87e-09) | none (b=0.052, p=0.372) | none (b=0.081, p=0.119) | positive (b=0.063, p=0.0173) | positive (b=0.173, p=0.00158) |
| DXJ | ICLN | proxy | none (b=-0.006, p=0.892) | none (b=-0.013, p=0.836) | none (b=-0.007, p=0.918) | none (b=-0.035, p=0.492) | none (b=-0.117, p=0.115) |
| DXJ | XME | foreign | positive (b=0.127, p=1.63e-06) | none (b=-0.005, p=0.881) | none (b=0.034, p=0.245) | positive (b=0.048, p=0.0163) | positive (b=0.150, p=0.00428) |
| DXJ | XME | proxy | none (b=-0.033, p=0.22) | none (b=-0.062, p=0.163) | none (b=0.004, p=0.927) | none (b=0.018, p=0.641) | none (b=-0.038, p=0.596) |
| DXJ | XLY | foreign | positive (b=0.239, p=1.93e-07) | none (b=0.053, p=0.494) | none (b=0.105, p=0.0766) | positive (b=0.116, p=0.00092) | positive (b=0.217, p=0.0114) |
| DXJ | XLY | proxy | none (b=-0.008, p=0.873) | none (b=-0.124, p=0.213) | none (b=-0.071, p=0.361) | none (b=-0.012, p=0.809) | none (b=-0.187, p=0.0895) |
| DXJ | XRT | foreign | positive (b=0.187, p=7.72e-06) | none (b=0.043, p=0.49) | none (b=0.068, p=0.124) | positive (b=0.089, p=0.000216) | positive (b=0.171, p=0.0182) |
| DXJ | XRT | proxy | none (b=-0.010, p=0.817) | none (b=-0.105, p=0.172) | none (b=-0.040, p=0.446) | none (b=0.015, p=0.695) | none (b=-0.135, p=0.155) |
| EWJ | SMH | foreign | positive (b=0.067, p=0.000116) | none (b=0.030, p=0.621) | none (b=0.031, p=0.456) | positive (b=0.072, p=0.00629) | positive (b=0.181, p=0.000534) |
| EWJ | SMH | proxy | negative (b=-0.060, p=0.00264) | none (b=-0.015, p=0.794) | none (b=-0.071, p=0.0912) | none (b=-0.001, p=0.977) | none (b=-0.076, p=0.105) |
| EWJ | SOXX | foreign | positive (b=0.098, p=1.39e-05) | none (b=0.029, p=0.642) | none (b=0.044, p=0.254) | positive (b=0.071, p=0.0085) | positive (b=0.177, p=0.000199) |
| EWJ | SOXX | proxy | negative (b=-0.070, p=0.0017) | none (b=-0.036, p=0.525) | none (b=-0.050, p=0.191) | none (b=-0.012, p=0.716) | none (b=-0.068, p=0.163) |
| EWJ | CARZ | foreign | none (b=0.012, p=0.85) | none (b=0.035, p=0.56) | none (b=0.014, p=0.857) | positive (b=0.102, p=0.00351) | positive (b=0.235, p=0.00096) |
| EWJ | CARZ | proxy | negative (b=-0.335, p=0.0109) | none (b=-0.008, p=0.877) | none (b=-0.143, p=0.0706) | none (b=-0.031, p=0.568) | none (b=-0.094, p=0.175) |
| EWJ | FTXG | foreign | none | none | none (b=0.077, p=0.399) | none (b=0.002, p=0.946) | none (b=0.035, p=0.735) |
| EWJ | FTXG | proxy | none | none | none (b=0.079, p=0.256) | negative (b=-0.148, p=0.00144) | none (b=-0.133, p=0.154) |
| EWJ | MOO | foreign | positive (b=0.161, p=1.31e-05) | none (b=0.086, p=0.33) | positive (b=0.152, p=0.035) | positive (b=0.097, p=0.0296) | positive (b=0.220, p=0.0498) |
| EWJ | MOO | proxy | negative (b=-0.098, p=0.0344) | none (b=-0.034, p=0.685) | none (b=-0.020, p=0.795) | none (b=-0.063, p=0.314) | none (b=-0.142, p=0.208) |
| EWJ | SKYY | foreign | none (b=0.014, p=0.677) | none (b=0.079, p=0.225) | none (b=0.033, p=0.562) | positive (b=0.056, p=0.0318) | positive (b=0.177, p=0.00546) |
| EWJ | SKYY | proxy | none (b=-0.070, p=0.302) | none (b=-0.019, p=0.755) | none (b=-0.082, p=0.126) | none (b=0.011, p=0.723) | none (b=-0.086, p=0.133) |
| EWJ | HACK | foreign | none | none (b=-0.003, p=0.968) | none (b=0.039, p=0.513) | positive (b=0.072, p=0.0295) | positive (b=0.194, p=0.00925) |
| EWJ | HACK | proxy | none | none (b=-0.023, p=0.77) | none (b=-0.052, p=0.303) | none (b=0.021, p=0.583) | none (b=-0.088, p=0.156) |
| EWJ | IBB | foreign | positive (b=0.084, p=0.00116) | none (b=0.052, p=0.185) | none (b=0.035, p=0.3) | positive (b=0.058, p=0.049) | none (b=0.146, p=0.0646) |
| EWJ | IBB | proxy | negative (b=-0.087, p=0.000608) | none (b=0.001, p=0.973) | none (b=-0.028, p=0.414) | none (b=-0.003, p=0.938) | none (b=-0.123, p=0.101) |
| EWJ | XLE | foreign | positive (b=0.110, p=0.00307) | none (b=0.030, p=0.572) | positive (b=0.117, p=0.00706) | positive (b=0.066, p=0.00825) | none (b=0.127, p=0.106) |
| EWJ | XLE | proxy | negative (b=-0.112, p=0.000187) | none (b=-0.027, p=0.655) | none (b=0.018, p=0.72) | none (b=-0.031, p=0.355) | none (b=-0.072, p=0.351) |
| EWJ | ITA | foreign | positive (b=0.205, p=8.03e-05) | positive (b=0.126, p=0.0449) | none (b=0.091, p=0.0981) | positive (b=0.090, p=0.0113) | positive (b=0.233, p=0.00578) |
| EWJ | ITA | proxy | negative (b=-0.154, p=0.00508) | none (b=0.030, p=0.623) | none (b=-0.040, p=0.476) | none (b=0.003, p=0.953) | none (b=-0.054, p=0.481) |
| EWJ | XAR | foreign | none (b=-0.071, p=0.248) | none (b=0.083, p=0.13) | none (b=0.089, p=0.0633) | positive (b=0.081, p=0.00381) | positive (b=0.187, p=0.00724) |
| EWJ | XAR | proxy | none (b=-0.183, p=0.053) | none (b=-0.037, p=0.495) | none (b=-0.036, p=0.494) | none (b=0.030, p=0.457) | none (b=-0.055, p=0.368) |
| EWJ | IYT | foreign | positive (b=0.165, p=3.48e-07) | none (b=0.046, p=0.421) | none (b=0.054, p=0.218) | positive (b=0.104, p=0.0296) | positive (b=0.204, p=0.00762) |
| EWJ | IYT | proxy | negative (b=-0.097, p=0.00432) | none (b=-0.029, p=0.613) | none (b=-0.026, p=0.584) | none (b=-0.062, p=0.237) | none (b=-0.037, p=0.667) |
| EWJ | XLP | foreign | none (b=0.053, p=0.241) | none (b=0.032, p=0.761) | none (b=0.058, p=0.423) | none (b=0.019, p=0.77) | none (b=0.093, p=0.483) |
| EWJ | XLP | proxy | negative (b=-0.109, p=0.0422) | none (b=-0.082, p=0.436) | none (b=0.004, p=0.962) | negative (b=-0.125, p=0.0434) | none (b=-0.119, p=0.307) |
| DXJ | CARZ | foreign | none (b=0.012, p=0.85) | none (b=0.035, p=0.56) | none (b=0.014, p=0.857) | positive (b=0.102, p=0.00351) | positive (b=0.235, p=0.00096) |
| DXJ | CARZ | proxy | none (b=-0.221, p=0.069) | none (b=-0.004, p=0.945) | none (b=-0.151, p=0.164) | none (b=-0.112, p=0.13) | none (b=-0.150, p=0.126) |
| DXJ | FTXG | foreign | none | none | none (b=0.077, p=0.399) | none (b=0.002, p=0.946) | none (b=0.035, p=0.735) |
| DXJ | FTXG | proxy | none | none | none (b=0.050, p=0.561) | negative (b=-0.184, p=0.00365) | none (b=-0.150, p=0.225) |
| DXJ | MOO | foreign | positive (b=0.161, p=1.31e-05) | none (b=0.086, p=0.33) | positive (b=0.152, p=0.035) | positive (b=0.097, p=0.0296) | positive (b=0.220, p=0.0498) |
| DXJ | MOO | proxy | none (b=-0.050, p=0.183) | none (b=-0.043, p=0.688) | none (b=-0.063, p=0.525) | none (b=-0.107, p=0.148) | none (b=-0.154, p=0.327) |
| DXJ | SKYY | foreign | none (b=0.014, p=0.677) | none (b=0.079, p=0.225) | none (b=0.033, p=0.562) | positive (b=0.056, p=0.0318) | positive (b=0.177, p=0.00546) |
| DXJ | SKYY | proxy | none (b=-0.029, p=0.612) | none (b=-0.051, p=0.505) | negative (b=-0.146, p=0.0392) | none (b=-0.036, p=0.31) | none (b=-0.126, p=0.104) |
| DXJ | HACK | foreign | none | none (b=-0.003, p=0.968) | none (b=0.039, p=0.513) | positive (b=0.072, p=0.0295) | positive (b=0.194, p=0.00925) |
| DXJ | HACK | proxy | none | none (b=-0.014, p=0.887) | none (b=-0.104, p=0.125) | none (b=-0.036, p=0.401) | none (b=-0.130, p=0.133) |
| DXJ | IBB | foreign | positive (b=0.207, p=0.000226) | none (b=0.052, p=0.185) | none (b=0.035, p=0.3) | positive (b=0.058, p=0.049) | none (b=0.146, p=0.0646) |
| DXJ | IBB | proxy | none (b=-0.068, p=0.178) | none (b=-0.018, p=0.726) | none (b=-0.065, p=0.164) | none (b=-0.055, p=0.183) | negative (b=-0.194, p=0.0451) |
| DXJ | XBI | foreign | positive (b=0.166, p=0.000711) | none (b=0.034, p=0.24) | none (b=0.022, p=0.392) | positive (b=0.047, p=0.00707) | positive (b=0.122, p=0.019) |
| DXJ | XBI | proxy | none (b=-0.061, p=0.146) | none (b=-0.020, p=0.599) | none (b=-0.052, p=0.123) | none (b=-0.019, p=0.483) | none (b=-0.110, p=0.103) |
| DXJ | ITA | foreign | positive (b=0.203, p=0.000117) | positive (b=0.126, p=0.0449) | none (b=0.091, p=0.0981) | positive (b=0.090, p=0.0113) | positive (b=0.233, p=0.00578) |
| DXJ | ITA | proxy | none (b=-0.030, p=0.581) | none (b=0.026, p=0.74) | none (b=-0.091, p=0.19) | none (b=-0.024, p=0.747) | none (b=-0.102, p=0.348) |
| DXJ | XAR | foreign | none (b=-0.071, p=0.248) | none (b=0.083, p=0.13) | none (b=0.089, p=0.0633) | positive (b=0.081, p=0.00381) | positive (b=0.187, p=0.00724) |
| DXJ | XAR | proxy | none (b=-0.161, p=0.0977) | none (b=-0.018, p=0.808) | none (b=-0.082, p=0.218) | none (b=0.016, p=0.73) | none (b=-0.093, p=0.277) |
| DXJ | IYT | foreign | positive (b=0.182, p=2.54e-07) | none (b=0.046, p=0.421) | none (b=0.054, p=0.218) | positive (b=0.104, p=0.0296) | positive (b=0.204, p=0.00762) |
| DXJ | IYT | proxy | none (b=-0.041, p=0.269) | none (b=-0.070, p=0.353) | none (b=-0.029, p=0.624) | none (b=-0.107, p=0.178) | none (b=-0.064, p=0.581) |
| DXJ | XLP | foreign | none (b=0.112, p=0.228) | none (b=0.032, p=0.761) | none (b=0.058, p=0.423) | none (b=0.019, p=0.77) | none (b=0.093, p=0.483) |
| DXJ | XLP | proxy | none (b=-0.050, p=0.592) | none (b=-0.174, p=0.211) | none (b=-0.061, p=0.523) | negative (b=-0.154, p=0.031) | none (b=-0.175, p=0.25) |
| EWJ | IGV | foreign | positive (b=0.137, p=2.59e-05) | none (b=0.104, p=0.108) | none (b=0.030, p=0.488) | none (b=0.034, p=0.195) | positive (b=0.160, p=0.0232) |
| EWJ | IGV | proxy | negative (b=-0.109, p=0.000473) | none (b=-0.038, p=0.533) | none (b=-0.040, p=0.379) | none (b=-0.048, p=0.229) | none (b=-0.099, p=0.0795) |
| EWJ | IHI | foreign | positive (b=0.198, p=0.000446) | none (b=0.140, p=0.0506) | none (b=0.031, p=0.571) | none (b=0.031, p=0.466) | none (b=0.142, p=0.177) |
| EWJ | IHI | proxy | negative (b=-0.134, p=0.0491) | none (b=-0.046, p=0.512) | none (b=-0.076, p=0.188) | none (b=-0.057, p=0.251) | negative (b=-0.162, p=0.046) |
| EWJ | KRE | foreign | positive (b=0.137, p=1.31e-05) | none (b=0.041, p=0.447) | none (b=0.045, p=0.292) | none (b=0.025, p=0.328) | none (b=0.081, p=0.0966) |
| EWJ | KRE | proxy | negative (b=-0.064, p=0.0425) | none (b=-0.016, p=0.774) | none (b=-0.068, p=0.0751) | none (b=-0.014, p=0.704) | none (b=-0.010, p=0.842) |
| DXJ | XLI | foreign | positive (b=0.217, p=4.29e-05) | none (b=0.077, p=0.36) | none (b=0.108, p=0.068) | none (b=0.078, p=0.0768) | positive (b=0.278, p=0.00502) |
| DXJ | XLI | proxy | none (b=-0.041, p=0.461) | none (b=-0.051, p=0.603) | none (b=-0.061, p=0.435) | none (b=-0.043, p=0.507) | none (b=-0.137, p=0.338) |
| DXJ | KRE | foreign | positive (b=0.137, p=1.31e-05) | none (b=0.041, p=0.447) | none (b=0.045, p=0.292) | none (b=0.025, p=0.328) | none (b=0.081, p=0.0966) |
| DXJ | KRE | proxy | none (b=-0.022, p=0.529) | none (b=-0.058, p=0.413) | none (b=-0.069, p=0.178) | none (b=-0.022, p=0.642) | none (b=-0.034, p=0.58) |
| EWJ | PBJ | foreign | positive (b=0.248, p=0.000209) | none (b=0.022, p=0.752) | none (b=0.043, p=0.553) | none (b=0.101, p=0.0638) | none (b=0.203, p=0.0995) |
| EWJ | PBJ | proxy | none (b=-0.063, p=0.455) | none (b=-0.055, p=0.469) | none (b=-0.030, p=0.668) | none (b=-0.056, p=0.359) | none (b=-0.142, p=0.205) |
| EWJ | PICK | foreign | none (b=-0.012, p=0.789) | none (b=0.019, p=0.604) | none (b=0.032, p=0.472) | none (b=0.059, p=0.0917) | positive (b=0.234, p=0.00343) |
| EWJ | PICK | proxy | none (b=-0.065, p=0.227) | none (b=-0.058, p=0.181) | none (b=-0.015, p=0.754) | none (b=-0.058, p=0.293) | none (b=-0.046, p=0.612) |
| EWJ | COPX | foreign | none (b=0.015, p=0.503) | none (b=0.014, p=0.654) | none (b=0.041, p=0.169) | none (b=0.026, p=0.356) | positive (b=0.167, p=0.00199) |
| EWJ | COPX | proxy | none (b=-0.042, p=0.272) | none (b=-0.037, p=0.306) | none (b=0.003, p=0.91) | none (b=-0.065, p=0.206) | none (b=-0.015, p=0.801) |
| EWJ | REMX | foreign | none (b=0.019, p=0.413) | none (b=0.010, p=0.827) | none (b=0.026, p=0.562) | none (b=0.047, p=0.121) | positive (b=0.111, p=0.0168) |
| EWJ | REMX | proxy | none (b=-0.082, p=0.0777) | none (b=-0.070, p=0.153) | none (b=-0.011, p=0.806) | none (b=-0.032, p=0.354) | none (b=-0.068, p=0.202) |
| EWJ | XLI | foreign | positive (b=0.134, p=6.01e-05) | none (b=0.077, p=0.36) | none (b=0.108, p=0.068) | none (b=0.078, p=0.0768) | positive (b=0.278, p=0.00502) |
| EWJ | XLI | proxy | negative (b=-0.137, p=0.000111) | none (b=-0.035, p=0.637) | none (b=-0.028, p=0.65) | none (b=-0.013, p=0.818) | none (b=-0.089, p=0.38) |
| EWJ | XLF | foreign | positive (b=0.109, p=1.94e-06) | none (b=0.072, p=0.39) | none (b=0.034, p=0.499) | none (b=0.082, p=0.0573) | positive (b=0.248, p=0.0219) |
| EWJ | XLF | proxy | negative (b=-0.094, p=0.000349) | none (b=-0.060, p=0.479) | none (b=-0.091, p=0.0743) | none (b=-0.005, p=0.921) | none (b=-0.096, p=0.366) |
| EWJ | KBE | foreign | positive (b=0.091, p=9.12e-05) | none (b=0.051, p=0.419) | none (b=0.046, p=0.288) | none (b=0.033, p=0.229) | none (b=0.100, p=0.0722) |
| EWJ | KBE | proxy | negative (b=-0.076, p=0.00546) | none (b=-0.024, p=0.711) | none (b=-0.071, p=0.0822) | none (b=-0.017, p=0.657) | none (b=-0.020, p=0.73) |
| DXJ | PBJ | foreign | positive (b=0.259, p=0.000166) | none (b=0.022, p=0.752) | none (b=0.043, p=0.553) | none (b=0.101, p=0.0638) | none (b=0.203, p=0.0995) |
| DXJ | PBJ | proxy | none (b=0.000, p=0.996) | none (b=-0.109, p=0.28) | none (b=-0.105, p=0.251) | none (b=-0.082, p=0.275) | none (b=-0.193, p=0.209) |
| DXJ | PICK | foreign | none (b=-0.012, p=0.789) | none (b=0.019, p=0.604) | none (b=0.032, p=0.472) | none (b=0.059, p=0.0917) | positive (b=0.234, p=0.00343) |
| DXJ | PICK | proxy | none (b=-0.038, p=0.486) | none (b=-0.061, p=0.305) | none (b=-0.037, p=0.555) | none (b=-0.038, p=0.565) | none (b=-0.052, p=0.675) |
| DXJ | COPX | foreign | none (b=0.015, p=0.503) | none (b=0.014, p=0.654) | none (b=0.041, p=0.169) | none (b=0.026, p=0.356) | positive (b=0.167, p=0.00199) |
| DXJ | COPX | proxy | none (b=-0.034, p=0.348) | none (b=-0.029, p=0.54) | none (b=-0.002, p=0.951) | none (b=-0.077, p=0.249) | none (b=-0.023, p=0.777) |
| DXJ | REMX | foreign | none (b=0.019, p=0.413) | none (b=0.010, p=0.827) | none (b=0.026, p=0.562) | none (b=0.047, p=0.121) | positive (b=0.111, p=0.0168) |
| DXJ | REMX | proxy | none (b=-0.053, p=0.186) | none (b=-0.076, p=0.223) | none (b=-0.069, p=0.282) | none (b=-0.037, p=0.445) | none (b=-0.070, p=0.318) |
| DXJ | XLF | foreign | positive (b=0.133, p=7.79e-06) | none (b=0.072, p=0.39) | none (b=0.034, p=0.499) | none (b=0.082, p=0.0573) | positive (b=0.248, p=0.0219) |
| DXJ | XLF | proxy | none (b=-0.043, p=0.263) | none (b=-0.104, p=0.348) | none (b=-0.114, p=0.0872) | none (b=-0.033, p=0.572) | none (b=-0.155, p=0.288) |
| DXJ | KBE | foreign | positive (b=0.093, p=6.77e-05) | none (b=0.051, p=0.419) | none (b=0.046, p=0.288) | none (b=0.033, p=0.229) | none (b=0.100, p=0.0722) |
| DXJ | KBE | proxy | none (b=-0.043, p=0.163) | none (b=-0.060, p=0.453) | none (b=-0.080, p=0.136) | none (b=-0.034, p=0.511) | none (b=-0.049, p=0.512) |

### Korea

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| FLKR | XLP | foreign | none | none | none (b=-0.088, p=0.366) | negative (b=-0.192, p=0.0251) | none (b=0.101, p=0.15) |
| FLKR | XLP | proxy | none | none | none (b=-0.003, p=0.985) | negative (b=-0.266, p=0.0248) | none (b=-0.022, p=0.888) |
| EWY | IHI | foreign | negative (b=-0.162, p=0.00485) | negative (b=-0.099, p=0.0127) | negative (b=-0.109, p=0.00455) | negative (b=-0.117, p=0.0338) | none (b=0.050, p=0.252) |
| EWY | IHI | proxy | none (b=-0.184, p=0.145) | negative (b=-0.157, p=0.023) | negative (b=-0.206, p=0.00846) | negative (b=-0.167, p=0.0486) | none (b=-0.204, p=0.0599) |
| EWY | XLP | foreign | negative (b=-0.258, p=3.6e-08) | negative (b=-0.140, p=0.0216) | none (b=-0.095, p=0.101) | negative (b=-0.192, p=0.0251) | none (b=0.101, p=0.15) |
| EWY | XLP | proxy | negative (b=-0.242, p=0.0298) | none (b=-0.117, p=0.198) | none (b=-0.155, p=0.205) | negative (b=-0.287, p=0.0169) | none (b=-0.039, p=0.809) |
| KORU | XLP | foreign | none | negative (b=-0.139, p=0.0301) | none (b=-0.095, p=0.101) | negative (b=-0.192, p=0.0251) | none (b=0.101, p=0.15) |
| KORU | XLP | proxy | none | none (b=0.064, p=0.823) | none (b=-0.380, p=0.3) | negative (b=-1.002, p=0.0128) | none (b=-0.071, p=0.877) |
| EWY | OIH | foreign | negative (b=-0.054, p=0.00684) | none (b=-0.026, p=0.257) | negative (b=-0.048, p=0.0161) | none (b=0.031, p=0.213) | positive (b=0.054, p=0.0366) |
| EWY | OIH | proxy | negative (b=-0.095, p=0.0214) | none (b=-0.004, p=0.929) | none (b=-0.063, p=0.101) | none (b=0.019, p=0.509) | none (b=-0.044, p=0.52) |
| EWY | FTXG | foreign | none | none | none (b=-0.043, p=0.426) | none (b=-0.017, p=0.805) | none (b=0.084, p=0.123) |
| EWY | FTXG | proxy | none | none | none (b=0.026, p=0.789) | negative (b=-0.191, p=0.0349) | none (b=-0.107, p=0.4) |
| EWY | XLI | foreign | negative (b=-0.182, p=2.32e-09) | negative (b=-0.083, p=0.0466) | negative (b=-0.100, p=0.0439) | negative (b=-0.090, p=0.0359) | none (b=0.053, p=0.324) |
| EWY | XLI | proxy | negative (b=-0.192, p=0.00176) | none (b=-0.072, p=0.285) | negative (b=-0.202, p=0.0288) | none (b=-0.115, p=0.191) | none (b=-0.161, p=0.144) |
| FLKR | FTXG | foreign | none | none | none (b=-0.122, p=0.217) | none (b=-0.017, p=0.805) | none (b=0.084, p=0.123) |
| FLKR | FTXG | proxy | none | none | negative (b=-0.371, p=0.00315) | negative (b=-0.203, p=0.0172) | none (b=-0.104, p=0.395) |
| FLKR | IHI | foreign | none | none | negative (b=-0.120, p=0.0474) | negative (b=-0.117, p=0.0338) | none (b=0.050, p=0.252) |
| FLKR | IHI | proxy | none | none | none (b=-0.031, p=0.772) | none (b=-0.116, p=0.144) | none (b=-0.179, p=0.0893) |
| FLKR | XLI | foreign | none | none | none (b=-0.122, p=0.0914) | negative (b=-0.090, p=0.0359) | none (b=0.053, p=0.324) |
| FLKR | XLI | proxy | none | none | none (b=0.015, p=0.906) | none (b=-0.076, p=0.382) | none (b=-0.149, p=0.161) |
| KORU | FTXG | foreign | none | none | none (b=-0.043, p=0.426) | none (b=-0.017, p=0.805) | none (b=0.084, p=0.123) |
| KORU | FTXG | proxy | none | none | none (b=-0.039, p=0.891) | negative (b=-0.534, p=0.0348) | none (b=-0.285, p=0.434) |
| KORU | IHI | foreign | none | negative (b=-0.093, p=0.0268) | negative (b=-0.109, p=0.00455) | negative (b=-0.117, p=0.0338) | none (b=0.050, p=0.252) |
| KORU | IHI | proxy | none | none (b=-0.249, p=0.287) | negative (b=-0.541, p=0.0206) | none (b=-0.451, p=0.0652) | none (b=-0.545, p=0.0762) |
| KORU | XLI | foreign | none | none (b=-0.083, p=0.0623) | negative (b=-0.100, p=0.0439) | negative (b=-0.090, p=0.0359) | none (b=0.053, p=0.324) |
| KORU | XLI | proxy | none | none (b=0.244, p=0.315) | none (b=-0.444, p=0.117) | none (b=-0.308, p=0.225) | none (b=-0.422, p=0.178) |
| EWY | XLE | foreign | negative (b=-0.115, p=0.00019) | none (b=-0.046, p=0.177) | negative (b=-0.082, p=0.00642) | none (b=0.029, p=0.541) | none (b=0.076, p=0.0601) |
| EWY | XLE | proxy | negative (b=-0.181, p=0.000972) | none (b=-0.019, p=0.707) | negative (b=-0.127, p=0.0344) | none (b=-0.034, p=0.503) | none (b=-0.109, p=0.256) |
| EWY | XLY | foreign | negative (b=-0.171, p=2.32e-07) | negative (b=-0.109, p=0.00888) | negative (b=-0.115, p=0.0345) | none (b=-0.046, p=0.196) | none (b=0.012, p=0.809) |
| EWY | XLY | proxy | none (b=-0.107, p=0.0854) | none (b=-0.112, p=0.0852) | negative (b=-0.225, p=0.015) | none (b=-0.017, p=0.786) | none (b=-0.170, p=0.0691) |
| EWY | SMH | foreign | negative (b=-0.083, p=6.72e-07) | none (b=-0.022, p=0.422) | none (b=-0.067, p=0.0579) | none (b=-0.039, p=0.176) | none (b=0.002, p=0.951) |
| EWY | SMH | proxy | none (b=-0.002, p=0.953) | none (b=0.055, p=0.262) | negative (b=-0.123, p=0.0453) | none (b=-0.046, p=0.395) | negative (b=-0.132, p=0.017) |
| EWY | SOXX | foreign | negative (b=-0.102, p=1.69e-07) | none (b=-0.028, p=0.356) | none (b=-0.059, p=0.0793) | none (b=-0.032, p=0.295) | none (b=0.012, p=0.674) |
| EWY | SOXX | proxy | none (b=-0.040, p=0.282) | none (b=0.014, p=0.764) | none (b=-0.098, p=0.0905) | none (b=-0.047, p=0.406) | negative (b=-0.125, p=0.0238) |
| EWY | CARZ | foreign | none (b=-0.038, p=0.723) | none (b=-0.027, p=0.414) | negative (b=-0.143, p=0.0214) | none (b=-0.054, p=0.202) | none (b=0.009, p=0.86) |
| EWY | CARZ | proxy | none (b=-0.131, p=0.497) | none (b=-0.007, p=0.879) | negative (b=-0.247, p=0.0433) | none (b=-0.104, p=0.225) | negative (b=-0.218, p=0.00263) |
| EWY | DRIV | foreign | none | none | none (b=-0.183, p=0.12) | none (b=-0.030, p=0.361) | none (b=0.041, p=0.326) |
| EWY | DRIV | proxy | none | none | none (b=-0.242, p=0.137) | none (b=0.013, p=0.846) | negative (b=-0.174, p=0.0472) |
| EWY | PBJ | foreign | negative (b=-0.145, p=0.00867) | negative (b=-0.110, p=0.0129) | negative (b=-0.110, p=0.0211) | none (b=-0.041, p=0.549) | none (b=0.094, p=0.138) |
| EWY | PBJ | proxy | none (b=-0.050, p=0.722) | none (b=-0.087, p=0.232) | none (b=-0.146, p=0.156) | none (b=-0.176, p=0.0867) | none (b=-0.122, p=0.399) |
| EWY | MOO | foreign | negative (b=-0.084, p=0.0262) | none (b=-0.064, p=0.178) | none (b=-0.074, p=0.206) | none (b=-0.039, p=0.471) | positive (b=0.135, p=0.00554) |
| EWY | MOO | proxy | none (b=-0.113, p=0.173) | none (b=-0.035, p=0.651) | none (b=-0.185, p=0.0872) | none (b=-0.136, p=0.122) | none (b=-0.144, p=0.285) |
| EWY | IGV | foreign | negative (b=-0.152, p=1.62e-08) | none (b=-0.048, p=0.126) | negative (b=-0.080, p=0.0209) | none (b=-0.058, p=0.0823) | none (b=-0.002, p=0.97) |
| EWY | IGV | proxy | none (b=-0.080, p=0.121) | none (b=-0.081, p=0.115) | negative (b=-0.149, p=0.0184) | none (b=-0.106, p=0.116) | none (b=-0.120, p=0.116) |
| EWY | SKYY | foreign | none (b=-0.065, p=0.311) | none (b=-0.014, p=0.643) | negative (b=-0.121, p=0.00286) | none (b=-0.071, p=0.0695) | none (b=0.006, p=0.887) |
| EWY | SKYY | proxy | none (b=0.075, p=0.508) | none (b=-0.002, p=0.963) | negative (b=-0.225, p=0.00237) | none (b=-0.044, p=0.419) | none (b=-0.120, p=0.105) |
| EWY | HACK | foreign | none | none (b=-0.065, p=0.123) | negative (b=-0.097, p=0.00628) | none (b=-0.056, p=0.185) | none (b=0.021, p=0.709) |
| EWY | HACK | proxy | none | none (b=-0.023, p=0.752) | negative (b=-0.177, p=0.00813) | none (b=-0.036, p=0.618) | none (b=-0.093, p=0.277) |
| EWY | IBB | foreign | negative (b=-0.128, p=5.44e-10) | none (b=-0.026, p=0.167) | negative (b=-0.061, p=0.00859) | none (b=-0.063, p=0.103) | none (b=0.045, p=0.235) |
| EWY | IBB | proxy | none (b=-0.078, p=0.0592) | none (b=-0.022, p=0.504) | negative (b=-0.115, p=0.0127) | none (b=-0.084, p=0.163) | none (b=-0.162, p=0.0795) |
| EWY | XBI | foreign | negative (b=-0.125, p=0.000301) | none (b=-0.020, p=0.186) | negative (b=-0.046, p=0.0114) | none (b=-0.030, p=0.148) | none (b=0.044, p=0.127) |
| EWY | XBI | proxy | none (b=-0.134, p=0.0754) | none (b=-0.019, p=0.465) | negative (b=-0.080, p=0.0215) | none (b=-0.039, p=0.276) | none (b=-0.092, p=0.16) |
| EWY | TAN | foreign | negative (b=-0.057, p=0.0138) | none (b=-0.007, p=0.513) | none (b=-0.028, p=0.266) | none (b=-0.015, p=0.412) | none (b=0.040, p=0.0899) |
| EWY | TAN | proxy | none (b=-0.093, p=0.0971) | none (b=0.013, p=0.535) | none (b=-0.032, p=0.523) | none (b=0.001, p=0.971) | none (b=-0.103, p=0.0629) |
| EWY | ICLN | foreign | none (b=-0.010, p=0.833) | none (b=-0.022, p=0.39) | none (b=-0.034, p=0.373) | none (b=-0.026, p=0.451) | none (b=0.078, p=0.068) |
| EWY | ICLN | proxy | none (b=-0.028, p=0.702) | none (b=0.027, p=0.557) | none (b=-0.054, p=0.455) | none (b=-0.037, p=0.555) | none (b=-0.153, p=0.0753) |
| EWY | XME | foreign | negative (b=-0.061, p=0.0117) | none (b=-0.034, p=0.0782) | none (b=-0.030, p=0.0988) | none (b=0.027, p=0.499) | none (b=0.021, p=0.561) |
| EWY | XME | proxy | none (b=-0.104, p=0.0553) | none (b=-0.025, p=0.452) | none (b=-0.009, p=0.813) | none (b=-0.019, p=0.637) | none (b=-0.133, p=0.0595) |
| EWY | PICK | foreign | none (b=0.021, p=0.588) | none (b=-0.022, p=0.394) | negative (b=-0.070, p=0.0166) | none (b=0.042, p=0.474) | none (b=0.042, p=0.36) |
| EWY | PICK | proxy | none (b=0.028, p=0.697) | none (b=-0.062, p=0.148) | none (b=-0.074, p=0.192) | none (b=-0.051, p=0.526) | none (b=-0.165, p=0.117) |
| EWY | COPX | foreign | none (b=-0.048, p=0.115) | none (b=-0.014, p=0.493) | none (b=-0.021, p=0.326) | none (b=-0.013, p=0.74) | none (b=0.031, p=0.31) |
| EWY | COPX | proxy | none (b=0.064, p=0.3) | none (b=-0.012, p=0.76) | none (b=-0.030, p=0.449) | none (b=-0.115, p=0.109) | none (b=-0.102, p=0.173) |
| EWY | REMX | foreign | none (b=-0.035, p=0.35) | none (b=-0.029, p=0.255) | none (b=-0.058, p=0.113) | none (b=-0.061, p=0.153) | none (b=0.027, p=0.413) |
| EWY | REMX | proxy | none (b=0.036, p=0.63) | none (b=-0.041, p=0.379) | none (b=-0.063, p=0.381) | none (b=-0.100, p=0.131) | none (b=-0.112, p=0.108) |
| EWY | ITA | foreign | negative (b=-0.195, p=3.45e-05) | none (b=-0.061, p=0.0973) | negative (b=-0.093, p=0.0254) | none (b=-0.035, p=0.351) | none (b=0.058, p=0.216) |
| EWY | ITA | proxy | negative (b=-0.222, p=0.0176) | none (b=-0.058, p=0.334) | negative (b=-0.188, p=0.0192) | none (b=-0.064, p=0.421) | none (b=-0.102, p=0.271) |
| EWY | XAR | foreign | none (b=-0.101, p=0.38) | none (b=-0.063, p=0.0738) | negative (b=-0.085, p=0.0253) | none (b=-0.033, p=0.327) | none (b=0.057, p=0.132) |
| EWY | XAR | proxy | none (b=-0.148, p=0.319) | none (b=-0.088, p=0.104) | negative (b=-0.189, p=0.0116) | none (b=-0.026, p=0.678) | none (b=-0.086, p=0.268) |
| EWY | IYT | foreign | negative (b=-0.115, p=5.36e-05) | negative (b=-0.081, p=0.0144) | none (b=-0.077, p=0.0583) | none (b=-0.074, p=0.0831) | none (b=0.020, p=0.683) |
| EWY | IYT | proxy | none (b=-0.110, p=0.0587) | none (b=-0.070, p=0.194) | none (b=-0.119, p=0.0931) | none (b=-0.150, p=0.118) | none (b=-0.088, p=0.332) |
| EWY | XLF | foreign | negative (b=-0.122, p=7.16e-08) | none (b=-0.092, p=0.0502) | none (b=-0.087, p=0.0527) | none (b=-0.030, p=0.51) | none (b=0.034, p=0.618) |
| EWY | XLF | proxy | negative (b=-0.144, p=0.00106) | none (b=-0.058, p=0.374) | negative (b=-0.194, p=0.0214) | none (b=-0.067, p=0.328) | none (b=-0.145, p=0.235) |
| EWY | KRE | foreign | negative (b=-0.079, p=0.000472) | negative (b=-0.062, p=0.0352) | negative (b=-0.058, p=0.0378) | none (b=-0.027, p=0.413) | none (b=-0.004, p=0.9) |
| EWY | KRE | proxy | negative (b=-0.103, p=0.0286) | none (b=-0.028, p=0.554) | negative (b=-0.127, p=0.0205) | none (b=-0.063, p=0.227) | none (b=-0.051, p=0.35) |
| EWY | KBE | foreign | negative (b=-0.096, p=6.2e-06) | negative (b=-0.070, p=0.0335) | negative (b=-0.064, p=0.0373) | none (b=-0.017, p=0.676) | none (b=0.000, p=0.99) |
| EWY | KBE | proxy | negative (b=-0.121, p=0.00437) | none (b=-0.036, p=0.489) | negative (b=-0.134, p=0.0241) | none (b=-0.062, p=0.273) | none (b=-0.069, p=0.3) |
| EWY | XRT | foreign | negative (b=-0.075, p=0.0314) | negative (b=-0.084, p=0.009) | none (b=-0.057, p=0.0781) | none (b=-0.021, p=0.472) | none (b=0.050, p=0.192) |
| EWY | XRT | proxy | none (b=-0.022, p=0.755) | negative (b=-0.106, p=0.0392) | none (b=-0.115, p=0.0566) | none (b=-0.020, p=0.671) | none (b=-0.101, p=0.249) |
| FLKR | SMH | foreign | none | none | none (b=-0.092, p=0.0881) | none (b=-0.039, p=0.176) | none (b=0.002, p=0.951) |
| FLKR | SMH | proxy | none | none | none (b=-0.056, p=0.518) | none (b=-0.027, p=0.589) | negative (b=-0.124, p=0.0217) |
| FLKR | SOXX | foreign | none | none | none (b=-0.090, p=0.103) | none (b=-0.032, p=0.295) | none (b=0.012, p=0.674) |
| FLKR | SOXX | proxy | none | none | none (b=-0.052, p=0.544) | none (b=-0.027, p=0.59) | negative (b=-0.116, p=0.0306) |
| FLKR | CARZ | foreign | none | none | negative (b=-0.240, p=0.0275) | none (b=-0.054, p=0.202) | none (b=0.009, p=0.86) |
| FLKR | CARZ | proxy | none | none | none (b=-0.148, p=0.416) | none (b=-0.064, p=0.373) | negative (b=-0.207, p=0.00317) |
| FLKR | DRIV | foreign | none | none | none (b=-0.183, p=0.12) | none (b=-0.030, p=0.361) | none (b=0.041, p=0.326) |
| FLKR | DRIV | proxy | none | none | none (b=-0.034, p=0.832) | none (b=0.007, p=0.91) | none (b=-0.158, p=0.0632) |
| FLKR | PBJ | foreign | none | none | none (b=-0.148, p=0.0932) | none (b=-0.041, p=0.549) | none (b=0.094, p=0.138) |
| FLKR | PBJ | proxy | none | none | none (b=-0.121, p=0.415) | none (b=-0.190, p=0.0818) | none (b=-0.110, p=0.43) |
| FLKR | MOO | foreign | none | none | none (b=-0.097, p=0.333) | none (b=-0.039, p=0.471) | positive (b=0.135, p=0.00554) |
| FLKR | MOO | proxy | none | none | none (b=0.035, p=0.833) | none (b=-0.110, p=0.191) | none (b=-0.125, p=0.335) |
| FLKR | IGV | foreign | none | none | none (b=-0.096, p=0.0516) | none (b=-0.058, p=0.0823) | none (b=-0.002, p=0.97) |
| FLKR | IGV | proxy | none | none | none (b=-0.039, p=0.622) | none (b=-0.072, p=0.184) | none (b=-0.114, p=0.128) |
| FLKR | SKYY | foreign | none | none | none (b=-0.120, p=0.065) | none (b=-0.071, p=0.0695) | none (b=0.006, p=0.887) |
| FLKR | SKYY | proxy | none | none | none (b=-0.039, p=0.717) | none (b=-0.024, p=0.637) | none (b=-0.113, p=0.116) |
| FLKR | HACK | foreign | none | none | negative (b=-0.136, p=0.0181) | none (b=-0.056, p=0.185) | none (b=0.021, p=0.709) |
| FLKR | HACK | proxy | none | none | none (b=-0.064, p=0.506) | none (b=-0.023, p=0.74) | none (b=-0.088, p=0.287) |
| FLKR | IBB | foreign | none | none | none (b=-0.079, p=0.133) | none (b=-0.063, p=0.103) | none (b=0.045, p=0.235) |
| FLKR | IBB | proxy | none | none | none (b=-0.027, p=0.743) | none (b=-0.063, p=0.271) | none (b=-0.152, p=0.0834) |
| FLKR | XBI | foreign | none | none | none (b=-0.077, p=0.0795) | none (b=-0.030, p=0.148) | none (b=0.044, p=0.127) |
| FLKR | XBI | proxy | none | none | none (b=-0.039, p=0.556) | none (b=-0.025, p=0.451) | none (b=-0.091, p=0.149) |
| FLKR | XLE | foreign | none | none | negative (b=-0.154, p=0.00427) | none (b=0.029, p=0.541) | none (b=0.076, p=0.0601) |
| FLKR | XLE | proxy | none | none | none (b=-0.055, p=0.548) | none (b=-0.034, p=0.467) | none (b=-0.101, p=0.272) |
| FLKR | OIH | foreign | none | none | negative (b=-0.103, p=0.00821) | none (b=0.031, p=0.213) | positive (b=0.054, p=0.0366) |
| FLKR | OIH | proxy | none | none | none (b=-0.016, p=0.815) | none (b=0.018, p=0.513) | none (b=-0.038, p=0.571) |
| FLKR | TAN | foreign | none | none | none (b=-0.070, p=0.219) | none (b=-0.015, p=0.412) | none (b=0.040, p=0.0899) |
| FLKR | TAN | proxy | none | none | none (b=0.043, p=0.659) | none (b=0.009, p=0.782) | none (b=-0.100, p=0.0616) |
| FLKR | ICLN | foreign | none | none | none (b=-0.079, p=0.364) | none (b=-0.026, p=0.451) | none (b=0.078, p=0.068) |
| FLKR | ICLN | proxy | none | none | none (b=0.028, p=0.84) | none (b=-0.018, p=0.759) | none (b=-0.150, p=0.0729) |
| FLKR | XME | foreign | none | none | negative (b=-0.107, p=0.039) | none (b=0.027, p=0.499) | none (b=0.021, p=0.561) |
| FLKR | XME | proxy | none | none | none (b=-0.013, p=0.873) | none (b=-0.035, p=0.378) | none (b=-0.126, p=0.0635) |
| FLKR | PICK | foreign | none | none | none (b=-0.139, p=0.061) | none (b=0.042, p=0.474) | none (b=0.042, p=0.36) |
| FLKR | PICK | proxy | none | none | none (b=0.022, p=0.858) | none (b=-0.044, p=0.586) | none (b=-0.150, p=0.141) |
| FLKR | COPX | foreign | none | none | none (b=-0.068, p=0.354) | none (b=-0.013, p=0.74) | none (b=0.031, p=0.31) |
| FLKR | COPX | proxy | none | none | none (b=0.005, p=0.968) | none (b=-0.079, p=0.197) | none (b=-0.089, p=0.218) |
| FLKR | REMX | foreign | none | none | none (b=-0.134, p=0.096) | none (b=-0.061, p=0.153) | none (b=0.027, p=0.413) |
| FLKR | REMX | proxy | none | none | none (b=-0.016, p=0.913) | none (b=-0.064, p=0.246) | none (b=-0.105, p=0.118) |
| FLKR | ITA | foreign | none | none | none (b=-0.112, p=0.0636) | none (b=-0.035, p=0.351) | none (b=0.058, p=0.216) |
| FLKR | ITA | proxy | none | none | none (b=-0.010, p=0.929) | none (b=-0.031, p=0.664) | none (b=-0.102, p=0.253) |
| FLKR | XAR | foreign | none | none | none (b=-0.105, p=0.0812) | none (b=-0.033, p=0.327) | none (b=0.057, p=0.132) |
| FLKR | XAR | proxy | none | none | none (b=-0.005, p=0.964) | none (b=-0.008, p=0.892) | none (b=-0.083, p=0.261) |
| FLKR | IYT | foreign | none | none | none (b=-0.103, p=0.142) | none (b=-0.074, p=0.0831) | none (b=0.020, p=0.683) |
| FLKR | IYT | proxy | none | none | none (b=0.037, p=0.734) | none (b=-0.109, p=0.184) | none (b=-0.075, p=0.396) |
| FLKR | XLF | foreign | none | none | none (b=-0.114, p=0.13) | none (b=-0.030, p=0.51) | none (b=0.034, p=0.618) |
| FLKR | XLF | proxy | none | none | none (b=-0.003, p=0.983) | none (b=-0.070, p=0.323) | none (b=-0.129, p=0.279) |
| FLKR | KRE | foreign | none | none | negative (b=-0.118, p=0.0437) | none (b=-0.027, p=0.413) | none (b=-0.004, p=0.9) |
| FLKR | KRE | proxy | none | none | none (b=-0.055, p=0.61) | none (b=-0.062, p=0.223) | none (b=-0.044, p=0.41) |
| FLKR | KBE | foreign | none | none | negative (b=-0.126, p=0.0341) | none (b=-0.017, p=0.676) | none (b=0.000, p=0.99) |
| FLKR | KBE | proxy | none | none | none (b=-0.060, p=0.584) | none (b=-0.061, p=0.254) | none (b=-0.061, p=0.348) |
| FLKR | XLY | foreign | none | none | none (b=-0.137, p=0.0812) | none (b=-0.046, p=0.196) | none (b=0.012, p=0.809) |
| FLKR | XLY | proxy | none | none | none (b=-0.033, p=0.797) | none (b=0.009, p=0.884) | none (b=-0.152, p=0.0949) |
| FLKR | XRT | foreign | none | none | none (b=-0.104, p=0.126) | none (b=-0.021, p=0.472) | none (b=0.050, p=0.192) |
| FLKR | XRT | proxy | none | none | none (b=-0.066, p=0.539) | none (b=-0.018, p=0.689) | none (b=-0.089, p=0.29) |
| KORU | SMH | foreign | none | none (b=-0.018, p=0.532) | none (b=-0.067, p=0.0579) | none (b=-0.039, p=0.176) | none (b=0.002, p=0.951) |
| KORU | SMH | proxy | none | positive (b=0.457, p=0.0122) | none (b=-0.272, p=0.138) | none (b=-0.094, p=0.508) | negative (b=-0.360, p=0.0228) |
| KORU | SOXX | foreign | none | none (b=-0.027, p=0.416) | none (b=-0.059, p=0.0793) | none (b=-0.032, p=0.295) | none (b=0.012, p=0.674) |
| KORU | SOXX | proxy | none | positive (b=0.310, p=0.0468) | none (b=-0.202, p=0.243) | none (b=-0.064, p=0.637) | negative (b=-0.339, p=0.031) |
| KORU | CARZ | foreign | none | none (b=-0.021, p=0.537) | negative (b=-0.143, p=0.0214) | none (b=-0.054, p=0.202) | none (b=0.009, p=0.86) |
| KORU | CARZ | proxy | none | none (b=0.260, p=0.125) | none (b=-0.511, p=0.182) | none (b=-0.111, p=0.555) | negative (b=-0.593, p=0.00444) |
| KORU | DRIV | foreign | none | none | none (b=-0.183, p=0.12) | none (b=-0.030, p=0.361) | none (b=0.041, p=0.326) |
| KORU | DRIV | proxy | none | none | none (b=-0.631, p=0.19) | none (b=-0.130, p=0.498) | none (b=-0.460, p=0.0652) |
| KORU | PBJ | foreign | none | negative (b=-0.108, p=0.02) | negative (b=-0.110, p=0.0211) | none (b=-0.041, p=0.549) | none (b=0.094, p=0.138) |
| KORU | PBJ | proxy | none | none (b=-0.004, p=0.984) | none (b=-0.357, p=0.258) | none (b=-0.651, p=0.0684) | none (b=-0.303, p=0.461) |
| KORU | MOO | foreign | none | none (b=-0.053, p=0.3) | none (b=-0.074, p=0.206) | none (b=-0.039, p=0.471) | positive (b=0.135, p=0.00554) |
| KORU | MOO | proxy | none | none (b=0.393, p=0.124) | none (b=-0.208, p=0.535) | none (b=-0.357, p=0.137) | none (b=-0.367, p=0.333) |
| KORU | IGV | foreign | none | none (b=-0.052, p=0.119) | negative (b=-0.080, p=0.0209) | none (b=-0.058, p=0.0823) | none (b=-0.002, p=0.97) |
| KORU | IGV | proxy | none | none (b=-0.071, p=0.684) | none (b=-0.345, p=0.0638) | none (b=-0.156, p=0.282) | none (b=-0.321, p=0.143) |
| KORU | SKYY | foreign | none | none (b=-0.017, p=0.591) | negative (b=-0.121, p=0.00286) | none (b=-0.071, p=0.0695) | none (b=0.006, p=0.887) |
| KORU | SKYY | proxy | none | none (b=0.221, p=0.151) | negative (b=-0.554, p=0.0125) | none (b=-0.135, p=0.399) | none (b=-0.322, p=0.128) |
| KORU | HACK | foreign | none | none (b=-0.065, p=0.123) | negative (b=-0.097, p=0.00628) | none (b=-0.056, p=0.185) | none (b=0.021, p=0.709) |
| KORU | HACK | proxy | none | none (b=0.162, p=0.532) | negative (b=-0.432, p=0.0242) | none (b=-0.137, p=0.528) | none (b=-0.241, p=0.326) |
| KORU | IBB | foreign | none | none (b=-0.024, p=0.21) | negative (b=-0.061, p=0.00859) | none (b=-0.063, p=0.103) | none (b=0.045, p=0.235) |
| KORU | IBB | proxy | none | none (b=0.116, p=0.311) | negative (b=-0.272, p=0.0353) | none (b=-0.236, p=0.169) | none (b=-0.428, p=0.102) |
| KORU | XBI | foreign | none | none (b=-0.017, p=0.276) | negative (b=-0.046, p=0.0114) | none (b=-0.030, p=0.148) | none (b=0.044, p=0.127) |
| KORU | XBI | proxy | none | none (b=0.075, p=0.437) | negative (b=-0.196, p=0.0383) | none (b=-0.081, p=0.402) | none (b=-0.241, p=0.197) |
| KORU | XLE | foreign | none | none (b=-0.045, p=0.21) | negative (b=-0.082, p=0.00642) | none (b=0.029, p=0.541) | none (b=0.076, p=0.0601) |
| KORU | XLE | proxy | none | none (b=0.138, p=0.364) | none (b=-0.220, p=0.226) | none (b=-0.095, p=0.52) | none (b=-0.290, p=0.288) |
| KORU | OIH | foreign | none | none (b=-0.028, p=0.252) | negative (b=-0.048, p=0.0161) | none (b=0.031, p=0.213) | positive (b=0.054, p=0.0366) |
| KORU | OIH | proxy | none | none (b=0.104, p=0.407) | none (b=-0.104, p=0.349) | none (b=0.043, p=0.622) | none (b=-0.108, p=0.583) |
| KORU | TAN | foreign | none | none (b=-0.008, p=0.515) | none (b=-0.028, p=0.266) | none (b=-0.015, p=0.412) | none (b=0.040, p=0.0899) |
| KORU | TAN | proxy | none | none (b=0.114, p=0.136) | none (b=0.001, p=0.995) | none (b=0.014, p=0.882) | none (b=-0.282, p=0.0743) |
| KORU | ICLN | foreign | none | none (b=-0.021, p=0.461) | none (b=-0.034, p=0.373) | none (b=-0.026, p=0.451) | none (b=0.078, p=0.068) |
| KORU | ICLN | proxy | none | positive (b=0.317, p=0.0392) | none (b=0.038, p=0.865) | none (b=-0.042, p=0.785) | none (b=-0.411, p=0.0979) |
| KORU | XME | foreign | none | none (b=-0.036, p=0.08) | none (b=-0.030, p=0.0988) | none (b=0.027, p=0.499) | none (b=0.021, p=0.561) |
| KORU | XME | proxy | none | none (b=0.013, p=0.898) | none (b=0.108, p=0.359) | none (b=-0.135, p=0.332) | none (b=-0.361, p=0.0738) |
| KORU | PICK | foreign | none | none (b=-0.023, p=0.397) | negative (b=-0.070, p=0.0166) | none (b=0.042, p=0.474) | none (b=0.042, p=0.36) |
| KORU | PICK | proxy | none | none (b=-0.117, p=0.362) | none (b=-0.011, p=0.95) | none (b=-0.121, p=0.606) | none (b=-0.421, p=0.161) |
| KORU | COPX | foreign | none | none (b=-0.010, p=0.641) | none (b=-0.021, p=0.326) | none (b=-0.013, p=0.74) | none (b=0.031, p=0.31) |
| KORU | COPX | proxy | none | none (b=0.087, p=0.432) | none (b=0.077, p=0.539) | none (b=-0.164, p=0.36) | none (b=-0.255, p=0.234) |
| KORU | REMX | foreign | none | none (b=-0.032, p=0.241) | none (b=-0.058, p=0.113) | none (b=-0.061, p=0.153) | none (b=0.027, p=0.413) |
| KORU | REMX | proxy | none | none (b=-0.011, p=0.941) | none (b=0.001, p=0.996) | none (b=-0.164, p=0.238) | none (b=-0.293, p=0.141) |
| KORU | ITA | foreign | none | none (b=-0.065, p=0.091) | negative (b=-0.093, p=0.0254) | none (b=-0.035, p=0.351) | none (b=0.058, p=0.216) |
| KORU | ITA | proxy | none | none (b=0.033, p=0.871) | none (b=-0.403, p=0.109) | none (b=-0.033, p=0.851) | none (b=-0.254, p=0.341) |
| KORU | XAR | foreign | none | none (b=-0.068, p=0.051) | negative (b=-0.085, p=0.0253) | none (b=-0.033, p=0.327) | none (b=0.057, p=0.132) |
| KORU | XAR | proxy | none | none (b=-0.124, p=0.461) | none (b=-0.411, p=0.0727) | none (b=-0.039, p=0.824) | none (b=-0.206, p=0.355) |
| KORU | IYT | foreign | none | negative (b=-0.085, p=0.0165) | none (b=-0.077, p=0.0583) | none (b=-0.074, p=0.0831) | none (b=0.020, p=0.683) |
| KORU | IYT | proxy | none | none (b=-0.009, p=0.956) | none (b=-0.219, p=0.3) | none (b=-0.229, p=0.24) | none (b=-0.221, p=0.392) |
| KORU | XLF | foreign | none | none (b=-0.086, p=0.0958) | none (b=-0.087, p=0.0527) | none (b=-0.030, p=0.51) | none (b=0.034, p=0.618) |
| KORU | XLF | proxy | none | none (b=0.289, p=0.153) | none (b=-0.440, p=0.0843) | none (b=-0.293, p=0.197) | none (b=-0.385, p=0.266) |
| KORU | KRE | foreign | none | none (b=-0.058, p=0.0598) | negative (b=-0.058, p=0.0378) | none (b=-0.027, p=0.413) | none (b=-0.004, p=0.9) |
| KORU | KRE | proxy | none | none (b=0.052, p=0.705) | none (b=-0.265, p=0.103) | none (b=-0.193, p=0.217) | none (b=-0.135, p=0.397) |
| KORU | KBE | foreign | none | none (b=-0.067, p=0.0552) | negative (b=-0.064, p=0.0373) | none (b=-0.017, p=0.676) | none (b=0.000, p=0.99) |
| KORU | KBE | proxy | none | none (b=0.114, p=0.478) | none (b=-0.288, p=0.097) | none (b=-0.162, p=0.32) | none (b=-0.184, p=0.334) |
| KORU | XLY | foreign | none | negative (b=-0.107, p=0.0158) | negative (b=-0.115, p=0.0345) | none (b=-0.046, p=0.196) | none (b=0.012, p=0.809) |
| KORU | XLY | proxy | none | none (b=0.018, p=0.935) | negative (b=-0.555, p=0.0492) | none (b=-0.003, p=0.985) | none (b=-0.450, p=0.0908) |
| KORU | XRT | foreign | none | negative (b=-0.083, p=0.0176) | none (b=-0.057, p=0.0781) | none (b=-0.021, p=0.472) | none (b=0.050, p=0.192) |
| KORU | XRT | proxy | none | none (b=-0.021, p=0.907) | none (b=-0.275, p=0.124) | none (b=-0.025, p=0.846) | none (b=-0.260, p=0.292) |

### Taiwan

| Proxy | Cause | Target | pre-2013 | 2013-2015 | 2016-2018 | 2019-2022 | 2023-2026 |
|---|---|---|---|---|---|---|---|
| EWT | IGV | foreign | negative (b=-0.139, p=3.95e-14) | none (b=0.011, p=0.798) | positive (b=0.117, p=0.000362) | positive (b=0.052, p=0.0243) | positive (b=0.137, p=0.0103) |
| EWT | IGV | proxy | negative (b=-0.132, p=0.000962) | none (b=-0.091, p=0.143) | none (b=-0.100, p=0.0674) | negative (b=-0.107, p=0.0306) | none (b=-0.141, p=0.0545) |
| EWT | SOXX | foreign | negative (b=-0.105, p=4.03e-11) | none (b=0.053, p=0.138) | positive (b=0.106, p=6.97e-05) | positive (b=0.077, p=0.000324) | positive (b=0.154, p=5.71e-07) |
| EWT | SOXX | proxy | negative (b=-0.076, p=0.0131) | none (b=0.008, p=0.883) | negative (b=-0.087, p=0.0447) | none (b=-0.045, p=0.312) | negative (b=-0.120, p=0.0333) |
| EWT | MOO | foreign | negative (b=-0.113, p=2.7e-05) | none (b=0.091, p=0.0621) | positive (b=0.177, p=0.00563) | positive (b=0.156, p=0.000178) | positive (b=0.274, p=0.000316) |
| EWT | MOO | proxy | negative (b=-0.158, p=0.00552) | none (b=0.010, p=0.905) | negative (b=-0.213, p=0.0125) | none (b=-0.117, p=0.117) | none (b=-0.197, p=0.14) |
| EWT | XLE | foreign | negative (b=-0.106, p=6.12e-07) | none (b=0.021, p=0.522) | none (b=0.062, p=0.0518) | positive (b=0.077, p=0.00385) | none (b=0.099, p=0.0925) |
| EWT | XLE | proxy | negative (b=-0.219, p=4.64e-07) | none (b=-0.048, p=0.386) | negative (b=-0.117, p=0.0214) | none (b=-0.030, p=0.404) | none (b=-0.127, p=0.161) |
| EWT | OIH | foreign | negative (b=-0.055, p=0.000381) | none (b=0.016, p=0.519) | none (b=0.036, p=0.073) | positive (b=0.048, p=0.00403) | positive (b=0.109, p=0.00268) |
| EWT | OIH | proxy | negative (b=-0.130, p=6.23e-05) | none (b=-0.040, p=0.348) | none (b=-0.055, p=0.0845) | none (b=0.010, p=0.666) | none (b=-0.073, p=0.263) |
| EWT | XME | foreign | negative (b=-0.063, p=0.000373) | none (b=0.027, p=0.199) | positive (b=0.041, p=0.0143) | positive (b=0.069, p=0.00681) | positive (b=0.158, p=9.97e-05) |
| EWT | XME | proxy | negative (b=-0.131, p=0.000298) | none (b=-0.024, p=0.517) | none (b=-0.016, p=0.588) | none (b=-0.011, p=0.774) | none (b=-0.115, p=0.087) |
| EWT | XLI | foreign | negative (b=-0.179, p=9.27e-13) | none (b=0.052, p=0.338) | positive (b=0.132, p=0.0053) | positive (b=0.102, p=0.00098) | positive (b=0.321, p=8.45e-09) |
| EWT | XLI | proxy | negative (b=-0.223, p=3.69e-06) | none (b=-0.066, p=0.391) | negative (b=-0.199, p=0.00179) | none (b=-0.110, p=0.0954) | none (b=-0.176, p=0.128) |
| EWT | ITA | foreign | negative (b=-0.172, p=1.44e-07) | none (b=0.019, p=0.641) | positive (b=0.112, p=0.00674) | positive (b=0.092, p=0.00082) | positive (b=0.238, p=8.22e-06) |
| EWT | ITA | proxy | negative (b=-0.232, p=0.000245) | none (b=-0.065, p=0.302) | negative (b=-0.178, p=0.00128) | none (b=-0.065, p=0.273) | none (b=-0.090, p=0.34) |
| EWT | IYT | foreign | negative (b=-0.123, p=3.19e-07) | none (b=0.019, p=0.588) | positive (b=0.076, p=0.0446) | positive (b=0.084, p=0.000707) | positive (b=0.185, p=0.000559) |
| EWT | IYT | proxy | negative (b=-0.135, p=0.00127) | none (b=-0.049, p=0.386) | negative (b=-0.145, p=0.00707) | none (b=-0.124, p=0.0636) | none (b=-0.148, p=0.0974) |
| EWT | XLF | foreign | negative (b=-0.113, p=4.17e-09) | none (b=0.036, p=0.38) | none (b=0.049, p=0.25) | positive (b=0.105, p=0.00211) | positive (b=0.250, p=0.00053) |
| EWT | XLF | proxy | negative (b=-0.149, p=3.53e-05) | none (b=-0.076, p=0.263) | negative (b=-0.225, p=0.000139) | none (b=-0.065, p=0.238) | none (b=-0.168, p=0.18) |
| EWT | XLY | foreign | negative (b=-0.151, p=2.31e-09) | none (b=0.038, p=0.412) | positive (b=0.147, p=0.00182) | positive (b=0.118, p=2.66e-05) | positive (b=0.260, p=8.5e-08) |
| EWT | XLY | proxy | negative (b=-0.131, p=0.00732) | none (b=-0.059, p=0.408) | negative (b=-0.176, p=0.0112) | none (b=-0.041, p=0.434) | none (b=-0.164, p=0.102) |
| EWT | XLP | foreign | negative (b=-0.223, p=8.99e-09) | none (b=0.033, p=0.516) | none (b=0.073, p=0.236) | none (b=0.020, p=0.747) | positive (b=0.227, p=0.0172) |
| EWT | XLP | proxy | negative (b=-0.225, p=0.00692) | none (b=-0.050, p=0.6) | none (b=-0.131, p=0.0857) | negative (b=-0.262, p=0.00654) | none (b=-0.068, p=0.665) |
| EWT | XRT | foreign | negative (b=-0.102, p=8.51e-06) | none (b=0.012, p=0.748) | positive (b=0.054, p=0.0448) | positive (b=0.075, p=0.000746) | positive (b=0.178, p=0.000377) |
| EWT | XRT | proxy | none (b=-0.071, p=0.159) | none (b=-0.068, p=0.222) | negative (b=-0.110, p=0.0164) | none (b=-0.017, p=0.651) | none (b=-0.148, p=0.0882) |
| EWT | SMH | foreign | negative (b=-0.092, p=2.41e-09) | none (b=0.075, p=0.0896) | positive (b=0.103, p=0.000308) | positive (b=0.069, p=0.000828) | positive (b=0.154, p=2.64e-06) |
| EWT | SMH | proxy | none (b=-0.047, p=0.0931) | none (b=0.057, p=0.361) | negative (b=-0.113, p=0.017) | none (b=-0.047, p=0.275) | negative (b=-0.121, p=0.0362) |
| EWT | CARZ | foreign | none (b=-0.094, p=0.203) | positive (b=0.066, p=0.0325) | positive (b=0.167, p=0.000983) | positive (b=0.094, p=0.00052) | positive (b=0.177, p=0.00608) |
| EWT | CARZ | proxy | none (b=-0.293, p=0.071) | none (b=0.040, p=0.442) | negative (b=-0.191, p=0.0297) | none (b=-0.108, p=0.0817) | negative (b=-0.166, p=0.0337) |
| EWT | DRIV | foreign | none | none | none (b=0.169, p=0.188) | positive (b=0.095, p=5.81e-05) | positive (b=0.251, p=1.36e-08) |
| EWT | DRIV | proxy | none | none | none (b=-0.178, p=0.279) | none (b=-0.002, p=0.97) | negative (b=-0.183, p=0.0355) |
| EWT | FTXG | foreign | none | none | none (b=0.095, p=0.224) | none (b=0.001, p=0.971) | none (b=0.148, p=0.0753) |
| EWT | FTXG | proxy | none | none | none (b=0.076, p=0.394) | negative (b=-0.204, p=0.00122) | none (b=-0.096, p=0.446) |
| EWT | IHI | foreign | negative (b=-0.199, p=1.08e-09) | none (b=-0.044, p=0.359) | none (b=0.095, p=0.0517) | none (b=0.046, p=0.178) | positive (b=0.176, p=0.009) |
| EWT | IHI | proxy | negative (b=-0.207, p=0.0139) | negative (b=-0.148, p=0.0497) | negative (b=-0.163, p=0.0163) | negative (b=-0.159, p=0.00688) | negative (b=-0.230, p=0.0249) |
| EWT | ICLN | foreign | negative (b=-0.073, p=0.000248) | positive (b=0.075, p=0.0164) | positive (b=0.140, p=7.14e-05) | positive (b=0.056, p=0.035) | positive (b=0.228, p=1.86e-06) |
| EWT | ICLN | proxy | none (b=-0.031, p=0.604) | none (b=0.048, p=0.31) | none (b=-0.047, p=0.415) | none (b=-0.037, p=0.45) | none (b=-0.099, p=0.179) |
| EWT | PICK | foreign | none (b=-0.028, p=0.48) | none (b=-0.002, p=0.949) | positive (b=0.059, p=0.0443) | positive (b=0.151, p=6.08e-05) | positive (b=0.250, p=7.32e-06) |
| EWT | PICK | proxy | none (b=-0.032, p=0.617) | negative (b=-0.101, p=0.0284) | none (b=-0.095, p=0.0562) | none (b=-0.044, p=0.536) | none (b=-0.165, p=0.112) |
| EWT | COPX | foreign | none (b=-0.022, p=0.343) | none (b=0.030, p=0.146) | positive (b=0.051, p=0.0169) | positive (b=0.104, p=1.56e-05) | positive (b=0.174, p=7.05e-06) |
| EWT | COPX | proxy | none (b=0.030, p=0.528) | none (b=-0.032, p=0.393) | none (b=-0.045, p=0.186) | none (b=-0.054, p=0.289) | none (b=-0.086, p=0.228) |
| EWT | XAR | foreign | none (b=-0.006, p=0.92) | none (b=-0.021, p=0.563) | positive (b=0.099, p=0.0164) | positive (b=0.098, p=0.000716) | positive (b=0.205, p=1.08e-05) |
| EWT | XAR | proxy | none (b=-0.118, p=0.318) | none (b=-0.093, p=0.0984) | negative (b=-0.177, p=0.00123) | none (b=-0.029, p=0.576) | none (b=-0.093, p=0.208) |
| EWT | KRE | foreign | negative (b=-0.076, p=1.71e-05) | none (b=-0.008, p=0.788) | none (b=0.014, p=0.56) | positive (b=0.058, p=0.0124) | positive (b=0.089, p=0.00548) |
| EWT | KRE | proxy | negative (b=-0.100, p=0.011) | none (b=-0.030, p=0.546) | negative (b=-0.165, p=6.25e-05) | none (b=-0.038, p=0.35) | none (b=-0.038, p=0.488) |
| EWT | KBE | foreign | negative (b=-0.082, p=1.03e-05) | none (b=0.014, p=0.688) | none (b=0.021, p=0.429) | positive (b=0.071, p=0.00868) | positive (b=0.111, p=0.00482) |
| EWT | KBE | proxy | negative (b=-0.117, p=0.000517) | none (b=-0.027, p=0.634) | negative (b=-0.173, p=7.64e-05) | none (b=-0.035, p=0.424) | none (b=-0.058, p=0.391) |
| EWT | REMX | foreign | none (b=-0.001, p=0.963) | none (b=0.030, p=0.28) | positive (b=0.110, p=0.00035) | positive (b=0.051, p=0.0273) | positive (b=0.144, p=0.000393) |
| EWT | REMX | proxy | none (b=-0.000, p=0.996) | none (b=-0.035, p=0.465) | none (b=-0.031, p=0.574) | none (b=-0.075, p=0.126) | none (b=-0.083, p=0.224) |
| EWT | PBJ | foreign | negative (b=-0.145, p=0.0042) | none (b=0.007, p=0.866) | none (b=0.073, p=0.204) | none (b=0.082, p=0.11) | positive (b=0.235, p=0.00763) |
| EWT | PBJ | proxy | none (b=-0.102, p=0.23) | none (b=-0.046, p=0.554) | none (b=-0.128, p=0.0879) | none (b=-0.170, p=0.0604) | none (b=-0.151, p=0.302) |
| EWT | IBB | foreign | negative (b=-0.121, p=1.79e-12) | none (b=0.018, p=0.466) | none (b=0.044, p=0.0814) | none (b=0.042, p=0.123) | positive (b=0.155, p=0.006) |
| EWT | IBB | proxy | negative (b=-0.107, p=0.00574) | none (b=0.013, p=0.721) | negative (b=-0.100, p=0.016) | none (b=-0.073, p=0.133) | negative (b=-0.202, p=0.0223) |
| EWT | XBI | foreign | negative (b=-0.140, p=2.12e-08) | none (b=0.012, p=0.574) | none (b=0.032, p=0.0541) | none (b=0.036, p=0.0593) | positive (b=0.120, p=0.00223) |
| EWT | XBI | proxy | negative (b=-0.191, p=0.000467) | none (b=0.016, p=0.609) | negative (b=-0.070, p=0.0244) | none (b=-0.028, p=0.333) | none (b=-0.113, p=0.0715) |
| EWT | SKYY | foreign | none (b=-0.022, p=0.602) | none (b=0.056, p=0.1) | positive (b=0.126, p=0.00282) | none (b=0.044, p=0.0857) | positive (b=0.145, p=0.00225) |
| EWT | SKYY | proxy | none (b=-0.012, p=0.877) | none (b=-0.002, p=0.976) | negative (b=-0.168, p=0.00957) | none (b=-0.057, p=0.177) | none (b=-0.137, p=0.0587) |
| EWT | HACK | foreign | none | none (b=0.078, p=0.225) | positive (b=0.107, p=0.00261) | none (b=0.060, p=0.0575) | positive (b=0.153, p=0.00586) |
| EWT | HACK | proxy | none | none (b=0.005, p=0.959) | negative (b=-0.143, p=0.0124) | none (b=-0.067, p=0.238) | none (b=-0.143, p=0.0637) |
| EWT | TAN | foreign | negative (b=-0.066, p=1.28e-05) | none (b=0.029, p=0.0593) | positive (b=0.078, p=0.000768) | none (b=0.025, p=0.117) | positive (b=0.125, p=7.17e-05) |
| EWT | TAN | proxy | negative (b=-0.108, p=0.0031) | none (b=0.039, p=0.0666) | none (b=-0.026, p=0.51) | none (b=-0.009, p=0.739) | none (b=-0.070, p=0.185) |

## Detector Update

- Treat 2019-2022 as a calibration example for regime detection, not as proof of a live edge.
- Use fixed-bin and interaction tests to label historical regimes.
- Promote only when the current rolling bin has signed `A -> B` and `A -> T` agreement.
- Penalize candidates whose foreign index and tradable proxy disagree, even if one side is strong.
- Apply multiple-testing correction before promoting any binned candidate.