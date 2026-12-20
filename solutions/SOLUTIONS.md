# Exercise solutions

Try each exercise in the notebook first. These solutions use the `qfound` package (`pip install -e .`).

## Module 1: when was volatility highest?

```python
import numpy as np, pandas as pd, qfound as qf
logret = qf.log_returns(prices)               # prices loaded as in the notebook
roll = qf.rolling_vol(logret, window=63)
print(roll.idxmax(), f"{roll.max():.1%}")
```

On real S&P 500 data the peak falls in March 2020, when COVID-19 lockdowns triggered the fastest equity sell-off on record. The point of the exercise: a single full-sample volatility hides regimes like this, which is why GARCH-type models let volatility change over time.

## Module 2: when does diversification stop helping?

Portfolio volatility equals the weighted average of the two volatilities only when ρ = 1. For any ρ < 1 it is lower, so diversification helps for every correlation below one; the benefit shrinks as ρ rises and disappears at ρ = 1.

```python
for rho in (-0.5, 0, 0.3, 0.8, 1.0):
    print(rho, f"{qf.portfolio_vol([.6, .4], [.2, .1], [[1, rho], [rho, 1]]):.2%}")
```

## Module 3: binomial put and put–call parity

```python
S, u, d, r, K = 100, 1.20, 0.90, 0.05, 100
C = qf.binomial_call(S, u, d, r, K)          # 9.52
P = qf.binomial_put(S, u, d, r, K)           # 4.76
print(round(C - P, 4), round(S - K / (1 + r), 4))   # both 4.7619
```

## Module 4: does the VaR model pass in 2020?

```python
r = -logret
var_fc = r.rolling(250).quantile(0.99).shift(1).dropna()
hits = (r.loc[var_fc.index] > var_fc).astype(int)
x = int(hits.loc["2020"].sum()); n = int(hits.loc["2020"].count())
print(x, n, qf.basel_zone(x), qf.kupiec_test(n, x))
```

A 250-day historical VaR built on calm 2019 data typically records far more than 2.5 exceptions in 2020 and lands in the yellow or red zone, even when the full-sample test passes. Full-sample backtests average calm and stressed years together and can hide failures exactly when they matter.
