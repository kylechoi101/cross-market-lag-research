from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from typing import Callable

import pandas as pd

from time_lag_strategy.alerts.telegram import TelegramSendResult
from time_lag_strategy.storage.duckdb_store import MarketDataStore


@dataclass(frozen=True)
class CouplingArtifact:
    proxy_symbol: str
    market: str
    promoted: bool
    granger_p: float
    ardl_p: float
    dtw_p: float
    sample_count: int
    as_of: str


@dataclass(frozen=True)
class SignalCandidate:
    proxy_symbol: str
    market: str
    signal_name: str
    score: float
    entry_threshold: float
    expected_net_return: float
    liquidity_ok: bool
    model_health_ok: bool
    shares: int
    as_of: date


@dataclass(frozen=True)
class ActiveTrade:
    proxy_symbol: str
    entry_date: str
    action: str
    entry_price: float
    shares: int


@dataclass(frozen=True)
class TradeDecision:
    proxy_symbol: str
    market: str
    action: str
    reason: str
    score: float
    entry_threshold: float
    expected_net_return: float
    shares: int
    as_of: str
    data_freshness: str = "unknown"
    threshold_source: str = "settings"
    validation_status: str = "unknown"
    evidence_json: str = "{}"


def evaluate_viability(
    candidate: SignalCandidate,
    *,
    coupling: CouplingArtifact | None,
    active_trade: ActiveTrade | None,
) -> TradeDecision:
    reason = _first_rejection_reason(candidate, coupling, active_trade)
    action = "BUY" if reason is None else "NO_TRADE"
    return TradeDecision(
        proxy_symbol=candidate.proxy_symbol,
        market=candidate.market,
        action=action,
        reason=reason or "viable_trade",
        score=candidate.score,
        entry_threshold=candidate.entry_threshold,
        expected_net_return=candidate.expected_net_return,
        shares=candidate.shares,
        as_of=candidate.as_of.isoformat(),
    )


def _first_rejection_reason(
    candidate: SignalCandidate,
    coupling: CouplingArtifact | None,
    active_trade: ActiveTrade | None,
) -> str | None:
    if active_trade is not None:
        return "active_trade_exists"
    if coupling is None:
        return "coupling_missing"
    if not coupling.promoted:
        return "coupling_not_promoted"
    if candidate.score < candidate.entry_threshold:
        return "score_below_threshold"
    if candidate.expected_net_return <= 0:
        return "expected_net_return_non_positive"
    if not candidate.liquidity_ok:
        return "liquidity_failed"
    if not candidate.model_health_ok:
        return "model_health_failed"
    if candidate.shares <= 0:
        return "position_size_zero"
    return None


def persist_coupling_artifacts(
    store: MarketDataStore,
    artifacts: list[CouplingArtifact],
) -> None:
    frame = pd.DataFrame([asdict(artifact) for artifact in artifacts])
    if frame.empty:
        frame = pd.DataFrame(
            columns=[
                "proxy_symbol",
                "market",
                "promoted",
                "granger_p",
                "ardl_p",
                "dtw_p",
                "sample_count",
                "as_of",
            ]
        )
    store.upsert_table("promoted_pairs", frame, key_columns=["proxy_symbol"])


def persist_trade_decisions(
    store: MarketDataStore,
    decisions: list[TradeDecision],
) -> None:
    frame = pd.DataFrame([asdict(decision) for decision in decisions])
    if frame.empty:
        frame = pd.DataFrame(
            columns=[
                "proxy_symbol",
                "market",
                "action",
                "reason",
                "score",
                "entry_threshold",
                "expected_net_return",
                "shares",
                "as_of",
                "data_freshness",
                "threshold_source",
                "validation_status",
                "evidence_json",
            ]
        )
    store.upsert_table(
        "daily_signal_decisions",
        frame,
        key_columns=["proxy_symbol", "as_of"],
    )


def persist_active_trade(store: MarketDataStore, active_trade: ActiveTrade) -> None:
    store.upsert_table(
        "active_paper_trades",
        pd.DataFrame([asdict(active_trade)]),
        key_columns=["proxy_symbol"],
    )


def load_active_trade(
    store: MarketDataStore,
    proxy_symbol: str,
) -> ActiveTrade | None:
    if not store.table_exists("active_paper_trades"):
        return None
    trades = store.read_table("active_paper_trades")
    rows = trades[trades["proxy_symbol"] == proxy_symbol]
    if rows.empty:
        return None
    row = rows.sort_values("entry_date").iloc[-1]
    return ActiveTrade(
        proxy_symbol=str(row["proxy_symbol"]),
        entry_date=str(row["entry_date"]),
        action=str(row["action"]),
        entry_price=float(row["entry_price"]),
        shares=int(row["shares"]),
    )


def send_viable_alerts(
    decisions: list[TradeDecision],
    *,
    sender: Callable[[str], object],
) -> list[object]:
    results: list[object] = []
    for decision in decisions:
        if decision.action != "BUY":
            continue
        results.append(sender(format_trade_decision_alert(decision)))
    return results


def format_trade_decision_alert(decision: TradeDecision) -> str:
    return "\n".join(
        [
            f"BUY {decision.proxy_symbol} ({decision.market})",
            f"Date: {decision.as_of}",
            f"Score: {decision.score:+.4f}",
            f"Entry threshold: {decision.entry_threshold:+.4f}",
            f"Expected net edge: {decision.expected_net_return:+.2%}",
            f"Shares: {decision.shares}",
            f"Reason: {decision.reason}",
        ]
    )
