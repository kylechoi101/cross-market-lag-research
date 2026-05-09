from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date
from typing import Any, Protocol
from urllib.parse import quote

import pandas as pd
import requests

from time_lag_strategy.data.provider_contracts import ProviderCapabilities


@dataclass(frozen=True)
class EODHDPriceRequest:
    symbols: list[str]
    start_date: str | date | None = None
    end_date: str | date | None = None
    adjusted: bool = True


class _HttpSession(Protocol):
    def get(self, url: str, *, params: dict[str, str], timeout: int):
        ...


class EODHDProvider:
    """Adapter for EODHD historical daily OHLCV data."""

    capabilities = ProviderCapabilities(
        provider_name="eodhd",
        daily=True,
        intraday=True,
        realtime=False,
        calendar=True,
        adjusted_prices=True,
        timezone="exchange",
    )

    def __init__(
        self,
        *,
        api_key: str | None = None,
        api_key_env: str = "EODHD_API_KEY",
        base_url: str = "https://eodhd.com/api",
        session: _HttpSession | None = None,
        timeout: int = 30,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.environ.get(api_key_env, "")
        self.api_key_env = api_key_env
        self.base_url = base_url.rstrip("/")
        self.session = session if session is not None else requests.Session()
        self.timeout = timeout

    def download_daily_prices(self, request: EODHDPriceRequest) -> pd.DataFrame:
        if not self.api_key:
            raise ValueError(f"missing EODHD API key in {self.api_key_env}")

        rows: list[pd.DataFrame] = []
        for symbol in request.symbols:
            payload = self._get_price_payload(symbol, request)
            rows.append(_normalize_eodhd_prices(payload, symbol, adjusted=request.adjusted))

        if not rows:
            return _empty_daily_prices()
        out = pd.concat(rows, ignore_index=True)
        if out.empty:
            return _empty_daily_prices()
        return out.sort_values(["symbol", "session_date"]).reset_index(drop=True)

    def _get_price_payload(self, symbol: str, request: EODHDPriceRequest) -> Any:
        url = f"{self.base_url}/eod/{quote(symbol, safe='')}"
        response = self.session.get(
            url,
            params=_price_params(self.api_key, request),
            timeout=self.timeout,
        )
        try:
            response.raise_for_status()
        except requests.HTTPError as exc:
            status = getattr(response, "status_code", "unknown")
            detail = _response_error_detail(response)
            raise RuntimeError(
                f"EODHD price request failed for {symbol}: HTTP {status} {detail}"
            ) from exc
        return response.json()


def eodhd_prices_to_foreign_sessions(
    daily_prices: pd.DataFrame,
    *,
    market_by_symbol: dict[str, str],
) -> pd.DataFrame:
    if daily_prices.empty:
        return _empty_foreign_sessions()

    out = daily_prices[daily_prices["symbol"].isin(market_by_symbol)].copy()
    if out.empty:
        return _empty_foreign_sessions()

    out["session_date"] = pd.to_datetime(out["session_date"]).dt.date
    out["market"] = out["symbol"].map(market_by_symbol)
    return out[["session_date", "market", "symbol", "open", "close"]].sort_values(
        ["market", "session_date"]
    ).reset_index(drop=True)


def _price_params(api_key: str, request: EODHDPriceRequest) -> dict[str, str]:
    params = {
        "api_token": api_key,
        "fmt": "json",
    }
    if request.start_date is not None:
        params["from"] = _format_date(request.start_date)
    if request.end_date is not None:
        params["to"] = _format_date(request.end_date)
    if request.adjusted:
        params["period"] = "d"
    return params


def _format_date(value: str | date) -> str:
    return value.isoformat() if isinstance(value, date) else value


def _normalize_eodhd_prices(
    payload: Any,
    symbol: str,
    *,
    adjusted: bool,
) -> pd.DataFrame:
    data = _payload_rows(payload)
    if not data:
        return _empty_daily_prices()

    frame = pd.DataFrame(data)
    required = {"date", "open", "high", "low", "close"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"EODHD price payload missing columns: {sorted(missing)}")

    volume = frame["volume"] if "volume" in frame else pd.Series(0.0, index=frame.index)
    out = pd.DataFrame(
        {
            "session_date": pd.to_datetime(frame["date"]).dt.date,
            "symbol": symbol,
            "open": pd.to_numeric(frame["open"], errors="coerce"),
            "high": pd.to_numeric(frame["high"], errors="coerce"),
            "low": pd.to_numeric(frame["low"], errors="coerce"),
            "close": pd.to_numeric(frame["close"], errors="coerce"),
            "volume": pd.to_numeric(volume, errors="coerce").fillna(0.0),
            "provider": "eodhd",
            "adjusted": bool(adjusted),
        }
    )
    out = out.dropna(subset=["session_date", "open", "high", "low", "close"])
    return out.astype(
        {
            "open": float,
            "high": float,
            "low": float,
            "close": float,
            "volume": float,
        }
    )


def _payload_rows(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("data", "prices", "results"):
            value = payload.get(key)
            if isinstance(value, list):
                return value
    raise ValueError("EODHD price payload must be a list or contain a data list")


def _response_error_detail(response: Any) -> str:
    try:
        payload = response.json()
    except Exception:
        text = getattr(response, "text", "")
        return text[:200] if text else ""
    if isinstance(payload, dict):
        message = payload.get("message") or payload.get("error") or payload.get("code")
        return str(message) if message else ""
    text = getattr(response, "text", "")
    return text[:200] if text else ""


def _empty_daily_prices() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "session_date",
            "symbol",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "provider",
            "adjusted",
        ]
    )


def _empty_foreign_sessions() -> pd.DataFrame:
    return pd.DataFrame(
        columns=["session_date", "market", "symbol", "open", "close"]
    )
