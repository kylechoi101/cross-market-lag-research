"""Cross-market coupling research primitives shared across scanners."""

from time_lag_strategy.research.coupling import (
    CouplingTarget,
    PairFrameSpec,
    WindowResult,
    analyze_target,
    apply_clean_overnight_filter,
    benjamini_hochberg,
    classify_direction,
    longest_streak,
    rolling_windows,
    signed_hac,
    summarize_target,
    window_dict,
)

__all__ = [
    "CouplingTarget",
    "PairFrameSpec",
    "WindowResult",
    "analyze_target",
    "apply_clean_overnight_filter",
    "benjamini_hochberg",
    "classify_direction",
    "longest_streak",
    "rolling_windows",
    "signed_hac",
    "summarize_target",
    "window_dict",
]
