import numpy as np
import pandas as pd

from time_lag_strategy.analysis.anomalies import scan_daily_anomalies


def _daily_prices_with_final_shocks() -> pd.DataFrame:
    dates = pd.bdate_range("2026-01-01", periods=45)
    returns = [0.001 * np.sin(i) for i in range(len(dates))]
    returns[-1] = 0.08

    rows = []
    close = 100.0
    for i, day in enumerate(dates):
        open_price = close
        close = open_price * (1 + returns[i])
        normal_range = 0.01 + 0.001 * (i % 3)
        high = max(open_price, close) * (1 + normal_range / 2)
        low = min(open_price, close) * (1 - normal_range / 2)
        volume = 100_000 + (i % 5) * 1_000
        if i == len(dates) - 1:
            high = max(open_price, close) * 1.08
            low = min(open_price, close) * 0.98
            volume = 1_000_000
        rows.append(
            {
                "session_date": day.date(),
                "symbol": "AAA",
                "open": open_price,
                "high": high,
                "low": low,
                "close": close,
                "volume": volume,
            }
        )
    return pd.DataFrame(rows)


def test_scan_daily_anomalies_flags_return_range_and_volume_shocks():
    prices = _daily_prices_with_final_shocks()

    anomalies = scan_daily_anomalies(
        prices,
        lookback=30,
        min_history=20,
        z_threshold=4.0,
        empirical_p_threshold=0.05,
    )

    latest_flags = anomalies[
        (anomalies["date"] == "2026-03-04") & anomalies["flag"]
    ].sort_values("metric")

    assert latest_flags["metric"].tolist() == [
        "close_return",
        "intraday_range",
        "volume",
    ]
    assert latest_flags["lookback_n"].tolist() == [30, 30, 30]
    assert (latest_flags["robust_z"].abs() >= 4.0).all()


def test_scan_daily_anomalies_uses_prior_rows_only_for_baseline():
    prices = _daily_prices_with_final_shocks()

    anomalies = scan_daily_anomalies(
        prices,
        lookback=30,
        min_history=20,
        z_threshold=4.0,
        empirical_p_threshold=0.05,
    )

    return_flag = anomalies[
        (anomalies["date"] == "2026-03-04")
        & (anomalies["metric"] == "close_return")
    ].iloc[0]

    assert return_flag["baseline"] < 0.001
    assert return_flag["value"] > 0.07
