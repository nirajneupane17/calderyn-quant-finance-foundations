"""Module 2: correlation and portfolio volatility."""
import numpy as np


def covariance_matrix(vols, corr):
    """Build a covariance matrix from volatilities and a correlation matrix."""
    v = np.asarray(vols, dtype=float)
    c = np.asarray(corr, dtype=float)
    return np.outer(v, v) * c


def portfolio_vol(weights, vols, corr):
    """sigma_p = sqrt(w' Sigma w).

    For two assets with correlation rho, pass corr=[[1, rho], [rho, 1]].
    """
    w = np.asarray(weights, dtype=float)
    cov = covariance_matrix(vols, corr)
    return float(np.sqrt(w @ cov @ w))
