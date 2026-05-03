# Industry ETF Coupling Expansion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add curated US industry ETFs as A-side causes and generate full-period plus time-binned coupling reports.

**Architecture:** Store industry causes in TOML, add a lightweight loader, extend existing signed/time-binned scan CLIs with optional extra cause symbols, refresh missing yfinance daily rows, and emit separate industry reports.

**Tech Stack:** Python 3.11, pandas, yfinance provider, pytest, TOML config, existing scan scripts.

---

### Task 1: Tests First

**Files:**
- Create: `tests/test_industry_causes.py`
- Modify: `tests/test_signed_coupling_scan.py`

- [x] Test loading grouped cause symbols from `config/us_industry_causes.toml`.
- [x] Test that `scan_universe(..., cause_symbols=["SMH"])` scans `SMH` instead of the index causes.
- [x] Verify tests fail before implementation.

### Task 2: Config And Loader

**Files:**
- Create: `config/us_industry_causes.toml`
- Create: `src/time_lag_strategy/pipeline/cause_universe.py`

- [x] Add curated industry ETF groups.
- [x] Add `load_cause_symbols(path)` returning ordered unique symbols.
- [x] Run focused tests.

### Task 3: Scan Support And Data Refresh

**Files:**
- Modify: `scripts/scan_signed_couplings.py`
- Modify: `scripts/scan_time_binned_couplings.py`

- [x] Add `--cause-symbols` CLI option.
- [x] Add `--fetch-missing-causes` CLI option to download missing daily prices into `daily_prices`.
- [x] Keep clean overnight on by default.
- [x] Run focused tests.

### Task 4: Reports And Commit

**Files:**
- Create: `docs/industry_coupling_candidates.md`
- Create: `docs/industry_time_binned_coupling_report.md`
- Modify: `docs/strategy_so_far.md`

- [x] Generate both industry reports.
- [x] Summarize industry findings in the strategy doc.
- [x] Run `rtk .venv/bin/python -m pytest tests/`.
- [x] Commit all changes.
