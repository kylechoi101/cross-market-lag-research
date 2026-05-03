"""Parse settings TOML into a structured configuration object."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class StorageSettings:
    database_path: str
    parquet_dir: str


@dataclass(frozen=True)
class DataSettings:
    provider: str
    daily_provider: str
    research_price_mode: str
    daily_history_period: str
    history_period: str
    intraday_interval: str
    prepost: bool
    guru_focus_api_key_env: str
    guru_focus_start_date: str | None
    guru_focus_end_date: str | None
    eodhd_api_key_env: str
    polygon_api_key_env: str
    max_live_bar_age_minutes: float


@dataclass(frozen=True)
class ValidationSettings:
    walk_forward_splits: int
    test_size: int
    purge: int
    embargo: int
    fdr_alpha: float


@dataclass(frozen=True)
class CostSettings:
    base_cost_bps: float
    stress_bps: list[float]
    spread_double: bool
    volume_haircut: float


@dataclass(frozen=True)
class SizingSettings:
    account_equity: float
    k_fraction: float
    z_score: float
    max_account_risk_fraction: float
    max_etf_notional_fraction: float
    leveraged_etf_fraction_multiplier: float


@dataclass(frozen=True)
class AlertSettings:
    channel: str
    dry_run: bool
    token_env: str
    chat_id_env: str


@dataclass(frozen=True)
class StrategySettings:
    """Strategy-level parameters for signal selection and thresholds."""
    signal_name: str
    entry_threshold: float
    exit_threshold: float
    max_holding_events: int
    drawdown_stop_pct: float
    stop_loss_pct: float


@dataclass(frozen=True)
class Settings:
    storage: StorageSettings
    data: DataSettings
    validation: ValidationSettings
    costs: CostSettings
    sizing: SizingSettings
    alerts: AlertSettings
    strategy: StrategySettings


def load_settings(path: str | Path) -> Settings:
    """Parse a settings TOML file into a Settings object."""
    raw = tomllib.loads(Path(path).read_text())

    storage = StorageSettings(
        database_path=raw["storage"]["database_path"],
        parquet_dir=raw["storage"]["parquet_dir"],
    )

    data_raw = raw["data"]
    data = DataSettings(
        provider=data_raw.get("provider", "yfinance"),
        daily_provider=data_raw.get("daily_provider", "none"),
        research_price_mode=data_raw.get("research_price_mode", "intraday"),
        daily_history_period=data_raw.get("daily_history_period", "max"),
        history_period=data_raw.get("history_period", "60d"),
        intraday_interval=data_raw.get("intraday_interval", "5m"),
        prepost=data_raw.get("prepost", False),
        guru_focus_api_key_env=data_raw.get("guru_focus_api_key_env", "GURUFOCUS_API_KEY"),
        guru_focus_start_date=data_raw.get("guru_focus_start_date") or None,
        guru_focus_end_date=data_raw.get("guru_focus_end_date") or None,
        eodhd_api_key_env=data_raw.get("eodhd_api_key_env", "EODHD_API_KEY"),
        polygon_api_key_env=data_raw.get("polygon_api_key_env", "POLYGON_API_KEY"),
        max_live_bar_age_minutes=float(data_raw.get("max_live_bar_age_minutes", 10)),
    )

    val_raw = raw["validation"]
    validation = ValidationSettings(
        walk_forward_splits=val_raw.get("walk_forward_splits", 5),
        test_size=val_raw.get("test_size", 20),
        purge=val_raw.get("purge", 2),
        embargo=val_raw.get("embargo", 1),
        fdr_alpha=val_raw.get("fdr_alpha", 0.05),
    )

    cost_raw = raw["costs"]
    costs = CostSettings(
        base_cost_bps=float(cost_raw.get("base_cost_bps", 10)),
        stress_bps=[float(x) for x in cost_raw.get("stress_bps", [25, 50, 100])],
        spread_double=cost_raw.get("spread_double", True),
        volume_haircut=float(cost_raw.get("volume_haircut", 0.5)),
    )

    size_raw = raw["sizing"]
    sizing = SizingSettings(
        account_equity=float(size_raw.get("account_equity", 100_000)),
        k_fraction=float(size_raw.get("k_fraction", 0.20)),
        z_score=float(size_raw.get("z_score", 1.0)),
        max_account_risk_fraction=float(size_raw.get("max_account_risk_fraction", 0.005)),
        max_etf_notional_fraction=float(size_raw.get("max_etf_notional_fraction", 0.04)),
        leveraged_etf_fraction_multiplier=float(
            size_raw.get("leveraged_etf_fraction_multiplier", 1 / 3)
        ),
    )

    alert_raw = raw["alerts"]
    alerts = AlertSettings(
        channel=alert_raw.get("channel", "telegram"),
        dry_run=alert_raw.get("dry_run", True),
        token_env=alert_raw.get("token_env", "TELEGRAM_BOT_TOKEN"),
        chat_id_env=alert_raw.get("chat_id_env", "TELEGRAM_CHAT_ID"),
    )

    strat_raw = raw.get("strategy", {})
    strategy = StrategySettings(
        signal_name=strat_raw.get("signal_name", "mean_us_indices"),
        entry_threshold=float(strat_raw.get("entry_threshold", 0.005)),
        exit_threshold=float(strat_raw.get("exit_threshold", 0.0)),
        max_holding_events=int(strat_raw.get("max_holding_events", 3)),
        drawdown_stop_pct=float(strat_raw.get("drawdown_stop_pct", 0.03)),
        stop_loss_pct=float(strat_raw.get("stop_loss_pct", 0.01)),
    )

    return Settings(
        storage=storage,
        data=data,
        validation=validation,
        costs=costs,
        sizing=sizing,
        alerts=alerts,
        strategy=strategy,
    )
