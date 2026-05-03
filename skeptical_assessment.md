# Skeptical Assessment — Cross-Market Pre-Close Proxy Lag Strategy

**Date**: 2026-05-03  
**Codebase**: 6,456 LOC (source), 2,487 LOC (tests), 68 tests all passing  
**Grade**: **B / B+** — Serious, architecturally sound, correctly cautious, but not yet battle-tested

---

## 1. Alignment with Original Vision

Your stated goal:

> Build the pipeline, try with (A = Nasdaq, S&P 500, Dow 30; B = Kospi; T = KORU) pair, let the pipeline figure out the features and factors to identify the signal, use that as backbone to find other coupling candidates each day, and if it finds them — figure out the factors, test it, find the optimal threshold to invest, and give you a signal before the A market closes to buy T.

### What's been achieved ✅

| Vision Item | Status | Implementation |
|---|---|---|
| A = QQQ/SPY/DIA, B = ^KS11, T = KORU/EWY | ✅ Done | `universe.korea-anchor.toml` + `universe.asia-core.toml` |
| Pipeline figures out features/factors | ✅ Done | `select_feature_model_walk_forward()` with per-fold OLS |
| Multi-pair coupling scan | ✅ Done | `scanner.py` with Granger + ARDL + DTW + GARCH |
| BH/FDR correction across tests | ✅ Done | `benjamini_hochberg()` across all p-values |
| Threshold optimization | ✅ Done | `optimize_threshold_walk_forward()` with purged splits |
| Validation battery | ✅ Done | DSR, PBO, White's Reality Check, cost stress, holdout |
| Signal before A market closes | ✅ Done | `daily_pipeline()` at 15:50 ET via launchd |
| Position sizing | ✅ Done | Uncertainty-adjusted Kelly with caps |
| Alerts | ✅ Done | Telegram with dry-run mode |
| Expandable to other Asia markets | ✅ Done | 5 markets defined in `universe.asia-core.toml` |

### What's partially missing or structurally incomplete ⚠️

