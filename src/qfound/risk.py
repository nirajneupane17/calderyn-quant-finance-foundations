"""Module 4: Value at Risk and Expected Shortfall. Losses are reported as positive numbers."""
import numpy as np
from scipy import stats


def var_normal(sigma, level=0.99, value=1.0, mu=0.0):
    """Parametric (normal) VaR: (z_level * sigma - mu) * value."""
    return (stats.norm.ppf(level) * sigma - mu) * value


def es_normal(sigma, level=0.99, value=1.0, mu=0.0):
    """Normal Expected Shortfall: sigma * phi(z) / (1 - level) - mu, times value."""
    z = stats.norm.ppf(level)
    return (sigma * stats.norm.pdf(z) / (1 - level) - mu) * value


def var_historical(returns, level=0.99):
    """Historical VaR: the `level` quantile of losses (-returns)."""
    losses = -np.asarray(returns, dtype=float)
    return float(np.quantile(losses, level))


def es_historical(returns, level=0.99):
    """Historical ES: the average loss on days at or beyond historical VaR."""
    losses = -np.asarray(returns, dtype=float)
    v = np.quantile(losses, level)
    return float(losses[losses >= v].mean())
