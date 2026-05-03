import pandas as pd

from time_lag_strategy.data.yfinance_provider import (
    YFinanceDailyRequest,
    YFinanceProvider,
)


def test_yfinance_provider_downloads_multi_symbol_daily_prices(monkeypatch):
    captured = {}
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    dates.name = "Date"
    columns = pd.MultiIndex.from_product(
        [["QQQ", "EWY"], ["Open", "High", "Low", "Close", "Volume"]]
    )
    data = pd.DataFrame(
        [
            [100.0, 103.0, 99.0, 102.0, 1000, 50.0, 52.0, 49.0, 51.0, 2000],
            [102.0, 104.0, 101.0, 103.0, 1100, 51.0, 53.0, 50.0, 52.0, 2100],
        ],
        index=dates,
        columns=columns,
    )

    def fake_download(**kwargs):
        captured.update(kwargs)
        return data

    monkeypatch.setattr(
        "time_lag_strategy.data.yfinance_provider.yf.download",
        fake_download,
    )

    prices = YFinanceProvider().download_daily_prices(
        YFinanceDailyRequest(symbols=["QQQ", "EWY"], period="max", auto_adjust=True)
    )

    assert captured["tickers"] == "QQQ EWY"
    assert captured["period"] == "max"
    assert captured["interval"] == "1d"
    assert captured["auto_adjust"] is True
    assert set(prices["symbol"]) == {"QQQ", "EWY"}
    assert set(prices.columns) == {
        "session_date",
        "symbol",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "provider",
        "adjusted",
    }
    qqq_first = prices[prices["symbol"] == "QQQ"].iloc[0]
    assert qqq_first["session_date"] == pd.Timestamp("2026-01-05").date()
    assert qqq_first["close"] == 102.0
    assert qqq_first["provider"] == "yfinance"
    assert bool(qqq_first["adjusted"]) is True


def test_yfinance_provider_downloads_single_symbol_daily_prices(monkeypatch):
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    dates.name = "Date"
    data = pd.DataFrame(
        {
            "Open": [50.0, 51.0],
            "High": [52.0, 53.0],
            "Low": [49.0, 50.0],
            "Close": [51.0, 52.0],
            "Volume": [2000, 2100],
        },
        index=dates,
    )

    monkeypatch.setattr(
        "time_lag_strategy.data.yfinance_provider.yf.download",
        lambda **kwargs: data,
    )

    prices = YFinanceProvider().download_daily_prices(
        YFinanceDailyRequest(symbols=["EWY"], period="10y", auto_adjust=False)
    )

    assert prices.to_dict("records") == [
        {
            "session_date": pd.Timestamp("2026-01-05").date(),
            "symbol": "EWY",
            "open": 50.0,
            "high": 52.0,
            "low": 49.0,
            "close": 51.0,
            "volume": 2000.0,
            "provider": "yfinance",
            "adjusted": False,
        },
        {
            "session_date": pd.Timestamp("2026-01-06").date(),
            "symbol": "EWY",
            "open": 51.0,
            "high": 53.0,
            "low": 50.0,
            "close": 52.0,
            "volume": 2100.0,
            "provider": "yfinance",
            "adjusted": False,
        },
    ]
