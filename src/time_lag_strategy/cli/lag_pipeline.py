"""CLI entry point for the end-to-end lag strategy pipeline."""

from __future__ import annotations

import argparse

from time_lag_strategy.pipeline.orchestrator import daily_pipeline, research_pipeline


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="lag-pipeline",
        description="End-to-end cross-market pre-close proxy lag strategy pipeline.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # ---- research ----
    research = sub.add_parser(
        "research",
        help="Run full research pipeline: collect → features → coupling → optimize → validate",
    )
    research.add_argument(
        "--universe",
        required=True,
        help="Path to universe TOML config (e.g. config/universe.asia-core.toml)",
    )
    research.add_argument(
        "--settings",
        default="config/settings.example.toml",
        help="Path to settings TOML config",
    )
    research.add_argument(
        "--skip-collect",
        action="store_true",
        help="Skip bar collection and use existing stored data",
    )

    # ---- run (daily) ----
    run = sub.add_parser(
        "run",
        help="Run daily 15:50 ET pipeline: collect today → score → decide → alert",
    )
    run.add_argument(
        "--universe",
        required=True,
        help="Path to universe TOML config",
    )
    run.add_argument(
        "--settings",
        default="config/settings.example.toml",
        help="Path to settings TOML config",
    )
    run.add_argument(
        "--skip-collect",
        action="store_true",
        help="Skip live bar collection",
    )

    # ---- monitor (quiet daily viability runner) ----
    monitor = sub.add_parser(
        "monitor",
        help="Run daily monitor and alert only when a viable trade passes all gates",
    )
    monitor.add_argument(
        "--universe",
        required=True,
        help="Path to universe TOML config",
    )
    monitor.add_argument(
        "--settings",
        default="config/settings.example.toml",
        help="Path to settings TOML config",
    )
    monitor.add_argument(
        "--skip-collect",
        action="store_true",
        help="Skip live bar collection",
    )

    args = parser.parse_args()

    if args.command == "research":
        research_pipeline(
            args.universe,
            args.settings,
            skip_collect=args.skip_collect,
        )
    elif args.command == "run":
        daily_pipeline(
            args.universe,
            args.settings,
            skip_collect=args.skip_collect,
        )
    elif args.command == "monitor":
        research = research_pipeline(
            args.universe,
            args.settings,
            skip_collect=args.skip_collect,
        )
        if not research.get("error"):
            daily_pipeline(
                args.universe,
                args.settings,
                skip_collect=True,
            )
