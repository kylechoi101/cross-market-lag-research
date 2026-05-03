import pandas as pd

from time_lag_strategy.strategy.backtest import backtest_threshold_strategy, tune_threshold_grid
from time_lag_strategy.strategy.sizing import PositionCaps, uncertainty_adjusted_kelly
from time_lag_strategy.validation.splits import purged_walk_forward_splits


def test_strategy_holds_while_buy_signal_remains_and_exits_when_edge_fails():
    events = pd.DataFrame(
        {
            "event_date": pd.date_range("2026-01-05", periods=5, freq="B").date,
            "proxy_symbol": ["EWY"] * 5,
            "score": [0.8, 0.7, 0.6, 0.2, 0.9],
            "expected_net_return": [0.02, 0.015, 0.01, -0.005, 0.02],
            "realized_t_plus_1_return": [0.01, 0.02, -0.01, 0.0, 0.03],
            "liquidity_ok": [True, True, True, True, True],
            "model_health_ok": [True, True, True, True, True],
        }
    )

    result = backtest_threshold_strategy(
        events,
        entry_threshold=0.5,
        exit_threshold=0.5,
        base_cost_bps=10,
    )

    assert len(result.trades) == 2
    assert result.trades.iloc[0]["entry_date"] == pd.Timestamp("2026-01-05").date()
    assert result.trades.iloc[0]["exit_date"] == pd.Timestamp("2026-01-08").date()
    assert result.trades.iloc[0]["holding_events"] == 3
    assert result.equity_curve.iloc[-1]["position"] == 1


def test_uncertainty_adjusted_kelly_respects_zero_edge_and_caps():
    caps = PositionCaps(
        account_equity=100_000,
        max_account_risk_fraction=0.005,
        max_etf_notional_fraction=0.04,
        leveraged_etf_fraction_multiplier=1 / 3,
    )

    zero = uncertainty_adjusted_kelly(
        mu_hat=0.01,
        se_mu=0.02,
        sigma2=0.04,
        price=50.0,
        caps=caps,
        k_fraction=0.2,
        z_score=1.65,
    )
    sized = uncertainty_adjusted_kelly(
        mu_hat=0.03,
        se_mu=0.005,
        sigma2=0.04,
        price=50.0,
        caps=caps,
        k_fraction=0.2,
        z_score=1.0,
        leveraged=True,
    )

    assert zero.target_fraction == 0.0
    assert zero.shares == 0
    assert sized.target_notional <= 100_000 * 0.04 / 3
    assert sized.shares == int(sized.target_notional // 50.0)


def test_purged_walk_forward_splits_remove_purge_and_embargo_zones():
    splits = list(
        purged_walk_forward_splits(
            n_samples=30,
            n_splits=3,
            test_size=5,
            purge=2,
            embargo=1,
        )
    )

    assert len(splits) == 3
    for split in splits:
        test_start = split.test_indices[0]
        test_end = split.test_indices[-1]
        forbidden = set(range(test_start - 2, test_end + 2))
        assert not forbidden.intersection(split.train_indices)


def test_threshold_tuning_grid_ranks_best_net_return():
    events = pd.DataFrame(
        {
            "event_date": pd.date_range("2026-01-05", periods=6, freq="B").date,
            "proxy_symbol": ["EWY"] * 6,
            "score": [0.9, 0.8, 0.4, 0.7, 0.3, 0.95],
            "expected_net_return": [0.02, 0.02, -0.01, 0.015, -0.01, 0.03],
            "realized_t_plus_1_return": [0.02, 0.02, -0.02, 0.01, -0.03, 0.04],
            "liquidity_ok": [True] * 6,
            "model_health_ok": [True] * 6,
        }
    )

    result = tune_threshold_grid(
        events,
        entry_thresholds=[0.5, 0.85],
        exit_thresholds=[0.5],
        base_cost_bps=0,
        processes=1,
    )

    assert result.iloc[0]["entry_threshold"] == 0.5
    assert result.iloc[0]["net_return"] > result.iloc[1]["net_return"]
