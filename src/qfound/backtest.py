"""Module 4: backtesting VaR forecasts."""
import numpy as np
from scipy.stats import chi2


def exceptions(returns, var_forecasts):
    """1 where the loss (-return) exceeds the VaR forecast, else 0."""
    losses = -np.asarray(returns, dtype=float)
    return (losses > np.asarray(var_forecasts, dtype=float)).astype(int)


def basel_zone(n_exceptions):
    """Basel traffic light for 250 days of 99% VaR: green 0-4, yellow 5-9, red 10+."""
    return "green" if n_exceptions <= 4 else ("yellow" if n_exceptions <= 9 else "red")


def kupiec_test(n, x, p=0.01):
    """Kupiec proportion-of-failures test. Returns (LR statistic, p-value)."""
    if x == 0:
        lr = -2 * n * np.log(1 - p)
    elif x == n:
        lr = -2 * n * np.log(p)
    else:
        ph = x / n
        lr = -2 * ((n - x) * np.log(1 - p) + x * np.log(p) - (n - x) * np.log(1 - ph) - x * np.log(ph))
    return float(lr), float(1 - chi2.cdf(lr, 1))


def christoffersen_test(hits):
    """Christoffersen independence test on a 0/1 exception series. Returns (LR, p-value)."""
    h = np.asarray(hits, dtype=int)
    a, b = h[:-1], h[1:]
    n00 = np.sum((a == 0) & (b == 0)); n01 = np.sum((a == 0) & (b == 1))
    n10 = np.sum((a == 1) & (b == 0)); n11 = np.sum((a == 1) & (b == 1))
    pi01 = n01 / max(n00 + n01, 1); pi11 = n11 / max(n10 + n11, 1)
    pi = (n01 + n11) / max(n00 + n01 + n10 + n11, 1)

    def ll(p, k0, k1):
        out = 0.0
        if k0: out += k0 * np.log(1 - p) if p < 1 else -np.inf
        if k1: out += k1 * np.log(p) if p > 0 else -np.inf
        return out

    lr = -2 * (ll(pi, n00 + n10, n01 + n11) - ll(pi01, n00, n01) - ll(pi11, n10, n11))
    return float(lr), float(1 - chi2.cdf(lr, 1))
