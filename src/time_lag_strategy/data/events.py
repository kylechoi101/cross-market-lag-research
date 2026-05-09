from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time
from zoneinfo import ZoneInfo

import pandas as pd


@dataclass(frozen=True)
class EventTables:
    features_a_t: pd.DataFrame
    labels_b_t_plus_1: pd.DataFrame
    labels_t_t_plus_1: pd.DataFrame


def build_event_tables(
    *,
    us_bars: pd.DataFrame,
    proxy_bars: pd.DataFrame,
    foreign_sessions: pd.DataFrame,
    us_symbols: list[str],
    proxy_symbols: list[str],
    foreign_market_by_proxy: dict[str, str],
    event_time: time = time(15, 50),
    us_timezone: str = "America/New_York",
    vix_bars: pd.DataFrame | None = None,
    sector_bars: pd.DataFrame | None = None,
    sector_symbols: list[str] | None = None,
    fx_bars: pd.DataFrame | None = None,
    fx_symbol_by_proxy: dict[str, str] | None = None,
) -> EventTables:
    """Build A_t features and exact B_t+1/T_t+1 labels from timestamped bars.

    Intraday features are cut at ``event_time`` in New York time. Labels are
    computed from the next foreign local session and the next US session for the
    proxy ETF. This function intentionally never shifts whole daily rows.

    Optional extra features (VIX, sectors, FX, prior-B) are included when
    the corresponding data frames are supplied.
    """

    us = _normalize_bars(us_bars, us_timezone)
    proxy = _normalize_bars(proxy_bars, us_timezone)
    foreign = _normalize_foreign_sessions(foreign_sessions)
    vix = _normalize_bars(vix_bars, us_timezone) if vix_bars is not None and not vix_bars.empty else None
    sectors = _normalize_bars(sector_bars, us_timezone) if sector_bars is not None and not sector_bars.empty else None
    fx = _normalize_bars(fx_bars, us_timezone) if fx_bars is not None and not fx_bars.empty else None

    feature_rows: list[dict[str, object]] = []
    b_label_rows: list[dict[str, object]] = []
    t_label_rows: list[dict[str, object]] = []

    event_dates = sorted(
        set(us.loc[us["symbol"].isin(us_symbols), "event_date"])
        & set(proxy.loc[proxy["symbol"].isin(proxy_symbols), "event_date"])
    )

    for event_date in event_dates:
        us_features, us_latest = _intraday_feature_block(
            us, event_date, event_time, us_symbols
        )
        if not us_features:
            continue

        # ---- VIX change feature ----
        vix_features: dict[str, float] = {}
        if vix is not None:
            vix_features = _vix_change_feature(vix, event_date, event_time)

        # ---- Sector ETF features ----
        sector_features: dict[str, float] = {}
        if sectors is not None and sector_symbols:
            sector_features, _ = _intraday_feature_block(
                sectors, event_date, event_time, sector_symbols
            )

        for proxy_symbol in proxy_symbols:
            proxy_features, proxy_latest = _intraday_feature_block(
                proxy, event_date, event_time, [proxy_symbol]
            )
            if not proxy_features:
                continue

            latest = max([ts for ts in [us_latest, proxy_latest] if ts is not None])
            row: dict[str, object] = {
                "event_date": event_date,
                "event_time_et": event_time.isoformat(timespec="minutes"),
                "proxy_symbol": proxy_symbol,
                "latest_feature_timestamp_utc": latest,
            }
            row.update(us_features)
            row.update(proxy_features)
            row.update(vix_features)
            row.update(sector_features)

            # ---- FX return feature ----
            if fx is not None and fx_symbol_by_proxy:
                fx_sym = fx_symbol_by_proxy.get(proxy_symbol)
                if fx_sym:
                    fx_feat = _fx_return_feature(fx, event_date, event_time, fx_sym)
                    row.update(fx_feat)

            # ---- Prior B session return feature ----
            market = foreign_market_by_proxy[proxy_symbol]
            prior_b = _prior_foreign_return(foreign, event_date, market)
            if prior_b is not None:
                row["prior_b_return"] = prior_b

            feature_rows.append(row)

            b_label = _next_foreign_label(foreign, event_date, market, proxy_symbol)
            if b_label is not None:
                b_label_rows.append(b_label)

            t_label = _next_proxy_label(proxy, event_date, event_time, proxy_symbol)
            if t_label is not None:
                t_label_rows.append(t_label)

    return EventTables(
        features_a_t=pd.DataFrame(feature_rows),
        labels_b_t_plus_1=pd.DataFrame(b_label_rows),
        labels_t_t_plus_1=pd.DataFrame(t_label_rows),
    )


