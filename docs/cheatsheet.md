# Quantitative Finance Foundations: formula cheat sheet

Companion to the [Calderyn Institute course](https://calderyninstitute.com/courses/quantitative-finance-foundations/). Each formula has a reference implementation in [`src/qfound`](../src/qfound).

## 1. Returns and volatility

| Quantity | Formula | `qfound` |
|---|---|---|
| Simple return | $R_t = P_t / P_{t-1} - 1$ | `simple_returns` |
| Log return | $r_t = \ln(P_t / P_{t-1})$ | `log_returns` |
| Multi-period log return | $r_{0,T} = \sum_t r_t = \ln(P_T / P_0)$ | |
| Sample volatility | $\sigma = \sqrt{\tfrac{1}{n-1}\sum (r_t - \bar r)^2}$ | |
| Annualised volatility | $\sigma_{ann} = \sigma_{daily}\sqrt{252}$ | `annualise_vol` |

Simple returns add across assets; log returns add across time. The √252 rule assumes independent returns.

## 2. Probability for finance

| Quantity | Formula | `qfound` |
|---|---|---|
| Correlation | $\rho_{AB} = \mathrm{Cov}(r_A, r_B) / (\sigma_A \sigma_B)$ | |
| Two-asset volatility | $\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\rho\sigma_A\sigma_B$ | `portfolio_vol` |
| N-asset volatility | $\sigma_p = \sqrt{w^\top \Sigma w}$ | `portfolio_vol` |
| Excess kurtosis (normal) | $0$ | |

## 3. Time value and pricing

| Quantity | Formula | `qfound` |
|---|---|---|
| Present value | $PV = CF / (1+r)^t$ | `present_value` |
| Continuous discounting | $PV = CF\, e^{-rt}$ | `present_value(..., continuous=True)` |
| Bond price | $P = \sum_{t=1}^{T} C/(1+y)^t + F/(1+y)^T$ | `bond_price` |
| Risk-neutral probability | $q = (1 + r - d)/(u - d)$ | |
| One-period option | $V_0 = [q V_u + (1-q) V_d]/(1+r)$ | `binomial_call`, `binomial_put` |
| Put–call parity | $C - P = S - K/(1+r)$ | |

## 4. Measuring and testing risk

| Quantity | Formula | `qfound` |
|---|---|---|
| Normal VaR | $\mathrm{VaR}_\alpha = z_\alpha \sigma V$ | `var_normal` |
| Normal ES | $\mathrm{ES}_\alpha = \sigma V\,\varphi(z_\alpha)/(1-\alpha)$ | `es_normal` |
| Historical VaR / ES | loss quantile / mean loss beyond it | `var_historical`, `es_historical` |
| Square-root-of-time VaR | $\mathrm{VaR}_{h} = \mathrm{VaR}_1\sqrt{h}$ | |
| Expected exceptions | $n(1-\alpha)$; 2.5 for 250 days at 99% | |
| Basel traffic light | green 0–4, yellow 5–9, red 10+ | `basel_zone` |
| Kupiec POF test | LR on the exception rate, χ²(1) | `kupiec_test` |
| Christoffersen test | LR on exception independence, χ²(1) | `christoffersen_test` |

Key values: $z_{0.99} = 2.326$, $\varphi(z_{0.99})/0.01 = 2.665$, $z_{0.975} = 1.960$.
