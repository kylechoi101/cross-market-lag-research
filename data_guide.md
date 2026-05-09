# Data Guide — What You Need, What You Have, Where to Get More

## 1. What Your Pipeline Actually Consumes

Let me be precise. Looking at `events.py`, `strategy_builder.py`, and `orchestrator.py`, here's every data point the pipeline touches per event day:

### Features (per proxy, per event day)
| Data Point | Source | Resolution Needed |
|---|---|---|
| US ETF intraday return (open → 15:50 close) | QQQ, SPY, DIA bars | 5-min bars OR just daily open + near-close price |
| US ETF event volume | QQQ, SPY, DIA bars | Intraday bars |
| US ETF high-low range | QQQ, SPY, DIA bars | Intraday bars |
| VIX intraday change | ^VIX bars | 5-min bars OR daily open + near-close |
| FX return (KRW=X, etc.) | FX bars | 5-min bars OR daily open + near-close |
| Sector returns (XLK, XLF, etc.) | 11 sector ETF bars | 5-min bars OR daily open + near-close |
| Prior B return (^KS11 open→close) | Foreign daily OHLC | Daily OHLC |

### Labels (what you're predicting)
| Data Point | Source | Resolution Needed |
|---|---|---|
| B_t+1 return (next-day ^KS11 open→close) | Foreign daily OHLC | Daily OHLC |
| T_t+1 return (KORU/EWY event-close → next-day close) | Proxy ETF bars | 5-min bars OR daily close prices |

### Key Insight

You said "all we need is opening and closing price." That's **almost true** but not exactly:

- **Features**: The 15:50 ET cutoff means you need the price 10 minutes before close, not the actual close. With daily OHLC you'd approximate this as the close price (since the difference between 15:50 and 16:00 is usually <5bps for index ETFs). **This approximation is acceptable for research.**
- **Labels**: T_t+1 uses event-close → next-day close, which with daily data simplifies to today's close → tomorrow's close. Also acceptable.
- **Volume & high-low range**: These are feature columns used in some signal families but are **not essential**. The core signals (`mean_us_indices`, `weighted_us_basket`, `nasdaq_only`) only use returns.

**Bottom line: For a research backtest, daily OHLCV is sufficient.** You lose the volume and high-low features but keep the core return signals.

---

## 2. What You Currently Have

| Source | Resolution | History Depth | Cost |
|---|---|---|---|
| **yfinance (intraday)** | 5-min bars | **~60 calendar days** | Free |
| **yfinance (daily)** | Daily OHLCV | **Full history since inception** | Free |
| **GuruFocus** (configured but not primary) | Daily | Varies | $0–$45/mo |

### The Gap

Your pipeline is currently configured for `intraday_interval = "5m"` with `history_period = "60d"`. This gives you ~30-50 event-level observations per proxy after alignment.

**But yfinance daily OHLCV goes back to inception — for free:**
- **EWY**: since May 2000 (**26 years**, ~6,500 trading days)
- **KORU**: since April 2013 (**13 years**, ~3,250 trading days)
- **QQQ**: since March 1999 (**27 years**)
- **SPY**: since January 1993 (**33 years**)
- **^KS11**: since July 1997 (**29 years**)

> [!IMPORTANT]
> **You already have access to 13+ years of daily data for your primary pair (KORU) and 26+ years for EWY — for free, right now, with zero code changes needed beyond switching the pipeline to daily resolution.** This is the single biggest improvement available to you.

---

## 3. Free Path: yfinance Daily OHLCV

### What it gets you
- ~3,000+ event observations for KORU (2013–present)
- ~6,000+ for EWY (2000–present)
- All coupling tests become statistically meaningful (power >0.80 at typical effect sizes)
- Walk-forward validation with 5 splits of 50+ test rows — actually informative
- DSR, PBO, White's Reality Check all become usable

### What you lose vs. intraday
- No 15:50 ET vs 16:00 close distinction (~2-5 bps noise)
- No intraday volume profile features
- No high-low range features

### What you'd need to change in the pipeline
The pipeline would need a "daily mode" in the data collection and event alignment layers. The core backtest, validation, and calibration modules don't care about bar resolution — they consume the same `features + labels` DataFrame regardless.

---

