from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date
from typing import Any, Protocol
from urllib.parse import quote

import pandas as pd
import requests


@dataclass(frozen=True)
class GuruFocusPriceRequest:
    symbols: list[str]
    start_date: str | date | None = None
    end_date: str | date | None = None


class _HttpSession(Protocol):
    def get(
        self,
        url: str,
        *,
        headers: dict[str, str],
        params: dict[str, str],
        timeout: int,
    ):
        ...


class GuruFocusProvider:
    """Adapter for GuruFocus Data API daily OHLC prices."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        api_key_env: str = "GURUFOCUS_API_KEY",
        base_url: str = "https://api.gurufocus.com/data",
        session: _HttpSession | None = None,
        timeout: int = 30,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.environ.get(api_key_env, "")
        self.api_key_env = api_key_env
        self.base_url = base_url.rstrip("/")
        self.session = session if session is not None else requests.Session()
        self.timeout = timeout

    def download_daily_prices(self, request: GuruFocusPriceRequest) -> pd.DataFrame:
        """Download daily OHLC price rows for all requested symbols."""
        if not self.api_key:
            raise ValueError(f"missing GuruFocus API key in {self.api_key_env}")

        rows: list[pd.DataFrame] = []
        for symbol in request.symbols:
            payload = self._get_price_payload(symbol, request)
            rows.append(_normalize_daily_price_payload(payload, symbol))

        if not rows:
            return _empty_daily_prices()
        out = pd.concat(rows, ignore_index=True)
        if out.empty:
            return _empty_daily_prices()
        return out.sort_values(["symbol", "session_date"]).reset_index(drop=True)

    def _get_price_payload(
        self,
        symbol: str,
        request: GuruFocusPriceRequest,
    ) -> Any:
        url = f"{self.base_url}/stocks/{quote(symbol, safe='')}/price"
        response = self.session.get(
            url,
            headers={"Authorization": self.api_key},
            params=_price_params(request),
            timeout=self.timeout,
        )
        try:
            response.raise_for_status()
        except requests.HTTPError as exc:
            status = getattr(response, "status_code", "unknown")
            detail = _response_error_detail(response)
            raise RuntimeError(
                f"GuruFocus price request failed for {symbol}: HTTP {status} {detail}"
            ) from exc
        return response.json()


def daily_prices_to_foreign_sessions(
    daily_prices: pd.DataFrame,
    *,
    market_by_symbol: dict[str, str],
) -> pd.DataFrame:
    """Convert daily price rows into the event builder's foreign-session schema."""
    if daily_prices.empty:
        return _empty_foreign_sessions()

    out = daily_prices[daily_prices["symbol"].isin(market_by_symbol)].copy()
    if out.empty:
        return _empty_foreign_sessions()

    out["session_date"] = pd.to_datetime(out["session_date"]).dt.date
    out["market"] = out["symbol"].map(market_by_symbol)
    out = out[["session_date", "market", "symbol", "open", "close"]]
    return out.sort_values(["market", "session_date"]).reset_index(drop=True)


def _price_params(request: GuruFocusPriceRequest) -> dict[str, str]:
    params: dict[str, str] = {}
    if request.start_date is not None:
        params["start_date"] = _format_date(request.start_date)
    if request.end_date is not None:
        params["end_date"] = _format_date(request.end_date)
    return params


def _format_date(value: str | date) -> str:
    if isinstance(value, date):
        return value.isoformat()
    return value


def _normalize_daily_price_payload(payload: Any, symbol: str) -> pd.DataFrame:
    data = _payload_rows(payload)
    if not data:
        return _empty_daily_prices()

    frame = pd.DataFrame(data)
    required = {"date", "open", "high", "low", "close"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"GuruFocus price payload missing columns: {sorted(missing)}")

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
        }
    )
    out = out.dropna(subset=["session_date", "open", "high", "low", "close"])
    return out.astype(
        {"open": float, "high": float, "low": float, "close": float, "volume": float}
    )


def _payload_rows(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("data", "prices", "results"):
            value = payload.get(key)
            if isinstance(value, list):
                return value
    raise ValueError("GuruFocus price payload must be a list or contain a data list")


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
        columns=["session_date", "symbol", "open", "high", "low", "close", "volume"]
    )


def _empty_foreign_sessions() -> pd.DataFrame:
    return pd.DataFrame(
        columns=["session_date", "market", "symbol", "open", "close"]
    )
