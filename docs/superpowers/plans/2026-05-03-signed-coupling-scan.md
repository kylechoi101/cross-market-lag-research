# Signed Coupling Scan Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and run a signed daily coupling candidate scan for the Asia universe.

**Architecture:** Add a standalone research script with small pure helper functions for return alignment, signed HAC evidence, rolling event counts, streaks, and markdown rendering. Keep production live execution unchanged; this pass only emits a research report.

**Tech Stack:** Python 3.11, pandas, numpy, statsmodels, pytest, existing TOML universe/settings loaders.

---

### Task 1: Signed Scan Helper Tests

**Files:**
- Create: `tests/test_signed_coupling_scan.py`
- Create later: `scripts/scan_signed_couplings.py`

- [ ] **Step 1: Write failing tests for signed direction, streaks, and alignment**

```python
import pandas as pd

from scripts.scan_signed_couplings import (
    WindowResult,
    build_pair_frame,
    classify_direction,
    longest_streak,
)


def test_classify_direction_requires_significance_and_matching_ic():
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.04) == "positive"
    assert classify_direction(beta=-0.2, ic=-0.1, p_value=0.04) == "negative"
    assert classify_direction(beta=0.2, ic=0.1, p_value=0.06) == "none"
    assert classify_direction(beta=0.2, ic=-0.1, p_value=0.04) == "none"


def test_longest_streak_tracks_signed_consecutive_windows():
    windows = [
        WindowResult(start="d1", end="d2", beta=1.0, p_value=0.01, ic=0.2, sample_count=10),
        WindowResult(start="d2", end="d3", beta=1.0, p_value=0.01, ic=0.2, sample_count=10),
        WindowResult(start="d3", end="d4", beta=0.0, p_value=1.0, ic=0.0, sample_count=10),
        WindowResult(start="d4", end="d5", beta=-1.0, p_value=0.01, ic=-0.2, sample_count=10),
    ]

    assert longest_streak(windows, "positive") == {"count": 2, "start": "d1", "end": "d3"}
    assert longest_streak(windows, "negative") == {"count": 1, "start": "d4", "end": "d5"}


def test_build_pair_frame_aligns_us_t0_to_next_foreign_session_and_proxy_next_close():
    daily_prices = pd.DataFrame(
        [
            {"session_date": "2026-01-05", "symbol": "QQQ", "open": 100, "close": 102},
            {"session_date": "2026-01-06", "symbol": "QQQ", "open": 102, "close": 103},
            {"session_date": "2026-01-05", "symbol": "^KS11", "open": 1000, "close": 1010},
            {"session_date": "2026-01-06", "symbol": "^KS11", "open": 1010, "close": 1040},
            {"session_date": "2026-01-05", "symbol": "EWY", "open": 50, "close": 51},
            {"session_date": "2026-01-06", "symbol": "EWY", "open": 51, "close": 52},
        ]
    )

    frame = build_pair_frame(daily_prices, cause_symbol="QQQ", foreign_symbol="^KS11", proxy_symbol="EWY")

    assert list(frame.columns) == [
        "event_date",
        "cause_return",
        "foreign_target_date",
        "foreign_return_t_plus_1",
        "proxy_target_date",
        "proxy_return_t_plus_1",
    ]
    assert len(frame) == 1
    assert frame.iloc[0]["event_date"] == pd.Timestamp("2026-01-05").date()
    assert frame.iloc[0]["cause_return"] == 0.02
    assert frame.iloc[0]["foreign_target_date"] == pd.Timestamp("2026-01-06").date()
    assert frame.iloc[0]["foreign_return_t_plus_1"] == round((1040 / 1010) - 1.0, 12)
    assert frame.iloc[0]["proxy_target_date"] == pd.Timestamp("2026-01-06").date()
    assert frame.iloc[0]["proxy_return_t_plus_1"] == round((52 / 51) - 1.0, 12)
```

- [ ] **Step 2: Run tests and verify they fail because the script does not exist**

Run: `rtk .venv/bin/python -m pytest tests/test_signed_coupling_scan.py -q`

Expected: FAIL with `ModuleNotFoundError` for `scripts.scan_signed_couplings`.

### Task 2: Implement Signed Scan Script

**Files:**
- Create: `scripts/scan_signed_couplings.py`
- Modify: `tests/test_signed_coupling_scan.py` only if exact float expectations need standard rounding.

- [ ] **Step 1: Implement helper functions and CLI**

Create the script with:

- `WindowResult`
- `PairAnalysis`
- `classify_direction()`
- `build_pair_frame()`
- `signed_hac()`
- `rolling_windows()`
- `longest_streak()`
- `analyze_pair()`
- `scan_universe()`
- `render_markdown()`
- `main()`

- [ ] **Step 2: Run focused tests**

Run: `rtk .venv/bin/python -m pytest tests/test_signed_coupling_scan.py -q`

Expected: PASS.

- [ ] **Step 3: Run full tests**

Run: `rtk .venv/bin/python -m pytest tests/`

Expected: all tests pass.

### Task 3: Run Candidate Scan And Report Findings

**Files:**
- Create: `docs/signed_coupling_candidates.md`

- [ ] **Step 1: Run the scan**

Run:

```bash
rtk .venv/bin/python scripts/scan_signed_couplings.py --universe config/universe.asia-core.toml --settings config/settings.daily-research.toml --output docs/signed_coupling_candidates.md
```

Expected: JSON summary prints with the report path and candidate counts.

- [ ] **Step 2: Inspect the report**

Run: `rtk read docs/signed_coupling_candidates.md`

Expected: report includes all Asia markets, event counts, longest streaks, latest windows, and proxy agreement status.

- [ ] **Step 3: Commit the implementation and report**

Run:

```bash
rtk git add docs/superpowers/plans/2026-05-03-signed-coupling-scan.md tests/test_signed_coupling_scan.py scripts/scan_signed_couplings.py docs/signed_coupling_candidates.md
rtk git commit -m "Scan signed coupling candidates"
```

Expected: commit succeeds.
