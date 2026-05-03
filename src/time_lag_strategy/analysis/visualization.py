from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from time_lag_strategy.strategy.sizing import PositionCaps, uncertainty_adjusted_kelly

# Set the style once for all plots
sns.set_theme(style="whitegrid", palette="muted")


def plot_anomalies(
    daily_prices: pd.DataFrame,
    anomalies_df: pd.DataFrame,
    symbol: str,
    output_path: str | Path,
) -> None:
    """Plot price chart highlighting return, range, and volume anomalies."""
    symbol_prices = daily_prices[daily_prices["symbol"] == symbol].copy()
    if symbol_prices.empty:
        raise ValueError(f"No price data found for symbol {symbol}")
    
    symbol_prices["session_date"] = pd.to_datetime(symbol_prices["session_date"])
    symbol_prices = symbol_prices.sort_values("session_date")

    symbol_anomalies = pd.DataFrame()
    if not anomalies_df.empty and "symbol" in anomalies_df.columns:
        symbol_anomalies = anomalies_df[anomalies_df["symbol"] == symbol].copy()
    if not symbol_anomalies.empty:
        symbol_anomalies["date"] = pd.to_datetime(symbol_anomalies["date"])

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10), sharex=True, gridspec_kw={'height_ratios': [3, 1, 1]})
    fig.suptitle(f"Anomaly Detection: {symbol}", fontsize=16)

    # Plot 1: Close Price + Return Anomalies
    ax1.plot(symbol_prices["session_date"], symbol_prices["close"], label="Close Price", color="blue", linewidth=1.5)
    
    if not symbol_anomalies.empty:
        ret_anom = symbol_anomalies[symbol_anomalies["metric"] == "close_return"]
        if not ret_anom.empty:
            ax1.scatter(ret_anom["date"], ret_anom["close"], color="red", label="Return Anomaly", s=50, zorder=5)

    ax1.set_ylabel("Price")
    ax1.legend(loc="upper left")
    ax1.set_title("Close Price")

    # Plot 2: Intraday Range + Range Anomalies
    range_series = (symbol_prices["high"] / symbol_prices["low"] - 1.0) * 100
    ax2.plot(symbol_prices["session_date"], range_series, label="Intraday Range (%)", color="orange", linewidth=1)
    
    if not symbol_anomalies.empty:
        rng_anom = symbol_anomalies[symbol_anomalies["metric"] == "intraday_range"]
        if not rng_anom.empty:
            # We need to map dates back to the range values to plot them correctly, or just use axvline
            for _, row in rng_anom.iterrows():
                ax2.axvline(row["date"], color="red", linestyle="--", alpha=0.5, linewidth=1)
            ax2.plot([], [], color="red", linestyle="--", label="Range Anomaly") # Dummy for legend

    ax2.set_ylabel("Range (%)")
    ax2.legend(loc="upper left")
    ax2.set_title("Intraday Range Expansion")

    # Plot 3: Volume + Volume Anomalies
    ax3.bar(symbol_prices["session_date"], symbol_prices["volume"], label="Volume", color="gray", alpha=0.5)
    
    if not symbol_anomalies.empty:
        vol_anom = symbol_anomalies[symbol_anomalies["metric"] == "volume"]
        if not vol_anom.empty:
            for _, row in vol_anom.iterrows():
                ax3.axvline(row["date"], color="red", linestyle="--", alpha=0.5, linewidth=1)
            ax3.plot([], [], color="red", linestyle="--", label="Volume Anomaly")

    ax3.set_ylabel("Volume")
    ax3.legend(loc="upper left")
    ax3.set_title("Volume Expansion")

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_volatility(
    residuals: np.ndarray,
    conditional_variance: np.ndarray,
    output_path: str | Path,
) -> None:
    """Plot squared residuals vs conditional variance."""
    fig, ax = plt.subplots(figsize=(10, 5))
    
    ax.plot(residuals**2, label="Squared Residuals", color="lightgray", alpha=0.8, linewidth=1)
    ax.plot(conditional_variance, label="GARCH(1,1) Conditional Variance", color="red", linewidth=1.5)
    
    ax.set_title("ARX-GARCH(1,1) Volatility Model")
    ax.set_xlabel("Time (steps)")
    ax.set_ylabel("Variance")
    ax.legend(loc="upper right")
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_kelly_curve(
    mu_hat_range: np.ndarray,
    se_mu: float,
    sigma2: float,
    price: float,
    caps: PositionCaps,
    k_fraction: float,
    z_score: float,
    leveraged: bool,
    output_path: str | Path,
) -> None:
    """Plot position sizing curves across a range of expected returns."""
    
    shares_list = []
    fraction_list = []
    
    for mu in mu_hat_range:
        pos = uncertainty_adjusted_kelly(
            mu_hat=mu,
            se_mu=se_mu,
            sigma2=sigma2,
            price=price,
            caps=caps,
            k_fraction=k_fraction,
            z_score=z_score,
            leveraged=leveraged,
        )
        shares_list.append(pos.shares)
        fraction_list.append(pos.target_fraction)
        
    fig, ax1 = plt.subplots(figsize=(10, 5))
    
    color1 = "tab:blue"
    ax1.set_xlabel(r"Expected Net Return ($\hat{\mu}$)")
    ax1.set_ylabel("Target Fraction of Account", color=color1)
    ax1.plot(mu_hat_range, fraction_list, color=color1, linewidth=2, label="Target Fraction")
    ax1.tick_params(axis="y", labelcolor=color1)
    
    # Add horizontal lines for caps
    effective_cap = min(caps.max_account_risk_fraction, caps.max_etf_notional_fraction)
    if leveraged:
        effective_cap *= caps.leveraged_etf_fraction_multiplier
    ax1.axhline(effective_cap, color="red", linestyle="--", label=f"Cap ({effective_cap:.2f})")
    ax1.legend(loc="upper left")
    
    ax2 = ax1.twinx()
    color2 = "tab:orange"
    ax2.set_ylabel("Shares to Buy", color=color2)
    ax2.plot(mu_hat_range, shares_list, color=color2, linewidth=2, linestyle=":", label="Shares")
    ax2.tick_params(axis="y", labelcolor=color2)
    ax2.legend(loc="lower right")
    
    lev_str = "Leveraged" if leveraged else "Unleveraged"
    plt.title(f"Uncertainty-Adjusted Kelly Sizing ({lev_str})\n"
              f"Price=${price}, $\\sigma^2$={sigma2:.4f}, SE($\\mu$)={se_mu:.4f}")
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close(fig)
