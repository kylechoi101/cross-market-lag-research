from __future__ import annotations

import argparse
import importlib.util


def main() -> None:
    parser = argparse.ArgumentParser(prog="lag-system")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("healthcheck")
    args = parser.parse_args()

    if args.command == "healthcheck":
        modules = ["duckdb", "numpy", "pandas", "pyarrow", "statsmodels", "scipy", "yfinance"]
        status = {name: importlib.util.find_spec(name) is not None for name in modules}
        print(status)
