from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
import yfinance as yf


@dataclass(frozen=True)
class YFinanceRequest:
    symbols: list[str]
    period: str = "60d"
    interval: str = "5m"
    prepost: bool = False
    auto_adjust: bool = True


@dataclass(frozen=True)
class YFinanceDailyRequest:
    symbols: list[str]
    period: str = "max"
    auto_adjust: bool = True


class YFinanceProvider:
    """Thin adapter around yfinance so paid data sources can replace it later."""

    def download_bars(self, request: YFinanceRequest) -> pd.DataFrame:
        data = yf.download(
            tickers=" ".join(request.symbols),
            period=request.period,
            interval=request.interval,
            prepost=request.prepost,
            auto_adjust=request.auto_adjust,
            group_by="ticker",
            progress=False,
            threads=True,
        )
        return self._normalize_download(data, request.symbols)

    def download_daily_prices(self, request: YFinanceDailyRequest) -> pd.DataFrame:
        data = yf.download(
            tickers=" ".join(request.symbols),
            period=request.period,
            interval="1d",
            auto_adjust=request.auto_adjust,
            group_by="ticker",
            progress=False,
            threads=True,
        )
        return self._normalize_daily_download(
            data,
            request.symbols,
            adjusted=request.auto_adjust,
        )

    @staticmethod
    def _normalize_download(data: pd.DataFrame, symbols: list[str]) -> pd.DataFrame:
        rows: list[pd.DataFrame] = []
        if data.empty:
            return pd.DataFrame(
                columns=["timestamp", "symbol", "open", "high", "low", "close", "volume"]
            )
        if isinstance(data.columns, pd.MultiIndex):
            for symbol in symbols:
                if symbol not in data.columns.get_level_values(0):
                    continue
                chunk = data[symbol].reset_index()
                chunk["symbol"] = symbol
                rows.append(chunk)
        else:
            chunk = data.reset_index()
            chunk["symbol"] = symbols[0]
            rows.append(chunk)
        if not rows:
            return pd.DataFrame()
        out = pd.concat(rows, ignore_index=True)
        out = out.rename(
            columns={
                "Datetime": "timestamp",
                "Date": "timestamp",
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume",
            }
        )
        return out[["timestamp", "symbol", "open", "high", "low", "close", "volume"]]

    @staticmethod
    def _normalize_daily_download(
        data: pd.DataFrame,
        symbols: list[str],
        *,
        adjusted: bool,
    ) -> pd.DataFrame:
        rows: list[pd.DataFrame] = []
        if data.empty:
            return _empty_daily_prices()
        if isinstance(data.columns, pd.MultiIndex):
            for symbol in symbols:
                if symbol not in data.columns.get_level_values(0):
                    continue
                chunk = data[symbol].reset_index()
                chunk["symbol"] = symbol
                rows.append(chunk)
        else:
            chunk = data.reset_index()
            chunk["symbol"] = symbols[0]
            rows.append(chunk)
        if not rows:
            return _empty_daily_prices()
        out = pd.concat(rows, ignore_index=True)
        out = out.rename(
            columns={
                "Datetime": "session_date",
                "Date": "session_date",
                "index": "session_date",
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume",
            }
        )
        required = ["session_date", "symbol", "open", "high", "low", "close", "volume"]
        missing = [col for col in required if col not in out.columns]
        if missing:
            raise ValueError(f"daily download missing columns: {missing}")
        result = out[required].copy()
        result["session_date"] = pd.to_datetime(result["session_date"]).dt.date
        for column in ["open", "high", "low", "close", "volume"]:
            result[column] = pd.to_numeric(result[column], errors="coerce")
        result = result.dropna(subset=["session_date", "open", "high", "low", "close"])
        result["volume"] = result["volume"].fillna(0.0)
        result["provider"] = "yfinance"
        result["adjusted"] = bool(adjusted)
        return result.astype(
            {
                "open": float,
                "high": float,
                "low": float,
                "close": float,
                "volume": float,
            }
        ).reset_index(drop=True)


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
