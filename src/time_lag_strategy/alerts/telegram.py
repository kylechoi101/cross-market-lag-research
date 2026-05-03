from __future__ import annotations

from dataclasses import dataclass

import requests


@dataclass(frozen=True)
class PaperAlert:
    action: str
    proxy_symbol: str
    score: float
    expected_net_return: float
    confidence: float
    liquidity_status: str
    target_fraction: float
    target_notional: float
    shares: int
    reason: str


@dataclass(frozen=True)
class TelegramSendResult:
    sent: bool
    dry_run: bool
    text: str
    status_code: int | None = None
    response_text: str | None = None


def format_paper_alert(alert: PaperAlert) -> str:
    action = alert.action.upper()
    return "\n".join(
        [
            f"PAPER {action} {alert.proxy_symbol}",
            f"Score: {alert.score:.4f}",
            f"Expected net edge: {alert.expected_net_return:.2%}",
            f"Confidence: {alert.confidence:.1%}",
            f"Liquidity: {alert.liquidity_status}",
            f"Target: {alert.target_fraction:.2%} / ${alert.target_notional:,.0f} / {alert.shares} shares",
            f"Reason: {alert.reason}",
        ]
    )


def send_telegram_message(
    *,
    token: str,
    chat_id: str,
    text: str,
    dry_run: bool = True,
    timeout: float = 10.0,
) -> TelegramSendResult:
    if dry_run:
        return TelegramSendResult(sent=False, dry_run=True, text=text)
    if not token or not chat_id:
        raise ValueError("Telegram token and chat_id are required when dry_run=False")
    response = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=timeout,
    )
    return TelegramSendResult(
        sent=response.ok,
        dry_run=False,
        text=text,
        status_code=response.status_code,
        response_text=response.text,
    )
