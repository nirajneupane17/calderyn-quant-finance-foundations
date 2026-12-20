<p align="center"><img src="https://calderyninstitute.com/wp-content/uploads/2026/12/01_quantitative_finance_foundations.png" alt="Quantitative Finance Foundations" width="760"></p>

# Quantitative Finance Foundations: Python labs

**Learn the core of quantitative finance by computing it yourself.** Four hands-on Jupyter labs, a small tested Python package and a formula cheat sheet covering returns and volatility, fat tails, portfolio risk, bond and option pricing, Value at Risk, Expected Shortfall and backtesting.

These labs accompany the free **[Quantitative Finance Foundations](https://calderyninstitute.com/courses/quantitative-finance-foundations/)** course from [Calderyn Institute](https://calderyninstitute.com). You can use them on their own, or alongside the course's lessons and quizzes.

[![License: MIT](https://img.shields.io/badge/License-MIT-0066FF.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.9%2B-0A1628.svg) [![Course](https://img.shields.io/badge/course-free%20at%20calderyninstitute.com-C9A45C.svg)](https://calderyninstitute.com/courses/quantitative-finance-foundations/)

## What you will learn

- Compute **simple and log returns** and know when each one adds up
- **Annualise volatility** with the square-root-of-time rule, and see where it breaks
- Measure **fat tails** and why two assets with equal volatility can carry very different tail risk
- Calculate **portfolio volatility** and the effect of correlation on diversification
- **Price bonds** by discounting and **options** by no-arbitrage in a binomial model
- Compute **VaR and Expected Shortfall**, then **backtest** a risk model with the Basel traffic light and the Kupiec test

## The labs

| Module | Topic | What you do | Notebook | Run |
|---|---|---|---|---|
| 1 | **Returns and volatility** | Simple vs log returns, annualising volatility, rolling volatility | [`01_returns_and_volatility.ipynb`](notebooks/01_returns_and_volatility.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nirajneupane17/calderyn-quant-finance-foundations/blob/main/notebooks/01_returns_and_volatility.ipynb) |
| 2 | **Probability for finance** | Skewness, kurtosis, fat tails, correlation, portfolio volatility | [`02_probability_and_fat_tails.ipynb`](notebooks/02_probability_and_fat_tails.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nirajneupane17/calderyn-quant-finance-foundations/blob/main/notebooks/02_probability_and_fat_tails.ipynb) |
| 3 | **Time value and pricing** | Discounting, bond pricing, price–yield curve, binomial options | [`03_time_value_and_pricing.ipynb`](notebooks/03_time_value_and_pricing.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nirajneupane17/calderyn-quant-finance-foundations/blob/main/notebooks/03_time_value_and_pricing.ipynb) |
| 4 | **Measuring risk** | Historical and normal VaR and ES, rolling backtest, Kupiec test | [`04_measuring_risk.ipynb`](notebooks/04_measuring_risk.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nirajneupane17/calderyn-quant-finance-foundations/blob/main/notebooks/04_measuring_risk.ipynb) |

Each notebook loads daily S&P 500 closes from [FRED](https://fred.stlouisfed.org/series/SP500) (public, no API key) and falls back to simulated prices offline, so every cell always runs. Each ends with an exercise; worked answers are in [`solutions/SOLUTIONS.md`](solutions/SOLUTIONS.md).

## Suggested learning path

1. Read the lesson on the [course page](https://calderyninstitute.com/courses/quantitative-finance-foundations/) (two lessons are free to preview without an account).
2. Open the matching notebook in Colab and run it top to bottom.
3. Change the inputs: a different confidence level, window or correlation, and predict the result before you run it.
4. Attempt the exercise, then compare with the solution.
5. Take the module quiz on the course site.

## The `qfound` package

Every formula in the course has a short, readable implementation in [`src/qfound`](src/qfound), checked by tests against the numbers used in the lessons.

```python
import qfound as qf

qf.annualise_vol(0.012)                                    # 0.1905  (1.2% daily -> 19.0% a year)
qf.portfolio_vol([0.6, 0.4], [0.20, 0.10], [[1, .3], [.3, 1]])  # 0.1374
qf.bond_price(coupon=5, face=100, years=3, yld=0.04)       # 102.78
qf.binomial_call(S=100, u=1.2, d=0.9, r=0.05, K=100)       # 9.52
qf.var_normal(0.012, level=0.99, value=1_000_000)          # 27,916
qf.es_normal(0.012, level=0.99, value=1_000_000)           # 31,983
qf.basel_zone(6)                                           # 'yellow'
```

| Module | Functions |
|---|---|
| `returns` | `simple_returns`, `log_returns`, `annualise_vol`, `rolling_vol` |
| `portfolio` | `covariance_matrix`, `portfolio_vol` |
| `pricing` | `present_value`, `bond_price`, `binomial_call`, `binomial_put` |
| `risk` | `var_normal`, `es_normal`, `var_historical`, `es_historical` |
| `backtest` | `exceptions`, `basel_zone`, `kupiec_test`, `christoffersen_test` |

All the formulas are collected in the **[cheat sheet](docs/cheatsheet.md)**.

## Run locally

```bash
git clone https://github.com/nirajneupane17/calderyn-quant-finance-foundations.git
cd calderyn-quant-finance-foundations
pip install -e ".[dev]"
pytest            # 7 tests, all numbers from the course
jupyter lab
```

## Repository layout

```
notebooks/   four module labs (run in Colab or Jupyter)
src/qfound/  reference implementations of every course formula
tests/       tests that check the implementations against the lessons
solutions/   worked answers to the notebook exercises
docs/        formula cheat sheet
```

## Go further

Open-source research code by the same author, for when you finish the foundations:

- [VaR-CVaR-Expected-Shortfall-Modeling](https://github.com/nirajneupane17/VaR-CVaR-Expected-Shortfall-Modeling): VaR, CVaR and ES in depth
- [VaR-Backtesting-SR11-7](https://github.com/nirajneupane17/VaR-Backtesting-SR11-7): walk-forward VaR backtesting under SR 11-7
- [es-backtesting](https://github.com/nirajneupane17/es-backtesting): backtesting Expected Shortfall under regime shifts
- [GARCH-Volatility-Forecasting](https://github.com/nirajneupane17/GARCH-Volatility-Forecasting): volatility that changes over time
- [Monte-Carlo-Risk-Derivatives-Pricing](https://github.com/nirajneupane17/Monte-Carlo-Risk-Derivatives-Pricing): Monte Carlo pricing
- [Fixed-Income-Risk-Duration-Modeling](https://github.com/nirajneupane17/Fixed-Income-Risk-Duration-Modeling): duration and interest-rate risk

More labs are listed on the [Calderyn Quant Labs](https://calderyninstitute.com/quant-labs/) page.

## About

Written by **Niraj Neupane, CA (ICAI)**, Financial Economist at Calderyn Institute. Questions and suggestions are welcome through [GitHub issues](https://github.com/nirajneupane17/calderyn-quant-finance-foundations/issues) or at info@calderyninstitute.com.

If you use these materials, please cite them using [`CITATION.cff`](CITATION.cff).

## Disclaimer

For education only. Nothing here is investment advice or a recommendation to buy or sell any financial instrument. Models are illustrations with stated assumptions and should be validated before any professional use.

Licensed under the [MIT License](LICENSE).
