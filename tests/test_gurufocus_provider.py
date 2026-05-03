from datetime import date

import pandas as pd
import pytest
import requests

from time_lag_strategy.data.gurufocus_provider import (
    GuruFocusPriceRequest,
    GuruFocusProvider,
    daily_prices_to_foreign_sessions,
)


class _FakeResponse:
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code
        self.text = "response body"

    def raise_for_status(self):
        if self.status_code >= 400:
            raise AssertionError(f"unexpected HTTP error {self.status_code}")

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self):
        self.calls = []

    def get(self, url, *, headers, params, timeout):
        self.calls.append(
            {
                "url": url,
                "headers": headers,
                "params": params,
                "timeout": timeout,
            }
        )
        return _FakeResponse(
            [
                {
                    "date": "2026-01-06",
                    "open": 100.0,
                    "high": 104.0,
                    "low": 99.0,
                    "close": 103.0,
                    "volume": 123456,
                    "exchange_session": True,
                }
            ]
        )


class _UnauthorizedResponse(_FakeResponse):
    def __init__(self):
        super().__init__({"code": 401002, "message": "401002: Invalid token"}, 401)
        self.text = '{"code":401002,"message":"401002: Invalid token"}'

    def raise_for_status(self):
        raise requests.HTTPError("401 Client Error", response=self)


class _UnauthorizedSession:
    def get(self, url, *, headers, params, timeout):
        return _UnauthorizedResponse()


def test_gurufocus_provider_fetches_and_normalizes_daily_prices():
    session = _FakeSession()
    provider = GuruFocusProvider(api_key="test-token", session=session)

    prices = provider.download_daily_prices(
        GuruFocusPriceRequest(
            symbols=["AAPL"],
            start_date=date(2026, 1, 1),
            end_date="2026-01-31",
        )
    )

    assert session.calls == [
        {
            "url": "https://api.gurufocus.com/data/stocks/AAPL/price",
            "headers": {"Authorization": "test-token"},
            "params": {
                "start_date": "2026-01-01",
                "end_date": "2026-01-31",
            },
            "timeout": 30,
        }
    ]
    assert prices.to_dict("records") == [
        {
            "session_date": pd.Timestamp("2026-01-06").date(),
            "symbol": "AAPL",
            "open": 100.0,
            "high": 104.0,
            "low": 99.0,
            "close": 103.0,
            "volume": 123456.0,
        }
    ]


def test_gurufocus_provider_reports_auth_errors_without_token():
    provider = GuruFocusProvider(api_key="secret-token", session=_UnauthorizedSession())

    with pytest.raises(RuntimeError) as exc_info:
        provider.download_daily_prices(GuruFocusPriceRequest(symbols=["AAPL"]))

    message = str(exc_info.value)
    assert "AAPL" in message
    assert "401" in message
    assert "Invalid token" in message
    assert "secret-token" not in message


def test_daily_prices_to_foreign_sessions_maps_symbols_to_markets():
    daily_prices = pd.DataFrame(
        [
            {
                "session_date": "2026-01-06",
                "symbol": "^KS11",
                "open": 1000.0,
                "high": 1040.0,
                "low": 990.0,
                "close": 1030.0,
                "volume": 1000.0,
            },
            {
                "session_date": "2026-01-06",
                "symbol": "AAPL",
                "open": 100.0,
                "high": 104.0,
                "low": 99.0,
                "close": 103.0,
                "volume": 123456.0,
            },
        ]
    )

    sessions = daily_prices_to_foreign_sessions(
        daily_prices,
        market_by_symbol={"^KS11": "Korea"},
    )

    assert sessions.to_dict("records") == [
        {
            "session_date": pd.Timestamp("2026-01-06").date(),
            "market": "Korea",
            "symbol": "^KS11",
            "open": 1000.0,
            "close": 1030.0,
        }
    ]
