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
class PolygonBarsRequest:
    symbols: list[str]
    start_date: str | date
    end_date: str | date
    multiplier: int = 5
    timespan: str = "minute"
    adjusted: bool = True
    limit: int = 50_000


class _HttpSession(Protocol):
    def get(self, url: str, *, params: dict[str, str], timeout: int):
        ...


class PolygonProvider:
    """Adapter for Polygon/Massive aggregate OHLC bars."""

    capabilities = ProviderCapabilities(
        provider_name="polygon",
        daily=True,
        intraday=True,
        realtime=True,
        calendar=False,
        adjusted_prices=True,
        timezone="America/New_York",
    )

    def __init__(
        self,
        *,
        api_key: str | None = None,
        api_key_env: str = "POLYGON_API_KEY",
        base_url: str = "https://api.polygon.io",
        session: _HttpSession | None = None,
        timeout: int = 30,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.environ.get(api_key_env, "")
        self.api_key_env = api_key_env
        self.base_url = base_url.rstrip("/")
        self.session = session if session is not None else requests.Session()
        self.timeout = timeout

    def download_aggregate_bars(self, request: PolygonBarsRequest) -> pd.DataFrame:
        if not self.api_key:
            raise ValueError(f"missing Polygon API key in {self.api_key_env}")

        rows: list[pd.DataFrame] = []
        for symbol in request.symbols:
            payload = self._get_aggregate_payload(symbol, request)
            rows.append(_normalize_aggregate_payload(payload, symbol, request.adjusted))

        if not rows:
            return _empty_bars()
        out = pd.concat(rows, ignore_index=True)
        if out.empty:
            return _empty_bars()
        return out.sort_values(["symbol", "timestamp"]).reset_index(drop=True)

    def _get_aggregate_payload(self, symbol: str, request: PolygonBarsRequest) -> Any:
        url = (
            f"{self.base_url}/v2/aggs/ticker/{quote(symbol, safe='')}/range/"
            f"{request.multiplier}/{quote(request.timespan, safe='')}/"
            f"{_format_date(request.start_date)}/{_format_date(request.end_date)}"
        )
        response = self.session.get(
            url,
            params={
                "adjusted": "true" if request.adjusted else "false",
                "sort": "asc",
                "limit": str(request.limit),
                "apiKey": self.api_key,
            },
            timeout=self.timeout,
        )
        try:
            response.raise_for_status()
        except requests.HTTPError as exc:
            status = getattr(response, "status_code", "unknown")
            detail = _response_error_detail(response)
            raise RuntimeError(
                f"Polygon aggregate request failed for {symbol}: HTTP {status} {detail}"
            ) from exc
        return response.json()


def _normalize_aggregate_payload(
    payload: Any,
    symbol: str,
    adjusted: bool,
) -> pd.DataFrame:
    results = payload.get("results", []) if isinstance(payload, dict) else []
    if not results:
        return _empty_bars()

    frame = pd.DataFrame(results)
    required = {"t", "o", "h", "l", "c", "v"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Polygon aggregate payload missing columns: {sorted(missing)}")

    return pd.DataFrame(
        {
            "timestamp": pd.to_datetime(frame["t"], unit="ms", utc=True),
            "symbol": symbol,
            "open": pd.to_numeric(frame["o"], errors="coerce"),
            "high": pd.to_numeric(frame["h"], errors="coerce"),
            "low": pd.to_numeric(frame["l"], errors="coerce"),
            "close": pd.to_numeric(frame["c"], errors="coerce"),
            "volume": pd.to_numeric(frame["v"], errors="coerce").fillna(0.0),
            "provider": "polygon",
            "adjusted": bool(adjusted),
        }
    ).dropna(subset=["timestamp", "open", "high", "low", "close"])


def _format_date(value: str | date) -> str:
    return value.isoformat() if isinstance(value, date) else value


def _response_error_detail(response: Any) -> str:
    try:
        payload = response.json()
    except Exception:
        text = getattr(response, "text", "")
        return text[:200] if text else ""
    if isinstance(payload, dict):
        message = payload.get("message") or payload.get("error") or payload.get("status")
        return str(message) if message else ""
    text = getattr(response, "text", "")
    return text[:200] if text else ""


def _empty_bars() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "timestamp",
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