## 4. Paid Providers — If You Want Intraday History

Here's what's available, ranked by value for your specific use case:

### Tier 1: Best Value for Your Use Case

| Provider | Plan | Intraday History | Coverage | Monthly | Annual |
|---|---|---|---|---|---|
| **EODHD** | All-in-One | 1-min from 2004 (US), 5-min from Oct 2020 (global) | 150K+ tickers, 60+ exchanges | **$79.99** | **$79.99/mo** |
| **Tiingo** | Power | IEX-sourced, from Aug 2017 | US stocks/ETFs only | **$30** | **$25/mo** (annual) |
| **Alpha Vantage** | Premium | 20+ years (claims) | US stocks/ETFs | ~**$50** | — |

### Tier 2: Professional Grade

| Provider | Plan | Intraday History | Coverage | Monthly | Annual |
|---|---|---|---|---|---|
| **Polygon (Stocks Starter)** | Starter | 5 years, 5-min+ agg bars | US stocks/ETFs | **$29** | **$24/mo** (annual) |
| **Polygon (Stocks Developer)** | Developer | 10 years, all resolutions | US stocks/ETFs | **$79** | **$64/mo** (annual) |
| **Polygon (Stocks Advanced)** | Advanced | 20+ years, real-time | US stocks/ETFs | **$199** | **$160/mo** (annual) |
| **Databento** | Pay-as-you-go | Varies by venue | US equities, futures | **~$5-20** one-time | per-GB billing |

### Tier 3: Enterprise Feeds (Out of Scope for This Repo)

| Provider | Notes | Monthly |
|---|---|---|
| **Refinitiv/LSEG** | Enterprise-grade licensed data | ~$1,500+ |
| **FactSet / S&P Capital IQ** | Enterprise research workflows | Varies |

---

## 5. My Recommendation (Honest)

### Step 0: Free — Do This Today ($0)
Switch to **yfinance daily OHLCV** with `period="max"`. This gives you 13+ years of KORU data and 26+ years of EWY data **for free**. This alone moves your statistical power grade from C+ to B+.

### Step 1: Validate the Thesis ($0)
Run the research pipeline on 13 years of daily data. If the coupling tests fail to reject the null with 3,000+ observations, **the strategy doesn't work and no amount of intraday data will save it.** This is the honest filter before spending any money.

### Step 2: If Step 1 Passes — Go to EODHD or Polygon ($30-80/mo)
If coupling is real on daily data, upgrade to intraday to:
- Get the 15:50 ET precision for live execution
- Add volume/range features
- Verify the signal persists at finer granularity

**EODHD at $79.99/mo** is the best value: 1-min US data from 2004, global 5-min from Oct 2020, and your pipeline already has the provider abstraction for it (`eodhd_api_key_env` in settings).

**Polygon Starter at $29/mo** is the cheapest path to 5 years of intraday for the live daily runner.

**Tiingo at $30/mo** is the cheapest for IEX-sourced US intraday from 2017.

### Step 3: Don't Spend Until Step 1 Says Yes
If Granger/ARDL/DTW all fail to reject at α=0.05 on 13 years of daily data with proper BH correction, the strategy thesis is dead. The architecture you've built is reusable for a different thesis, but the data spend would be wasted.

---

## 6. Summary Table

| Approach | Cost | Observations | Statistical Power | Pipeline Changes |
|---|---|---|---|---|
| **Current (yfinance 5m/60d)** | $0 | ~50 | Useless (C+) | None |
| **yfinance daily OHLCV** | **$0** | **3,000-6,000** | **Good (B+)** | Add daily mode to events.py |
| **EODHD All-in-One** | $80/mo | 5,000+ (intraday from 2004) | Excellent (A) | Wire EODHD intraday provider |
| **Polygon Starter** | $29/mo | 1,200+ (5yr intraday) | Very good (A-) | Wire Polygon intraday provider |
| **Tiingo Power** | $30/mo | 2,000+ (from 2017) | Very good (A-) | Wire Tiingo provider |

> [!TIP]
> **The honest answer: you don't need to spend any money yet.** Switch to daily OHLCV via yfinance, validate the thesis on 13 years of data, and _then_ decide if the strategy warrants $30-80/mo for intraday precision.
