# Time-Binned Coupling Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and run a time-binned coupling report that tests whether 2019-2022 was a real coupling regime.

**Architecture:** Reuse the signed pair-frame and HAC helpers from `scripts/scan_signed_couplings.py`. Add a standalone script for fixed calendar bins, 2019-2022 interaction tests, detect-then-test checks, research scoring, and markdown output.

**Tech Stack:** Python 3.11, pandas, numpy, statsmodels, pytest, existing settings/universe loaders.

---

### Task 1: Tests First

**Files:**
- Create: `tests/test_time_binned_coupling_scan.py`
- Create later: `scripts/scan_time_binned_couplings.py`

- [ ] Write tests for default bins, interaction detection, and detect-then-test confirmation.
- [ ] Run `rtk .venv/bin/python -m pytest tests/test_time_binned_coupling_scan.py -q` and verify it fails because the module does not exist.

### Task 2: Implement Script

**Files:**
- Create: `scripts/scan_time_binned_couplings.py`

- [ ] Add `BinSpec`, `BinAnalysis`, `InteractionResult`, `DetectThenTestResult`, and `TimeBinnedPairAnalysis`.
- [ ] Add `default_bins()`, `analyze_bin()`, `focus_vs_rest_interaction()`, `detect_then_test()`, `analyze_pair_bins()`, `scan_universe()`, and `render_markdown()`.
- [ ] Run focused tests and verify they pass.

### Task 3: Generate Report

**Files:**
- Create: `docs/time_binned_coupling_report.md`

- [ ] Run `rtk .venv/bin/python scripts/scan_time_binned_couplings.py --universe config/universe.asia-core.toml --settings config/settings.daily-research.toml --output docs/time_binned_coupling_report.md`.
- [ ] Read the report and extract the 2019-2022 findings.
- [ ] Run `rtk .venv/bin/python -m pytest tests/`.
- [ ] Commit the plan, tests, script, and report.
