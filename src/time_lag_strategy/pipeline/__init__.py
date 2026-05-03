"""Parse universe TOML configuration into structured Python objects."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from datetime import time
from pathlib import Path


@dataclass(frozen=True)
class HostConfig:
    market: str
    timezone: str
    event_time: time
    index_symbols: list[str]
    volatility_symbols: list[str]
    index_etf_symbols: list[str]
    sector_symbols: list[str]


@dataclass(frozen=True)
class ForeignMarket:
    name: str
    timezone: str
    foreign_symbol: str
    proxies: list[str]
    leveraged_proxies: list[str]
    fx_proxy: str


@dataclass(frozen=True)
class Universe:
    host: HostConfig
    markets: list[ForeignMarket]

    @property
    def all_collect_symbols(self) -> list[str]:
        """Every symbol that should be downloaded for data collection."""
        symbols: list[str] = []
        symbols.extend(self.host.index_etf_symbols)
        symbols.extend(self.host.volatility_symbols)
        symbols.extend(self.host.sector_symbols)
        for market in self.markets:
            symbols.extend(market.proxies)
            if market.fx_proxy:
                symbols.append(market.fx_proxy)
        return sorted(set(symbols))

    @property
    def us_feature_symbols(self) -> list[str]:
        """US index ETF symbols used as features (QQQ, SPY, DIA)."""
        return list(self.host.index_etf_symbols)

    @property
    def all_proxy_symbols(self) -> list[str]:
        """All proxy ETF symbols across all markets."""
        proxies: list[str] = []
        for market in self.markets:
            proxies.extend(market.proxies)
        return proxies

    @property
    def foreign_market_by_proxy(self) -> dict[str, str]:
        """Map proxy symbol → foreign market name."""
        mapping: dict[str, str] = {}
        for market in self.markets:
            for proxy in market.proxies:
                mapping[proxy] = market.name
        return mapping

    @property
    def fx_symbol_by_proxy(self) -> dict[str, str]:
        """Map proxy symbol → FX proxy symbol."""
        mapping: dict[str, str] = {}
        for market in self.markets:
            for proxy in market.proxies:
                mapping[proxy] = market.fx_proxy
        return mapping

    @property
    def leveraged_proxies(self) -> set[str]:
        """Set of all leveraged proxy symbols."""
        result: set[str] = set()
        for market in self.markets:
            result.update(market.leveraged_proxies)
        return result

    def market_for_proxy(self, proxy_symbol: str) -> ForeignMarket | None:
        """Look up the ForeignMarket for a given proxy symbol."""
        for market in self.markets:
            if proxy_symbol in market.proxies:
                return market
        return None


def load_universe(path: str | Path) -> Universe:
    """Parse a universe TOML file into a Universe object."""
    raw = tomllib.loads(Path(path).read_text())

    host_raw = raw["host"]
    hour, minute = (int(x) for x in host_raw["event_time_et"].split(":"))
    symbols = host_raw.get("symbols", {})
    host = HostConfig(
        market=host_raw["market"],
        timezone=host_raw["timezone"],
        event_time=time(hour, minute),
        index_symbols=symbols.get("indices", []),
        volatility_symbols=symbols.get("volatility", []),
        index_etf_symbols=symbols.get("index_etfs", []),
        sector_symbols=symbols.get("sectors", []),
    )

    markets: list[ForeignMarket] = []
    for m in raw.get("markets", []):
        markets.append(
            ForeignMarket(
                name=m["name"],
                timezone=m["timezone"],
                foreign_symbol=m["foreign_symbol"],
                proxies=m.get("proxies", []),
                leveraged_proxies=m.get("leveraged_proxies", []),
                fx_proxy=m.get("fx_proxy", ""),
            )
        )

    return Universe(host=host, markets=markets)
