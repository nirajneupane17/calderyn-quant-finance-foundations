"""qfound: small, readable reference implementations for Quantitative Finance Foundations.

Every function mirrors a formula taught in the Calderyn Institute course, so learners can
read the code next to the lesson. The aim is clarity, not speed.
"""
from .returns import simple_returns, log_returns, annualise_vol, rolling_vol
from .portfolio import portfolio_vol, covariance_matrix
from .pricing import present_value, bond_price, binomial_call, binomial_put
from .risk import var_normal, es_normal, var_historical, es_historical
from .backtest import exceptions, basel_zone, kupiec_test, christoffersen_test

__all__ = [
    "simple_returns", "log_returns", "annualise_vol", "rolling_vol",
    "portfolio_vol", "covariance_matrix",
    "present_value", "bond_price", "binomial_call", "binomial_put",
    "var_normal", "es_normal", "var_historical", "es_historical",
    "exceptions", "basel_zone", "kupiec_test", "christoffersen_test",
]
__version__ = "0.1.0"
