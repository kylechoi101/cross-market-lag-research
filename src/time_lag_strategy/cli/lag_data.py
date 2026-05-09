from __future__ import annotations

import argparse
from pathlib import Path

from time_lag_strategy.data.gurufocus_provider import (
    GuruFocusPriceRequest,
    GuruFocusProvider,
)
from time_lag_strategy.data.yfinance_provider import YFinanceProvider, YFinanceRequest
from time_lag_strategy.storage.duckdb_store import MarketDataStore


def main() -> None:
    parser = argparse.ArgumentParser(prog="lag-data")
    sub = parser.add_subparsers(dest="command", required=True)

    collect_history = sub.add_parser("collect-history")
    collect_history.add_argument("--symbols", nargs="+", required=True)
    collect_history.add_argument("--period", default="60d")
    collect_history.add_argument("--interval", default="5m")
    collect_history.add_argument("--db", default="data/lag.duckdb")
    collect_history.add_argument("--parquet-dir", default="data/parquet")
    collect_history.add_argument("--table", default="bars_raw")

    collect_live = sub.add_parser("collect-live")
    collect_live.add_argument("--symbols", nargs="+", required=True)
    collect_live.add_argument("--db", default="data/lag.duckdb")
    collect_live.add_argument("--parquet-dir", default="data/parquet")
    collect_live.add_argument("--table", default="bars_raw")

    collect_gurufocus = sub.add_parser("collect-gurufocus-prices")
    collect_gurufocus.add_argument("--symbols", nargs="+", required=True)
    collect_gurufocus.add_argument("--start-date")
    collect_gurufocus.add_argument("--end-date")
    collect_gurufocus.add_argument("--api-key-env", default="GURUFOCUS_API_KEY")
    collect_gurufocus.add_argument("--db", default="data/lag.duckdb")
    collect_gurufocus.add_argument("--parquet-dir", default="data/parquet")
    collect_gurufocus.add_argument("--table", default="daily_prices")

    collect_bloomberg = sub.add_parser("collect-bloomberg")
    collect_bloomberg.add_argument("--directory", default="data/raw/bloomberg")
    collect_bloomberg.add_argument("--pattern", default="grid1_*.xlsx")
    collect_bloomberg.add_argument("--db", default="data/lag.duckdb")
    collect_bloomberg.add_argument("--parquet-dir", default="data/parquet")
    collect_bloomberg.add_argument("--table", default="daily_prices")

    collect_daily_yfinance = sub.add_parser("collect-daily-yfinance")
    collect_daily_yfinance.add_argument("--symbols", nargs="+", required=True)
    collect_daily_yfinance.add_argument("--period", default="max")
    collect_daily_yfinance.add_argument("--db", default="data/lag.duckdb")
    collect_daily_yfinance.add_argument("--parquet-dir", default="data/parquet")
    collect_daily_yfinance.add_argument("--table", default="daily_prices")

    build_events_parser = sub.add_parser("build-events")
    build_events_parser.add_argument("--db", default="data/lag.duckdb")
    build_events_parser.add_argument("--parquet-dir", default="data/parquet")
    build_events_parser.add_argument("--us-symbols", nargs="+", default=["QQQ", "SPY", "DIA"])
    build_events_parser.add_argument("--proxy-symbols", nargs="+", required=True)
    build_events_parser.add_argument("--foreign-market-by-proxy", nargs="+", required=True, help="pairs like EWY=Korea EWT=Taiwan")
    build_events_parser.add_argument("--bars-table", default="bars_raw")
    build_events_parser.add_argument("--daily", action="store_true", help="Use daily mode")

    args = parser.parse_args()

    if args.command == "collect-history":
        bars = YFinanceProvider().download_bars(
            YFinanceRequest(symbols=args.symbols, period=args.period, interval=args.interval)
        )
        store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
        store.write_table(args.table, bars)
        print(f"wrote {len(bars)} rows to {args.table}")
    elif args.command == "collect-live":
        bars = YFinanceProvider().download_bars(
            YFinanceRequest(symbols=args.symbols, period="1d", interval="5m")
        )
        store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
        store.write_table(args.table, bars)
        print(f"wrote {len(bars)} rows to {args.table} (live)")
    elif args.command == "collect-gurufocus-prices":
        prices = GuruFocusProvider(api_key_env=args.api_key_env).download_daily_prices(
            GuruFocusPriceRequest(
                symbols=args.symbols,
                start_date=args.start_date,
                end_date=args.end_date,
            )
        )
        store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
        store.write_table(args.table, prices)
        print(f"wrote {len(prices)} GuruFocus daily rows to {args.table}")
    elif args.command == "collect-bloomberg":
        from time_lag_strategy.data.bloomberg_excel_provider import BloombergExcelProvider, BloombergExcelRequest
        prices = BloombergExcelProvider().parse_files(
            BloombergExcelRequest(directory=args.directory, pattern=args.pattern)
        )
        store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
        store.write_table(args.table, prices)
        print(f"wrote {len(prices)} Bloomberg daily rows to {args.table}")
    elif args.command == "collect-daily-yfinance":
        from time_lag_strategy.data.yfinance_provider import YFinanceDailyRequest
        prices = YFinanceProvider().download_daily_prices(
            YFinanceDailyRequest(symbols=args.symbols, period=args.period)
        )
        store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
        store.write_table(args.table, prices)
        print(f"wrote {len(prices)} yfinance daily rows to {args.table}")
    elif args.command == "build-events":
        _run_build_events(args)


