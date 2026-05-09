"""Global multi-market universe model for symmetric coupling scans.

The original universe schema treats the US as the implicit "host" cause and
foreign markets as targets. The global universe model is symmetric: every
market is a node with its own session window, primary index, foreign-listed
proxies, and US-listed proxies. Directed pairs are derived from session
timing rather than configured by hand.

This intentionally mirrors `pipeline.Universe` rather than replacing it: the
US-anchored production universe stays in place for the live alert path. The
global universe is research-only.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from datetime import time as dtime, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


@dataclass(frozen=True)
class MarketNode:
    """One node in the global market graph.

    `local_open` and `local_close` are the regular-session open/close in
    `timezone`. `primary_index` is the symbol used as the cause/target of
    record. `foreign_listed_proxies` are tradable on the local exchange in
    the same session as the index. `us_listed_proxies` are US-listed ETFs
    that track this market and trade during US hours.
    """

    name: str
    region: str
    timezone: str
    primary_index: str
    foreign_listed_proxies: tuple[str, ...] = field(default_factory=tuple)
    us_listed_proxies: tuple[str, ...] = field(default_factory=tuple)
    fx_proxy: str = ""
    local_open: dtime = dtime(9, 30)
    local_close: dtime = dtime(16, 0)

    def session_window_utc(self, on_date) -> tuple[datetime, datetime]:
        """Return (open_utc, close_utc) datetimes for a given local session date."""

        tz = ZoneInfo(self.timezone)
        local_open = datetime.combine(on_date, self.local_open, tzinfo=tz)
        local_close = datetime.combine(on_date, self.local_close, tzinfo=tz)
        return local_open.astimezone(timezone.utc), local_close.astimezone(timezone.utc)

    @property
    def all_traded_symbols(self) -> tuple[str, ...]:
        return tuple([self.primary_index, *self.foreign_listed_proxies, *self.us_listed_proxies])


@dataclass(frozen=True)
class DirectedPair:
    """A directed cause -> target relationship grounded in session timing.

    `same_calendar_day` indicates whether the target session opens on the
    same UTC calendar day as the cause's close (Asia -> Europe / Asia -> US),
    versus the next UTC calendar day (US -> Asia, US -> Europe-next-day).

    `lead_hours` is the gap between cause-close and target-open in the
    reference window (computed for a representative non-DST date). Pairs with
    overlapping sessions are not produced.
    """

    cause: MarketNode
    target: MarketNode
    same_calendar_day: bool
    lead_hours: float

    @property
    def label(self) -> str:
        arrow = "->" if self.same_calendar_day else "->[+1d]"
        return f"{self.cause.name} {arrow} {self.target.name}"


@dataclass(frozen=True)
class GlobalUniverse:
    nodes: tuple[MarketNode, ...]

    @property
    def all_collect_symbols(self) -> tuple[str, ...]:
        seen: list[str] = []
        out: list[str] = []
        for node in self.nodes:
            for symbol in node.all_traded_symbols:
                if symbol and symbol not in seen:
                    seen.append(symbol)
                    out.append(symbol)
            if node.fx_proxy and node.fx_proxy not in seen:
                seen.append(node.fx_proxy)
                out.append(node.fx_proxy)
        return tuple(out)

    def directed_pairs(
        self,
        *,
        max_lead_hours: float = 24.0,
        min_lead_hours: float = 0.5,
        reference_date=None,
    ) -> tuple[DirectedPair, ...]:
        """Enumerate directed pairs from session-timing rules.

        For each ordered (cause, target) with cause != target:
        - Compute reference cause-close and target-open in UTC.
        - If close < open on the same UTC date and gap >= min_lead_hours:
          emit a same-calendar-day pair.
        - Otherwise compute the gap to the next UTC-day target-open:
          if gap <= max_lead_hours and >= min_lead_hours, emit a +1d pair.
        - Discard overlapping or unreasonably long-lead relationships.

        Caller can override `reference_date` for tests; defaults to a
        non-DST reference (mid-March in northern hemisphere is messy, so we
        use a UTC date that is mid-week and post-DST in both US and EU).
        """

        from datetime import date

        ref = reference_date or date(2026, 5, 6)
        out: list[DirectedPair] = []
        for cause in self.nodes:
            _, cause_close_utc = cause.session_window_utc(ref)
            for target in self.nodes:
                if target.name == cause.name:
                    continue
                target_open_utc, _ = target.session_window_utc(ref)
                same_day_gap = (target_open_utc - cause_close_utc).total_seconds() / 3600.0
                if min_lead_hours <= same_day_gap <= max_lead_hours:
                    out.append(
                        DirectedPair(
                            cause=cause,
                            target=target,
                            same_calendar_day=True,
                            lead_hours=round(same_day_gap, 2),
                        )
                    )
                    continue
                # Try next calendar day for cases where target_open is earlier in UTC.
                next_open_utc, _ = target.session_window_utc(ref + timedelta(days=1))
                next_day_gap = (next_open_utc - cause_close_utc).total_seconds() / 3600.0
                if min_lead_hours <= next_day_gap <= max_lead_hours:
                    out.append(
                        DirectedPair(
                            cause=cause,
                            target=target,
                            same_calendar_day=False,
                            lead_hours=round(next_day_gap, 2),
                        )
                    )
        return tuple(out)

    def by_name(self, name: str) -> MarketNode:
        for node in self.nodes:
            if node.name == name:
                return node
        raise KeyError(f"unknown market: {name}")


def load_global_universe(path: str | Path) -> GlobalUniverse:
    """Parse a TOML file describing global market nodes.

    Schema:

        [[markets]]
        name = "US"
        region = "Americas"
        timezone = "America/New_York"
        primary_index = "^GSPC"
        local_open = "09:30"
        local_close = "16:00"
        foreign_listed_proxies = ["UPRO", "TQQQ"]
        us_listed_proxies = ["SPY", "QQQ"]
        fx_proxy = ""
    """

    raw = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    nodes: list[MarketNode] = []
    for entry in raw.get("markets", []):
        nodes.append(
            MarketNode(
                name=entry["name"],
                region=entry.get("region", ""),
                timezone=entry["timezone"],
                primary_index=entry["primary_index"],
                foreign_listed_proxies=tuple(entry.get("foreign_listed_proxies", [])),
                us_listed_proxies=tuple(entry.get("us_listed_proxies", [])),
                fx_proxy=entry.get("fx_proxy", ""),
                local_open=_parse_clock(entry.get("local_open", "09:30")),
                local_close=_parse_clock(entry.get("local_close", "16:00")),
            )
        )
    return GlobalUniverse(nodes=tuple(nodes))


def _parse_clock(text: str) -> dtime:
    hour, minute = (int(part) for part in text.split(":"))
    return dtime(hour, minute)
