"""Module 3: discounting, bonds and one-period binomial options."""
import numpy as np


def present_value(cash_flow, rate, t, continuous=False):
    """PV = CF / (1 + r)^t, or CF * exp(-r t) with continuous compounding."""
    if continuous:
        return float(cash_flow) * np.exp(-rate * t)
    return float(cash_flow) / (1 + rate) ** t


def bond_price(coupon, face, years, yld):
    """Price of an annual-coupon bond at a flat yield."""
    cfs = [coupon] * (years - 1) + [coupon + face]
    return sum(cf / (1 + yld) ** t for t, cf in enumerate(cfs, start=1))


def _q(u, d, r):
    q = (1 + r - d) / (u - d)
    if not 0 < q < 1:
        raise ValueError("No-arbitrage requires d < 1 + r < u")
    return q


def binomial_call(S, u, d, r, K):
    """One-period binomial call priced with the risk-neutral probability q."""
    q = _q(u, d, r)
    return (q * max(S * u - K, 0) + (1 - q) * max(S * d - K, 0)) / (1 + r)


def binomial_put(S, u, d, r, K):
    """One-period binomial put. Satisfies put-call parity: C - P = S - K/(1+r)."""
    q = _q(u, d, r)
    return (q * max(K - S * u, 0) + (1 - q) * max(K - S * d, 0)) / (1 + r)
