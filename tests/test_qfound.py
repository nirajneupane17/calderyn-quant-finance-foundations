"""Every number here appears in the course lessons or quizzes."""
import numpy as np
import pytest
import qfound as qf


def test_returns():
    assert qf.simple_returns([100, 110]).iloc[0] == pytest.approx(0.10)
    assert qf.log_returns([100, 110]).iloc[0] == pytest.approx(0.0953, abs=1e-4)
    lr = qf.log_returns([100, 102, 99, 104, 110])
    assert lr.sum() == pytest.approx(np.log(1.10))


def test_annualise():
    assert qf.annualise_vol(0.01) == pytest.approx(0.1587, abs=1e-4)
    assert qf.annualise_vol(0.012) == pytest.approx(0.1905, abs=1e-4)


def test_portfolio_vol():
    assert qf.portfolio_vol([0.6, 0.4], [0.2, 0.1], [[1, .3], [.3, 1]]) == pytest.approx(0.1374, abs=1e-4)
    assert qf.portfolio_vol([.5, .5], [.2, .2], [[1, 0], [0, 1]]) == pytest.approx(0.1414, abs=1e-4)
    assert qf.portfolio_vol([.7, .3], [.15, .25], [[1, 1], [1, 1]]) == pytest.approx(0.18)


def test_pricing():
    assert qf.bond_price(5, 100, 3, 0.04) == pytest.approx(102.78, abs=0.01)
    assert qf.present_value(100, 0.05, 2) == pytest.approx(90.70, abs=0.01)
    assert qf.present_value(100, 0.05, 2, continuous=True) == pytest.approx(90.48, abs=0.01)
    assert qf.binomial_call(100, 1.2, 0.9, 0.05, 100) == pytest.approx(9.52, abs=0.01)
    assert qf.binomial_put(50, 1.2, 0.8, 0.05, 50) == pytest.approx(3.57, abs=0.01)


def test_put_call_parity():
    S, u, d, r, K = 100, 1.2, 0.9, 0.05, 100
    lhs = qf.binomial_call(S, u, d, r, K) - qf.binomial_put(S, u, d, r, K)
    assert lhs == pytest.approx(S - K / (1 + r))


def test_risk():
    assert qf.var_normal(0.012, value=1e6) == pytest.approx(27_916, abs=1)
    assert qf.es_normal(0.012, value=1e6) == pytest.approx(31_983, abs=1)
    assert qf.var_normal(0.01, value=2e6) == pytest.approx(46_527, abs=1)
    r = np.random.default_rng(0).normal(0, 0.01, 100_000)
    assert qf.var_historical(r) == pytest.approx(qf.var_normal(0.01), rel=0.03)
    assert qf.es_historical(r) >= qf.var_historical(r)


def test_backtest():
    assert [qf.basel_zone(x) for x in (4, 5, 9, 10, 12)] == ["green", "yellow", "yellow", "red", "red"]
    lr, p = qf.kupiec_test(250, 3)
    assert p > 0.05
    lr, p = qf.kupiec_test(250, 12)
    assert p < 0.01
    hits = qf.exceptions([-0.03, 0.01, -0.005], [0.02, 0.02, 0.02])
    assert hits.tolist() == [1, 0, 0]
    _, p = qf.christoffersen_test(np.r_[np.zeros(240, int), np.ones(10, int)])
    assert p < 0.01