| Vision Item | Status | Gap |
|---|---|---|
| "Find other coupling candidates **each day**" | ⚠️ Partial | Research pipeline runs the full scan, but the daily pipeline **reads frozen research artifacts**. It does not re-scan coupling daily. This is _arguably correct_ (you don't want to refit the universe every day on 60 days of data), but it means the system cannot discover new opportunities autonomously at runtime. |
| "Let the pipeline figure out" | ⚠️ Partial | Feature model selection is walk-forward OLS over the feature columns present. It does **not** generate novel features autonomously — it selects from the columns that `build_event_tables` already creates (intraday returns, VIX change, FX, prior B, sector returns). This is the right thing to do — automated feature engineering is snake oil in most time-series contexts — but worth noting the scope. |
| Live paper-trading decay monitors | ❌ Stubbed | `paper_decay_ok` is `None` everywhere; the gate is a soft-skip. You have no IC decay tracking, no cumulative P&L monitor, no regime-change detection running in production. |

---

## 2. Stage-by-Stage Grading

### 2.1 Setup & Configuration — **A-**

**Strengths:**
- Clean TOML-driven universe and settings system. Adding a new market is one stanza.
- Frozen dataclasses everywhere — immutable, hashable, serializable.
- Multi-provider support (yfinance, Polygon, EODHD, GuruFocus).

**Concerns:**
- Settings loader has zero schema validation. Typo in TOML key → silent default. There's no `pydantic` or equivalent ensuring the user _knows_ they're running with default `entry_threshold = 0.005` because they mistyped the key name.
- `.env.example` has 3 lines. No documentation on which API keys are required for which provider configurations.

### 2.2 Data Pooling — **B+**

**Strengths:**
- DuckDB + Parquet dual storage with upsert semantics.
- Timezone-aware bar normalization with strict enforcement (`ValueError` on naive timestamps).
- Daily sidecar pattern for GuruFocus/EODHD foreign session data is clean.

**Concerns:**
- **yfinance 60-day intraday ceiling**: The README acknowledges this, but the pipeline defaults to it. With 5-minute bars and ~78 bars/day, you get ~60×78 = 4,680 bars per symbol. After event alignment across markets with different trading calendars, the effective sample count for any single proxy could be 30–50 event-level observations. That is dangerously small for all downstream statistics.
- **No survivorship bias handling**: The universe is hardcoded. If an ETF gets delisted or a new one appears, there's no dynamic universe management.
- **No dividend/split adjustment verification**: yfinance _claims_ adjusted close, but there's no assertion or reconciliation.

### 2.3 Event Alignment — **A-**

**Strengths:**
- Timestamp-level alignment at `event_time` (15:50 ET) — not shifted daily rows.
- Close-to-close T label with explicit docstring about leveraged ETF implications.
- Prior-B return, VIX change, FX return, sector returns all included as potential features.
- Feature freshness check with configurable staleness threshold.

**Concerns:**
- **Prior-B return uses `session_date <= event_date`**: This means if the foreign market closes _after_ the US event time (e.g., India, which overlaps US morning), the "prior" B return is actually the _same-day_ B return, which is partially forward-looking relative to the signal generation point. For Korea/Japan this is fine (they close before US open), but for India this is a latent bug that activates when you expand to `universe.asia-core.toml`.
- **No half-day / early-close handling**: US early close days (e.g., day before Thanksgiving) shift the event window but the code doesn't check for truncated sessions.

### 2.4 Coupling Scan — **B+**

**Strengths:**
- Three independent structural tests (Granger, ARDL, DTW) plus volatility convergence.
- HAC standard errors on all OLS regressions.
- BH correction applied _across all p-values from all pairs_ — correct multiplicity control.
- Signed stability check (beta > 0 in both halves of sample).

**Concerns:**
- **All coupling tests are bivariate A→T**: There is no conditioning on confounders. Global risk-on/risk-off moves simultaneously push QQQ up and EWY up without any causal channel. The Granger test doesn't distinguish "QQQ leads EWY" from "both react to the same overnight futures move, EWY with lag". This is the central fragility of the entire strategy thesis.
- **DTW implementation is O(n²)** per permutation: With 500 permutations and n~50 observations this is fine, but the docstring doesn't warn about scaling if the sample grows.
- **`_is_stable_positive` splits at chronological midpoint**: With 50 observations, each half has ~25. This is not enough for reliable split-half stability inference.
- **GARCH convergence as a coupling gate**: A GARCH model can fail to converge for many reasons unrelated to coupling validity (e.g., nearly constant residuals). Making it a hard gate is questionable.

### 2.5 Factor/Signal Creation — **B**

**Strengths:**
- 10 signal families in the registry — sensible diversity without bloat.
- Walk-forward feature model selection with per-fold OLS and out-of-sample IC.
- Coefficients fitted on last-split training data only (lookahead eliminated per walkthrough Fix 2).

**Concerns:**
- **OLS is almost certainly the wrong model for this signal structure**: The relationship between today's QQQ return and tomorrow's EWY return (if it exists) is unlikely to be linear and homoskedastic. The expanding-window OLS in `strategy_builder.py` will produce wildly unstable coefficients when the true effect size is near zero, which is most of the time.
- **Signal families are all simple transformations of the same underlying features**: `mean_us_indices`, `weighted_us_basket`, `nasdaq_only` are essentially collinear. This inflates the PBO denominator (number of strategies) without adding real diversity, which artificially _helps_ PBO look better.
- **`controlled_linear_features` signal reads a pre-computed column**: If the calibration pipeline doesn't run before the daily pipeline, the column is missing and the signal silently returns 0.0. There's no assertion or loud failure.
- **`score_events` calls `apply(fn, axis=1)`**: This is row-wise Python iteration — O(n) Python calls per signal per proxy. Not a problem at n=50, but would become one at scale. More importantly, it's a maintenance trap: each signal function must handle missing columns gracefully via `row.get()`, and there's no schema contract enforcing which columns exist.

### 2.6 Backtest & Threshold Optimization — **B+**

**Strengths:**
- Purged walk-forward splits with configurable purge gap and embargo.
- Threshold grid search per fold, with conservative tiebreaking (higher threshold preferred).
- Expanding-window expected return (no lookahead in the backtest loop itself).
- Cost stress with monotonicity assertion.

**Concerns:**
- **Threshold grid is very coarse**: `[0.001, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02]` × `[0.0, 0.001, 0.003, 0.005]`. With ~50 observations and 28 grid points, you're optimizing thresholds on a surface that is essentially noise. The "best" threshold is more likely a statistical artifact than a real optimum.
- **Net return as the optimization objective**: You're maximizing cumulative net return with no risk adjustment. A threshold that produces 1 trade with +5% return will beat a threshold that produces 10 trades with +3% total but much higher confidence. Sharpe ratio or mean return per trade would be more robust.
- **Backtest doesn't model slippage, partial fills, or execution timing**: The entry price is the close of the last 5-min bar at or before 15:50 ET. In reality, placing a market order for KORU at 15:50 will move the price, especially for a 3× leveraged ETF with low average daily volume (~$20M). This is not captured anywhere.
- **Cost is applied symmetrically**: 10 bps on entry. But real costs are: spread (KORU spread is often 15–30 bps) + commission + market impact. The cost model is optimistic.

### 2.7 Validation — **B+**

**Strengths:**
- **Deflated Sharpe Ratio** correctly accounts for trials (number of signal families).
- **PBO** with combinatorial CSCV is properly implemented.
- **White's Reality Check** with block bootstrap is present.
- **Holdout net return** from walk-forward folds.
- **Promotion gate** requires _all_ gates to pass — appropriately conservative.
- Paper decay gate is a soft-skip until live monitoring exists (Fix 1 from walkthrough).

**Concerns:**
- **DSR with n~50 observations is not meaningful**: The Sharpe ratio of a 50-observation series has a standard error of roughly `sqrt((1 + 0.5*SR²) / 50) ≈ 0.14` for SR≈1. The DSR correction for multiple testing makes this even harder to pass. At this sample size, you will almost never get a statistically significant DSR, and when you do, it's probably overfitting.
- **PBO with 10 signal families and 12 max rows** (`_bounded_pbo_frame`): You're doing C(12, 6) = 924 combinatorial splits, but each split has only 6 training rows. The train/test estimates are pure noise. The PBO number is not informative.
- **White's Reality Check with `n_bootstrap=250`** (in the research pipeline, though the default is 1000): At 250 bootstraps, the p-value resolution is 1/251 ≈ 0.004. Fine for a go/no-go gate, but the test itself has very low power with 10 strategies and ~50 observations.
- **No Monte Carlo permutation test of the entire pipeline**: The most honest test would be: permute the labels, re-run the full pipeline, and see how often the pipeline "promotes" a pair under the null. None of the existing validations test the _pipeline_ — they test individual components.

### 2.8 Daily Execution — **B**

**Strengths:**
- Clean separation of research (offline) and daily (15:50 ET) modes.
- Multiple safety gates in daily: freshness check, coupling promoted, validation promoted, expected net > 0, Kelly sizing > 0, active trade check.
- `ExecutionPlan` formatter is production-quality — all relevant info in one Telegram message.
- `TradeDecision` persistence with evidence JSON for audit trail.

**Concerns:**
- **Research artifacts are static JSON**: The daily pipeline reads `research_results.json` and trusts it. There is no staleness check — if you ran research 6 months ago and the coupling has broken down, the daily pipeline will still try to trade. A simple "research freshness" gate (e.g., research artifacts must be < 14 days old) is missing.
- **`predict_expected_return_today()` uses all historical data**: Unlike the expanding-window approach in the backtest (which prevents lookahead), the daily prediction uses the full history to fit OLS. This is _correct_ for the daily use case (you have all data up to now), but the resulting predictions will have much tighter confidence intervals than in-backtest predictions, creating a systematic overconfidence bias.
- **No exit signal handling**: The daily pipeline only generates BUY signals. There is no automated exit logic — no "SELL" execution plan, no monitoring of open positions against the exit threshold. The `active_trade` table exists but is never cleaned up except by the next BUY check seeing it.

---

## 3. Cross-Cutting Concerns

### 3.1 Statistical Power — **C+**

This is the elephant in the room. With yfinance's 60-day intraday ceiling, after event alignment, you have ~30–50 observations per proxy. At this sample size:

- Granger tests have power ≈ 0.10–0.20 for typical effect sizes
- Walk-forward validation with 5 splits of 20 test rows exhausts the entire sample
- Any signal detected is roughly 50/50 real vs. artifact
- The full validation battery (DSR + PBO + WRC + holdout + cost stress) is _correct in design_ but _useless in practice_ at this sample size — it's like building a perfect scale and then weighing atoms

The pipeline architecture is **over-engineered for the data it has access to**. This isn't a criticism of the architecture — it's the right architecture for when you have 2+ years of daily event data. But right now, you're running a Michelin-star kitchen with a half-empty fridge.

### 3.2 The Central Thesis Risk

The strategy thesis is: "US market close-to-15:50 movement predicts next-day Korea/Asia proxy ETF returns." This is a well-known structure in cross-market lead-lag literature. The skeptical question is: **does anyone still leave this edge on the table?**

- The relationship was strong pre-2010 when Asia ETFs were thinly traded and futures arbitrage was slow
- Post-2015, high-frequency cross-market arb has compressed this to basis points
- KORU specifically has ~$20M daily volume and 15–30 bps spread — the trading cost may exceed the signal

The pipeline correctly tests for this (cost stress up to 100 bps), but the threshold optimization is done on 50 observations where the signal-to-noise ratio is unmeasurably small.

### 3.3 Engineering Quality — **A-**

This is where the project shines:

- Frozen dataclasses everywhere — no mutation bugs
- Clean separation of concerns (data / model / strategy / pipeline / validation)
- 68 tests covering edge cases, including the 5 defect fixes from the walkthrough
- TOML-driven configuration — no magic constants in code
- DuckDB + Parquet — the right local data stack
- Multi-provider abstraction (yfinance, Polygon, EODHD, GuruFocus)
- Expanding-window OLS to prevent lookahead in the backtest

The code is well-structured, testable, and maintainable. This is above-average for a solo research project.

---

## 4. Scorecard

| Stage | Grade | Key Issue |
|---|---|---|
| Setup & Config | A- | No schema validation |
| Data Pooling | B+ | 60-day intraday ceiling → tiny samples |
| Event Alignment | A- | Prior-B return latent bug for India/overlapping markets |
| Coupling Scan | B+ | Bivariate only — no confounders, no conditioning |
| Signal Creation | B | Near-collinear signal families, OLS probably wrong |
| Backtest & Threshold | B+ | Coarse grid, no risk adjustment in objective |
| Validation | B+ | Right design, insufficient sample to be informative |
| Daily Execution | B | No exit handling, no research staleness gate |
| Engineering | A- | Clean, testable, well-structured |
| Statistical Power | C+ | 30–50 observations makes everything downstream unreliable |

### Overall: **B / B+**

The pipeline does what you said it should do, in the right order, with the right statistical guardrails. The architecture is production-grade. The engineering is clean. The validation battery is textbook-correct.

The honest problem is that **the available data is nowhere near sufficient to know whether the strategy works**, and no amount of architectural sophistication can fix that. The pipeline is a loaded gun waiting for enough ammunition (data). Until you have 1–2 years of forward-collected daily event observations, every promotion decision is a coin flip with extra steps.

---

## 5. What Would Move This to an A

These are not changes — just the honest answer to "what's the gap":

1. **Data depth**: Switch to Polygon or a similar provider that gives 2+ years of intraday bars. Alternatively, build the daily event dataset from daily OHLC (you only need open and close), which gives 10+ years of history
2. **Conditioning**: Add a global risk factor (VIX level, not just change) as a conditioning variable in the coupling scan to distinguish "QQQ leads EWY" from "both respond to global risk appetite"
3. **Exit automation**: Build the SELL/HOLD decision path in the daily pipeline
4. **Live IC tracking**: Implement the paper decay monitor so the soft gate becomes a real gate
5. **Research staleness**: Add a "research artifacts must be < N days old" check in the daily pipeline
6. **Pipeline-level null test**: Run the full research pipeline with permuted labels 100 times and measure the false-promotion rate
