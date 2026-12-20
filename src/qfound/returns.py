"""Module 1: returns and volatility."""
import numpy as np
import pandas as pd

TRADING_DAYS = 252


def simple_returns(prices):
    """R_t = P_t / P_{t-1} - 1. Simple returns add across assets."""
    p = pd.Series(prices, dtype=float)
    return p.pct_change().dropna()


def log_returns(prices):
    """r_t = ln(P_t / P_{t-1}). Log returns add across time."""
    p = pd.Series(prices, dtype=float)
    return np.log(p).diff().dropna()


def annualise_vol(daily_vol, periods=TRADING_DAYS):
    """Square-root-of-time rule: sigma_annual = sigma_daily * sqrt(periods).

    Assumes independent returns; volatility clustering makes it understate risk.
    """
    return float(daily_vol) * np.sqrt(periods)


def rolling_vol(returns, window=63, periods=TRADING_DAYS):
    """Rolling annualised volatility over `window` observations."""
    return pd.Series(returns, dtype=float).rolling(window).std() * np.sqrt(periods)