def _run_build_events(args) -> None:
    from time_lag_strategy.data.events import build_event_tables, build_daily_event_tables

    store = MarketDataStore(Path(args.db), Path(args.parquet_dir))
    if not store.table_exists(args.bars_table):
        raise SystemExit(f"table '{args.bars_table}' not found — run collect-history first")

    bars = store.read_table(args.bars_table)

    foreign_map: dict[str, str] = {}
    for pair in args.foreign_market_by_proxy:
        if "=" not in pair:
            raise SystemExit(f"bad format '{pair}', expected PROXY=MARKET (e.g. EWY=Korea)")
        proxy, market = pair.split("=", 1)
        foreign_map[proxy] = market

    us_symbols = args.us_symbols
    proxy_symbols = args.proxy_symbols

    import pandas as pd

    if getattr(args, "daily", False):
        # We need foreign_symbol_by_market mapping for daily mode.
        # Assuming KOSPI Index is the foreign symbol for Korea
        foreign_symbol_map = {"Korea": "KOSPI Index"} 
        tables = build_daily_event_tables(
            daily_prices=bars,
            us_symbols=us_symbols,
            proxy_symbols=proxy_symbols,
            foreign_market_by_proxy=foreign_map,
            foreign_symbol_by_market=foreign_symbol_map,
        )
    else:
        # Partition bars: US symbols and proxy symbols go to their respective frames.
        us_bars = bars[bars["symbol"].isin(us_symbols)]
        proxy_bars = bars[bars["symbol"].isin(proxy_symbols)]

        foreign_sessions = (
            store.read_table("foreign_sessions")
            if store.table_exists("foreign_sessions")
            else pd.DataFrame(columns=["session_date", "market", "symbol", "open", "close"])
        )

        tables = build_event_tables(
            us_bars=us_bars,
            proxy_bars=proxy_bars,
            foreign_sessions=foreign_sessions,
            us_symbols=us_symbols,
            proxy_symbols=proxy_symbols,
            foreign_market_by_proxy=foreign_map,
        )

    store.write_table("features_a_t", tables.features_a_t)
    store.write_table("labels_b_t_plus_1", tables.labels_b_t_plus_1)
    store.write_table("labels_t_t_plus_1", tables.labels_t_t_plus_1)
    n_feat = len(tables.features_a_t)
    n_b = len(tables.labels_b_t_plus_1)
    n_t = len(tables.labels_t_t_plus_1)
    print(f"built events: {n_feat} feature rows, {n_b} B labels, {n_t} T labels")
