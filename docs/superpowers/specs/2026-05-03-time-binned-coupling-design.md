# Time-Binned Coupling Regime Design

## Summary

The signed coupling scan found historical events, but latest rolling windows did
not show tradable agreement. The next question is whether a user-observed period,
especially 2019-2022, was a real coupling regime rather than a gut feeling. This
design adds a research report that tests fixed calendar bins, an explicit
2019-2022-vs-rest interaction model, and a simple detect-then-test check.

## Goals

- Test whether 2019-2022 had statistically stronger signed coupling than other
  periods.
- Compare 2019-2022 against placebo calendar bins so the result is not just a
  hand-picked story.
- Check whether a detector using data available by the end of 2021 would have
  found a signal that carried into 2022.
- Produce a markdown report that explains which pairs had foreign-index and
  tradable-proxy agreement inside the focus period.

## Method

The report uses the same daily pair frame as the signed scan:

- cause: US ETF or equal-weighted US basket daily close/open return
- foreign target: next foreign session open-to-close return
- proxy target: next US ETF/proxy close-to-close return

Fixed bins:

- pre-2013
- 2013-2015
- 2016-2018
- 2019-2022
- 2023-2026

For each pair, cause, target, and bin, run HAC OLS and record beta, IC, p-value,
direction, and sample count.

Interaction test:

```text
target = alpha
       + beta * cause_return
       + gamma * in_2019_2022
       + delta * cause_return * in_2019_2022
       + error
```

The interaction coefficient `delta` tests whether the slope in 2019-2022 was
different from the rest of the sample.

Detect-then-test:

- detection period: 2019-2021
- test period: 2022
- a pair passes only if both foreign index and proxy are significant in the
  detection period and keep the same signed direction in 2022.

## Detection Use

The production coupling detector should not trade because a historical bin was
good. Historical bins should calibrate what a real regime looks like. A current
candidate still needs recent signed agreement:

- current/recent `A -> B` significant direction
- current/recent `A -> T` significant same direction
- direction consistency across adjacent rolling windows
- multiple-testing correction across pairs and bins

The report will add a `regime_score` for research ranking:

```text
regime_score =
  focus_agreement
  + focus_interaction_strength
  + detect_then_test_confirmation
  + adjacent_bin_persistence
```

This score is for research prioritization only, not live promotion.

## Outputs

- `scripts/scan_time_binned_couplings.py`
- `docs/time_binned_coupling_report.md`
- tests for bin analysis, interaction tests, and detect-then-test behavior

## Non-Goals

- Do not change daily live execution.
- Do not auto-promote pairs.
- Do not replace the rolling signed scan; this is an additional diagnostic.