def build_daily_event_tables(
    *,
    daily_prices: pd.DataFrame,
    us_symbols: list[str],
    proxy_symbols: list[str],
    foreign_market_by_proxy: dict[str, str],
    foreign_symbol_by_market: dict[str, str],
    event_time: time = time(15, 50),
    us_timezone: str = "America/New_York",
    vix_symbols: list[str] | None = None,
    sector_symbols: list[str] | None = None,
    fx_symbol_by_proxy: dict[str, str] | None = None,
) -> EventTables:
    """Build research event tables from daily OHLCV prices.

    This is a long-history research approximation. It preserves the existing
    ``*_intraday_return_to_event`` schema by using daily close/open returns as
    the event-time return proxy, with timestamps set to the configured US event
    time for compatibility with downstream freshness/audit fields.
    """

    prices = _normalize_daily_prices(daily_prices)
    foreign = _daily_prices_to_foreign_sessions(
        prices,
        foreign_symbol_by_market=foreign_symbol_by_market,
    )
    vix_symbols = vix_symbols or []
    sector_symbols = sector_symbols or []
    fx_symbols = list(fx_symbol_by_proxy.values()) if fx_symbol_by_proxy else []

    feature_rows: list[dict[str, object]] = []
    b_label_rows: list[dict[str, object]] = []
    t_label_rows: list[dict[str, object]] = []

    event_dates = sorted(
        set(prices.loc[prices["symbol"].isin(us_symbols), "session_date"])
        & set(prices.loc[prices["symbol"].isin(proxy_symbols), "session_date"])
    )

    for event_date in event_dates:
        us_features = _daily_feature_block(prices, event_date, us_symbols)
        if not us_features:
            continue
        vix_features = {}
        if vix_symbols:
            vix_features = _daily_vix_change_feature(prices, event_date, vix_symbols)
        sector_features = _daily_feature_block(prices, event_date, sector_symbols)

        for proxy_symbol in proxy_symbols:
            proxy_features = _daily_feature_block(prices, event_date, [proxy_symbol])
            if not proxy_features:
                continue
            latest = _event_timestamp_utc(event_date, event_time, us_timezone)
            row: dict[str, object] = {
                "event_date": event_date,
                "event_time_et": event_time.isoformat(timespec="minutes"),
                "proxy_symbol": proxy_symbol,
                "latest_feature_timestamp_utc": latest,
            }
            row.update(us_features)
            row.update(proxy_features)
            row.update(vix_features)
            row.update(sector_features)

            if fx_symbol_by_proxy:
                fx_sym = fx_symbol_by_proxy.get(proxy_symbol)
                if fx_sym:
                    row.update(_daily_fx_return_feature(prices, event_date, fx_sym))

            market = foreign_market_by_proxy[proxy_symbol]
            prior_b = _prior_foreign_return(foreign, event_date, market)
            if prior_b is not None:
                row["prior_b_return"] = prior_b

            feature_rows.append(row)

            b_label = _next_foreign_label(foreign, event_date, market, proxy_symbol)
            if b_label is not None:
                b_label_rows.append(b_label)

            t_label = _next_proxy_daily_label(
                prices,
                event_date,
                event_time,
                proxy_symbol,
                us_timezone,
            )
            if t_label is not None:
                t_label_rows.append(t_label)

    return EventTables(
        features_a_t=pd.DataFrame(feature_rows),
        labels_b_t_plus_1=pd.DataFrame(b_label_rows),
        labels_t_t_plus_1=pd.DataFrame(t_label_rows),
    )


