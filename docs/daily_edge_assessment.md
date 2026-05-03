# Daily OHLCV Edge Assessment

- Universe: `config/universe.korea-anchor.toml`
- Settings: `config/settings.daily-research.toml`
- Daily data: `data/daily_research_parquet/daily_prices.parquet`
- Rolling window: 504 trading days, step 21
- Exit rule: last rolling window where HAC A->T evidence is positive/significant and current-threshold strategy net return is positive with at least 3 trades.

## Conclusion

- Current strategy confirmation now: False
- Any historical rolling confirmation: False
- Exit point: not applicable when no rolling window ever confirmed the edge.

## Results

### KORU

- Sample: 2013-04-10 to 2026-04-30 (3285 rows)
- Full A->T: beta=-0.427040, IC=-0.0781, p=0.00204, positive_sig=False
- Full A->B: beta=-0.089999, IC=-0.0862, p=0.002842, positive_sig=False
- Strategy: signal=controlled_linear_features, features=['XLRE_event_high_low_range', 'XLI_event_high_low_range', 'vix_intraday_change', 'XLV_event_high_low_range'], entry=0.003, exit=0.001, trades=224, net_return_sum=1.223519386473182, validation_promoted=False
- Validation failures: ['dsr_failed', 'pbo_too_high', 'white_reality_failed', 'cost_stress_failed', 'ic_not_stable_positive']
- Positive rolling windows: 0 / 133
- Current window: `{"start": "2024-04-15", "end": "2026-04-17", "sample_count": 504, "beta": -0.8648721456529256, "p_value": 0.010045594570719615, "ic": -0.13450661549511914, "edge_ok": false, "strategy_net_return_sum": 0.3587362422470053, "trade_count": 53, "strategy_ok": true, "combined_ok": false}`
- Exit point: `{"status": "never_confirmed"}`

### EWY

- Sample: 2000-05-12 to 2026-04-30 (6530 rows)
- Full A->T: beta=-0.100497, IC=-0.0503, p=0.01712, positive_sig=False
- Full A->B: beta=-0.125160, IC=-0.1144, p=7.448e-08, positive_sig=False
- Strategy: signal=controlled_linear_features, features=['vix_intraday_change', 'XLRE_event_high_low_range', 'XLB_event_high_low_range', 'XLI_event_high_low_range'], entry=0.003, exit=0.003, trades=71, net_return_sum=0.39396854646011825, validation_promoted=False
- Validation failures: ['dsr_failed', 'pbo_too_high', 'white_reality_failed', 'cost_stress_failed', 'ic_not_stable_positive']
- Positive rolling windows: 0 / 287
- Current window: `{"start": "2024-03-28", "end": "2026-04-01", "sample_count": 504, "beta": -0.3387484259643393, "p_value": 0.0030052832408636056, "ic": -0.15874545959258948, "edge_ok": false, "strategy_net_return_sum": 0.19515280547061165, "trade_count": 14, "strategy_ok": true, "combined_ok": false}`
- Exit point: `{"status": "never_confirmed"}`
