"""Statistical primitives shared by all coupling scanners.

The original signed-coupling scan (US -> Asia) and the generalized global
scanner share the same statistical core: rolling HAC OLS, signed-direction
classification, longest-streak summaries, and Benjamini-Hochberg FDR control.
Centralizing these helpers prevents drift between scanners.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta
from typing import Iterable

import numpy as np
import pandas as pd
import statsmodels.api as sm


@dataclass(frozen=True)
class WindowResult:
    """One rolling-window regression result.

    `start`/`end` are calendar dates of the underlying observations. Beta and
    p-value come from HAC OLS. IC is the Pearson correlation of cause/target.
    """

    start: object
    end: object
    beta: float
    p_value: float
    ic: float
    sample_count: int

    @property
    def direction(self) -> str:
        return classify_direction(beta=self.beta, ic=self.ic, p_value=self.p_value)


@dataclass(frozen=True)
class CouplingTarget:
    """Identifies a target return column inside a pair-frame.

    A pair frame can carry multiple target columns (foreign index, tradable
    proxy, multiple proxies) so we keep the column name explicit. The label
    is what shows up in reports.
    """

    label: str
    column: str


@dataclass(frozen=True)
class PairFrameSpec:
    """Schema description for a coupling pair frame.

    Every coupling scan operates on a pair frame with one cause column and
    one or more target columns. The shared statistical helpers do not care
    which scan produced the frame, only that this spec is satisfied.
    """

    cause_column: str
    targets: tuple[CouplingTarget, ...]


def classify_direction(*, beta: float, ic: float, p_value: float) -> str:
    """Signed-direction classifier.

    Returns "positive" only when the slope, the rank correlation, and the
    significance all agree. This is intentionally stricter than a plain OLS
    p-value test: we reject samples where beta and ic disagree, which suppress
    the "barely-significant noise" cases that contaminated earlier reports.
    """

    if not np.isfinite(p_value) or p_value > 0.05:
        return "none"
    if beta > 0 and ic > 0:
        return "positive"
    if beta < 0 and ic < 0:
        return "negative"
    return "none"


def signed_hac(cause: pd.Series, target: pd.Series) -> WindowResult:
    """One HAC OLS regression of target on cause.

    Returns zero-result struct if either series is too short, constant, or
    contains only inf/NaN values. The `start`/`end` placeholders are filled
    in by the rolling-window driver.
    """

    clean = (
        pd.DataFrame({"cause": cause, "target": target})
        .replace([np.inf, -np.inf], np.nan)
        .dropna()
    )
    if len(clean) < 8 or clean["cause"].std() == 0 or clean["target"].std() == 0:
        return WindowResult(None, None, 0.0, 1.0, 0.0, len(clean))
    fitted = sm.OLS(
        clean["target"].astype(float),
        sm.add_constant(clean["cause"].astype(float)),
    ).fit(cov_type="HAC", cov_kwds={"maxlags": 1})
    beta = float(fitted.params["cause"])
    p_value = float(fitted.pvalues["cause"])
    ic = float(clean["cause"].corr(clean["target"]))
    if not np.isfinite(ic):
        ic = 0.0
    return WindowResult(None, None, beta, p_value, ic, len(clean))


def rolling_windows(
    *,
    frame: pd.DataFrame,
    cause_col: str,
    target_col: str,
    window: int,
    step: int,
) -> list[WindowResult]:
    """Slide a fixed-length window across an event-sorted frame.

    Frame must already be sorted by event date. Each output row corresponds
    to one window of size `window`, starting `step` rows after the previous
    window. Returns an empty list if the frame is shorter than one window.
    """

    rows = frame.reset_index(drop=True)
    out: list[WindowResult] = []
    if len(rows) < window:
        return out
    for start in range(0, len(rows) - window + 1, step):
        chunk = rows.iloc[start : start + window]
        evidence = signed_hac(chunk[cause_col], chunk[target_col])
        out.append(
            WindowResult(
                start=chunk.iloc[0]["event_date"],
                end=chunk.iloc[-1]["event_date"],
                beta=evidence.beta,
                p_value=evidence.p_value,
                ic=evidence.ic,
                sample_count=evidence.sample_count,
            )
        )
    return out


def longest_streak(windows: list[WindowResult], direction: str) -> dict[str, object]:
    """Longest run of consecutive windows in a given signed direction."""

    best_start = None
    best_end = None
    best_len = 0
    current_start = None
    current_end = None
    current_len = 0

    for item in windows:
        if item.direction == direction:
            if current_len == 0:
                current_start = item.start
            current_end = item.end
            current_len += 1
            if current_len > best_len:
                best_start = current_start
                best_end = current_end
                best_len = current_len
        else:
            current_start = None
            current_end = None
            current_len = 0
    return {"count": best_len, "start": best_start, "end": best_end}


def window_dict(item: WindowResult | None) -> dict[str, object] | None:
    if item is None:
        return None
    return {
        "start": item.start,
        "end": item.end,
        "beta": item.beta,
        "p_value": item.p_value,
        "ic": item.ic,
        "direction": item.direction,
        "sample_count": item.sample_count,
    }


def summarize_target(
    *,
    frame: pd.DataFrame,
    cause_col: str,
    target_col: str,
) -> dict[str, object]:
    """Single full-sample HAC fit, no rolling."""

    full = signed_hac(frame[cause_col], frame[target_col])
    return {
        "beta": full.beta,
        "p_value": full.p_value,
        "ic": full.ic,
        "direction": full.direction,
        "sample_count": full.sample_count,
    }


def analyze_target(
    *,
    frame: pd.DataFrame,
    cause_col: str,
    target_col: str,
    window: int,
    step: int,
) -> dict[str, object]:
    """Full + rolling summary of one cause/target pair."""

    full = signed_hac(frame[cause_col], frame[target_col])
    rolling = rolling_windows(
        frame=frame,
        cause_col=cause_col,
        target_col=target_col,
        window=window,
        step=step,
    )
    return {
        "full": window_dict(full),
        "rolling_window_count": len(rolling),
        "counts": {
            "positive": sum(item.direction == "positive" for item in rolling),
            "negative": sum(item.direction == "negative" for item in rolling),
            "none": sum(item.direction == "none" for item in rolling),
        },
        "longest_positive_streak": longest_streak(rolling, "positive"),
        "longest_negative_streak": longest_streak(rolling, "negative"),
        "latest_window": window_dict(rolling[-1]) if rolling else None,
    }


def apply_clean_overnight_filter(
    frame: pd.DataFrame,
    *,
    target_date_columns: Iterable[str] = ("foreign_target_date", "proxy_target_date"),
    next_calendar_day: bool = True,
    weekday_event: tuple[int, int] = (0, 3),
    weekday_target: tuple[int, int] = (1, 4),
) -> pd.DataFrame:
    """Keep only events with a clean next-calendar-day target session.

    Defaults reproduce the original US-to-Asia rule (Mon-Thu cause, Tue-Fri
    target, exactly +1 calendar day). When generalizing to other directed
    pairs, callers can override the weekday and offset constraints. For
    same-day pairs (Asia leads same-day Europe/US), pass `next_calendar_day=False`
    and a target weekday range that allows day-of-event sessions.
    """

    if frame.empty:
        return frame.copy()

    out = frame.copy()
    event_dates = pd.to_datetime(out["event_date"]).dt.date
    event_weekdays = pd.to_datetime(event_dates).dt.weekday
    mask = event_weekdays.between(*weekday_event)

    expected_offset = timedelta(days=1) if next_calendar_day else timedelta(days=0)
    expected_dates = event_dates.map(lambda item: item + expected_offset)

    for column in target_date_columns:
        if column not in out.columns:
            continue
        target_dates = pd.to_datetime(out[column]).dt.date
        target_weekdays = pd.to_datetime(target_dates).dt.weekday
        if next_calendar_day:
            mask = mask & target_weekdays.between(*weekday_target) & (target_dates == expected_dates)
        else:
            # Same-day pairs: target session date must equal event date.
            mask = mask & (target_dates == event_dates) & target_weekdays.between(*weekday_target)

    return out[mask].reset_index(drop=True)


def benjamini_hochberg(p_values: list[float], alpha: float = 0.05) -> list[bool]:
    """Standard BH-FDR control. Returns a boolean reject vector aligned to input."""

    if not p_values:
        return []
    arr = np.asarray(p_values, dtype=float)
    n = len(arr)
    order = np.argsort(arr)
    ranked = arr[order]
    thresholds = (np.arange(1, n + 1) / n) * alpha
    passes = ranked <= thresholds
    if not passes.any():
        cutoff = -1
    else:
        cutoff = np.max(np.where(passes)[0])
    reject_sorted = np.zeros(n, dtype=bool)
    reject_sorted[: cutoff + 1] = True
    reject = np.zeros(n, dtype=bool)
    reject[order] = reject_sorted
    return reject.tolist()
