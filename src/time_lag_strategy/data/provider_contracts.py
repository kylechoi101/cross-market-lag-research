from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

import pandas as pd


class FreshnessError(ValueError):
    """Raised when provider data is missing or stale for a live decision."""


@dataclass(frozen=True)
class ProviderCapabilities:
    provider_name: str
    daily: bool
    intraday: bool
    realtime: bool
    calendar: bool
    adjusted_prices: bool
    timezone: str

    @property
    def can_support_live_event_alerts(self) -> bool:
        return self.intraday and self.realtime

    @property
    def can_support_global_discovery(self) -> bool:
        return self.daily


@dataclass(frozen=True)
class ProviderFreshness:
    provider_name: str
    dataset: str
    latest_timestamp_utc: datetime | pd.Timestamp | None
    checked_at_utc: datetime | pd.Timestamp
    max_age_minutes: float
    row_count: int

    @property
    def age_minutes(self) -> float | None:
        if self.latest_timestamp_utc is None:
            return None
        latest = pd.Timestamp(self.latest_timestamp_utc)
        checked = pd.Timestamp(self.checked_at_utc)
        if latest.tzinfo is None:
            latest = latest.tz_localize(timezone.utc)
        else:
            latest = latest.tz_convert(timezone.utc)
        if checked.tzinfo is None:
            checked = checked.tz_localize(timezone.utc)
        else:
            checked = checked.tz_convert(timezone.utc)
        return max(0.0, float((checked - latest).total_seconds() / 60.0))

    @property
    def status(self) -> str:
        if self.row_count <= 0:
            return "missing"
        age = self.age_minutes
        if age is None:
            return "missing"
        if age > self.max_age_minutes:
            return "stale"
        return "fresh"

    @property
    def summary(self) -> str:
        age = self.age_minutes
        if age is None:
            age_text = "unknown age"
        else:
            age_text = f"{age:.1f}m old"
        return (
            f"{self.status}: {self.dataset} from {self.provider_name} "
            f"latest {age_text}, rows={self.row_count}"
        )


def require_freshness(freshness: ProviderFreshness) -> None:
    status = freshness.status
    if status != "fresh":
        raise FreshnessError(freshness.summary)


def infer_freshness(
    frame: pd.DataFrame,
    *,
    provider_name: str,
    dataset: str,
    timestamp_column: str,
    checked_at_utc: datetime | pd.Timestamp | None = None,
    max_age_minutes: float = 10.0,
) -> ProviderFreshness:
    checked = checked_at_utc or datetime.now(timezone.utc)
    latest = None
    if not frame.empty and timestamp_column in frame.columns:
        timestamps = pd.to_datetime(frame[timestamp_column], utc=True, errors="coerce")
        if timestamps.notna().any():
            latest = timestamps.max()
    return ProviderFreshness(
        provider_name=provider_name,
        dataset=dataset,
        latest_timestamp_utc=latest,
        checked_at_utc=checked,
        max_age_minutes=max_age_minutes,
        row_count=len(frame),
    )
