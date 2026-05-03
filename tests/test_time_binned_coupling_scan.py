import numpy as np
import pandas as pd

from scripts.scan_time_binned_couplings import (
    default_bins,
    detect_then_test,
    focus_vs_rest_interaction,
    slice_bin,
)


def test_default_bins_include_2019_2022_focus_period():
    bins = default_bins()

    focus = [item for item in bins if item.name == "2019-2022"]

    assert len(focus) == 1
    assert focus[0].start == pd.Timestamp("2019-01-01").date()
    assert focus[0].end == pd.Timestamp("2022-12-31").date()


def test_slice_bin_filters_event_dates_inclusive():
    frame = pd.DataFrame(
        {
            "event_date": pd.to_datetime(
                ["2018-12-31", "2019-01-01", "2022-12-31", "2023-01-01"]
            ).date,
            "cause_return": [1.0, 2.0, 3.0, 4.0],
            "foreign_return_t_plus_1": [1.0, 2.0, 3.0, 4.0],
        }
    )
    focus = default_bins()[3]

    sliced = slice_bin(frame, focus)

    assert sliced["cause_return"].tolist() == [2.0, 3.0]


def test_focus_vs_rest_interaction_detects_stronger_focus_slope():
    rng = np.random.default_rng(11)
    dates = pd.bdate_range("2016-01-01", "2024-12-31")
    cause = rng.normal(0.0, 0.01, len(dates))
    in_focus = (dates >= "2019-01-01") & (dates <= "2022-12-31")
    target = np.where(in_focus, 2.0 * cause, 0.1 * cause)
    target = target + rng.normal(0.0, 0.0005, len(dates))
    frame = pd.DataFrame(
        {
            "event_date": dates.date,
            "cause_return": cause,
            "foreign_return_t_plus_1": target,
        }
    )

    result = focus_vs_rest_interaction(
        frame,
        target_col="foreign_return_t_plus_1",
        focus_start=pd.Timestamp("2019-01-01").date(),
        focus_end=pd.Timestamp("2022-12-31").date(),
    )

    assert result.direction == "positive"
    assert result.delta > 1.0
    assert result.p_value < 0.001


def test_detect_then_test_requires_detection_and_same_signed_test_direction():
    rng = np.random.default_rng(19)
    dates = pd.bdate_range("2019-01-01", "2022-12-31")
    cause = rng.normal(0.0, 0.01, len(dates))
    target = 1.5 * cause + rng.normal(0.0, 0.0005, len(dates))
    frame = pd.DataFrame(
        {
            "event_date": dates.date,
            "cause_return": cause,
            "foreign_return_t_plus_1": target,
        }
    )

    result = detect_then_test(
        frame,
        target_col="foreign_return_t_plus_1",
        detect_start=pd.Timestamp("2019-01-01").date(),
        detect_end=pd.Timestamp("2021-12-31").date(),
        test_start=pd.Timestamp("2022-01-01").date(),
        test_end=pd.Timestamp("2022-12-31").date(),
    )

    assert result.confirmed is True
    assert result.detect.direction == "positive"
    assert result.test.direction == "positive"