def _normalize_bars(frame: pd.DataFrame, us_timezone: str) -> pd.DataFrame:
    if frame.empty:
        return frame.copy()
    required = {"timestamp", "symbol", "open", "high", "low", "close", "volume"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"bar frame missing columns: {sorted(missing)}")

    out = frame.copy()
    timestamps = out["timestamp"].map(pd.Timestamp)
    for ts in timestamps:
        if ts.tzinfo is None or ts.tzinfo.utcoffset(ts.to_pydatetime()) is None:
            raise ValueError("bar timestamps must be timezone-aware")
    out["timestamp_utc"] = pd.to_datetime(timestamps, utc=True)
    local = out["timestamp_utc"].dt.tz_convert(ZoneInfo(us_timezone))
    out["event_date"] = local.dt.date
    out["local_time"] = local.dt.time
    return out.sort_values(["symbol", "timestamp_utc"]).reset_index(drop=True)


def _normalize_foreign_sessions(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.empty:
        return pd.DataFrame(
            columns=["session_date", "market", "symbol", "open", "close"]
        )
    required = {"session_date", "market", "symbol", "open", "close"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"foreign session frame missing columns: {sorted(missing)}")
    out = frame.copy()
    out["session_date"] = pd.to_datetime(out["session_date"]).dt.date
    return out.sort_values(["market", "session_date"]).reset_index(drop=True)


def _normalize_daily_prices(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.empty:
        return pd.DataFrame(
            columns=["session_date", "symbol", "open", "high", "low", "close", "volume"]
        )
    required = {"session_date", "symbol", "open", "high", "low", "close", "volume"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"daily price frame missing columns: {sorted(missing)}")
    out = frame.copy()
    out["session_date"] = pd.to_datetime(out["session_date"]).dt.date
    return out.sort_values(["symbol", "session_date"]).reset_index(drop=True)


def _intraday_feature_block(
    bars: pd.DataFrame,
    event_date,
    event_time: time,
    symbols: list[str],
) -> tuple[dict[str, float], pd.Timestamp | None]:
    values: dict[str, float] = {}
    latest: pd.Timestamp | None = None
    for symbol in symbols:
        day = bars[
            (bars["symbol"] == symbol)
            & (bars["event_date"] == event_date)
            & (bars["local_time"] <= event_time)
        ].sort_values("timestamp_utc")
        if day.empty:
            continue
        first = float(day.iloc[0]["open"])
        last = float(day.iloc[-1]["close"])
        if first == 0:
            continue
        safe_symbol = _safe_column_symbol(symbol)
        values[f"{safe_symbol}_intraday_return_to_event"] = round(last / first - 1.0, 12)
        values[f"{safe_symbol}_event_volume"] = float(day["volume"].sum())
        values[f"{safe_symbol}_event_high_low_range"] = round(
            float(day["high"].max()) / float(day["low"].min()) - 1.0, 12
        )
        ts = day.iloc[-1]["timestamp_utc"]
        latest = ts if latest is None else max(latest, ts)
    return values, latest


def _daily_feature_block(
    prices: pd.DataFrame,
    event_date,
    symbols: list[str],
) -> dict[str, float]:
    values: dict[str, float] = {}
    for symbol in symbols:
        day = prices[
            (prices["symbol"] == symbol) & (prices["session_date"] == event_date)
        ]
        if day.empty:
            continue
        row = day.iloc[-1]
        first = float(row["open"])
        last = float(row["close"])
        low = float(row["low"])
        if first == 0 or low == 0:
            continue
        safe_symbol = _safe_column_symbol(symbol)
        values[f"{safe_symbol}_intraday_return_to_event"] = round(last / first - 1.0, 12)
        values[f"{safe_symbol}_event_volume"] = float(row["volume"])
        values[f"{safe_symbol}_event_high_low_range"] = round(
            float(row["high"]) / low - 1.0, 12
        )
    return values


def _daily_vix_change_feature(
    prices: pd.DataFrame,
    event_date,
    vix_symbols: list[str],
) -> dict[str, float]:
    features = _daily_feature_block(prices, event_date, vix_symbols[:1])
    if not features:
        return {}
    first_key = next(
        (
            key
            for key in features
            if key.endswith("_intraday_return_to_event")
        ),
        "",
    )
    if not first_key:
        return {}
    return {"vix_intraday_change": features[first_key]}


def _daily_fx_return_feature(
    prices: pd.DataFrame,
    event_date,
    fx_symbol: str,
) -> dict[str, float]:
    features = _daily_feature_block(prices, event_date, [fx_symbol])
    safe = _safe_column_symbol(fx_symbol)
    key = f"{safe}_intraday_return_to_event"
    if key not in features:
        return {}
    return {f"{safe}_fx_return": features[key]}


def _next_foreign_label(
    foreign: pd.DataFrame,
    event_date,
    market: str,
    proxy_symbol: str,
) -> dict[str, object] | None:
    candidates = foreign[
        (foreign["market"] == market) & (foreign["session_date"] > event_date)
    ].sort_values("session_date")
    if candidates.empty:
        return None
    row = candidates.iloc[0]
    if float(row["open"]) == 0:
        return None
    return {
        "event_date": event_date,
        "proxy_symbol": proxy_symbol,
        "market": market,
        "foreign_symbol": row["symbol"],
        "target_date": row["session_date"],
        "return_b_t_plus_1": round(float(row["close"]) / float(row["open"]) - 1.0, 12),
    }


def _next_proxy_label(
    proxy: pd.DataFrame,
    event_date,
    event_time: time,
    proxy_symbol: str,
) -> dict[str, object] | None:
    """Compute the T_t+1 label: return from event-time close to next-session close.

    Entry price: the close of the last bar on ``event_date`` at or before
    ``event_time`` (i.e. the price you'd buy at ~15:50 ET).

    Exit price: the close of the **last bar** on the next trading session.
    This is intentionally *not* the next-day open — the strategy definition
    is close-to-close, meaning the return captures the overnight gap and the
    full next trading session.  For leveraged ETFs (e.g. KORU 3×), this
    matters: the overnight gap and intraday rebalancing both contribute to
    the measured return.
    """
    event_day = proxy[
        (proxy["symbol"] == proxy_symbol)
        & (proxy["event_date"] == event_date)
        & (proxy["local_time"] <= event_time)
    ].sort_values("timestamp_utc")
    if event_day.empty:
        return None
    entry_price = float(event_day.iloc[-1]["close"])
    if entry_price == 0:
        return None
    next_dates = sorted(
        date
        for date in proxy.loc[proxy["symbol"] == proxy_symbol, "event_date"].unique()
        if date > event_date
    )
    if not next_dates:
        return None
    exit_day = proxy[
        (proxy["symbol"] == proxy_symbol) & (proxy["event_date"] == next_dates[0])
    ].sort_values("timestamp_utc")
    if exit_day.empty:
        return None
    exit_row = exit_day.iloc[-1]
    exit_price = float(exit_row["close"])
    return {
        "event_date": event_date,
        "proxy_symbol": proxy_symbol,
        "entry_timestamp_utc": event_day.iloc[-1]["timestamp_utc"],
        "entry_price": entry_price,
        "exit_timestamp_utc": exit_row["timestamp_utc"],
        "exit_price": exit_price,
        "return_t_t_plus_1": exit_price / entry_price - 1.0,
    }


def _next_proxy_daily_label(
    prices: pd.DataFrame,
    event_date,
    event_time: time,
    proxy_symbol: str,
    us_timezone: str,
) -> dict[str, object] | None:
    event_day = prices[
        (prices["symbol"] == proxy_symbol) & (prices["session_date"] == event_date)
    ]
    if event_day.empty:
        return None
    entry_price = float(event_day.iloc[-1]["close"])
    if entry_price == 0:
        return None
    next_dates = sorted(
        date
        for date in prices.loc[prices["symbol"] == proxy_symbol, "session_date"].unique()
        if date > event_date
    )
    if not next_dates:
        return None
    exit_day = prices[
        (prices["symbol"] == proxy_symbol) & (prices["session_date"] == next_dates[0])
    ]
    if exit_day.empty:
        return None
    exit_price = float(exit_day.iloc[-1]["close"])
    return {
        "event_date": event_date,
        "proxy_symbol": proxy_symbol,
        "entry_timestamp_utc": _event_timestamp_utc(
            event_date,
            event_time,
            us_timezone,
        ),
        "entry_price": entry_price,
        "exit_timestamp_utc": _event_timestamp_utc(
            next_dates[0],
            event_time,
            us_timezone,
        ),
        "exit_price": exit_price,
        "return_t_t_plus_1": exit_price / entry_price - 1.0,
    }


def _vix_change_feature(
    vix_bars: pd.DataFrame,
    event_date,
    event_time: time,
) -> dict[str, float]:
    """Compute VIX intraday change as a feature."""
    day = vix_bars[
        (vix_bars["event_date"] == event_date)
        & (vix_bars["local_time"] <= event_time)
    ].sort_values("timestamp_utc")
    if day.empty:
        return {}
    first = float(day.iloc[0]["open"])
    last = float(day.iloc[-1]["close"])
    if first == 0:
        return {}
    return {"vix_intraday_change": round(last / first - 1.0, 12)}


def _fx_return_feature(
    fx_bars: pd.DataFrame,
    event_date,
    event_time: time,
    fx_symbol: str,
) -> dict[str, float]:
    """Compute FX intraday return for a given currency pair."""
    day = fx_bars[
        (fx_bars["symbol"] == fx_symbol)
        & (fx_bars["event_date"] == event_date)
        & (fx_bars["local_time"] <= event_time)
    ].sort_values("timestamp_utc")
    if day.empty:
        return {}
    first = float(day.iloc[0]["open"])
    last = float(day.iloc[-1]["close"])
    if first == 0:
        return {}
    safe = _safe_column_symbol(fx_symbol)
    return {f"{safe}_fx_return": round(last / first - 1.0, 12)}


def _prior_foreign_return(
    foreign: pd.DataFrame,
    event_date,
    market: str,
) -> float | None:
    """Return the most recent foreign session return on or before event_date."""
    candidates = foreign[
        (foreign["market"] == market) & (foreign["session_date"] <= event_date)
    ].sort_values("session_date")
    if candidates.empty:
        return None
    row = candidates.iloc[-1]
    if float(row["open"]) == 0:
        return None
    return round(float(row["close"]) / float(row["open"]) - 1.0, 12)


def _daily_prices_to_foreign_sessions(
    daily_prices: pd.DataFrame,
    *,
    foreign_symbol_by_market: dict[str, str],
) -> pd.DataFrame:
    if daily_prices.empty or not foreign_symbol_by_market:
        return pd.DataFrame(
            columns=["session_date", "market", "symbol", "open", "close"]
        )
    market_by_symbol = {
        symbol: market for market, symbol in foreign_symbol_by_market.items()
    }
    out = daily_prices[daily_prices["symbol"].isin(market_by_symbol)].copy()
    if out.empty:
        return pd.DataFrame(
            columns=["session_date", "market", "symbol", "open", "close"]
        )
    out["market"] = out["symbol"].map(market_by_symbol)
    out = out[["session_date", "market", "symbol", "open", "close"]]
    return out.sort_values(["market", "session_date"]).reset_index(drop=True)


def _event_timestamp_utc(event_date, event_time: time, us_timezone: str) -> pd.Timestamp:
    local = datetime.combine(event_date, event_time).replace(
        tzinfo=ZoneInfo(us_timezone)
    )
    return pd.Timestamp(local).tz_convert("UTC")


def _safe_column_symbol(symbol: str) -> str:
    return symbol.replace("^", "").replace("-", "_").replace(".", "_")
