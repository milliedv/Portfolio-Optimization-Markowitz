# Portfolio Optimization — Website Case Study

**Focus:** Investment management · Quantitative finance · Risk–return analysis

## Overview
A five-asset portfolio analysis using Markowitz mean–variance optimization to examine how diversification and cross-asset covariance shape portfolio risk and expected return.

## Objective
Compare alternative portfolio constructions and identify allocations on the efficient frontier under a fully invested, long-only framework.

## Analytical workflow
1. Inspect and organize monthly return observations for five assets.
2. Estimate each asset's average return and the portfolio covariance matrix.
3. Annualize expected returns and covariance consistently.
4. Construct the efficient frontier by minimizing variance at target return levels.
5. Estimate the global minimum-variance and maximum-Sharpe portfolios.
6. Compare optimized portfolios with an equal-weight benchmark.

## Methods and tools
Markowitz mean–variance optimization; expected return; covariance; portfolio variance and volatility; Sharpe ratio; efficient frontier; Python, pandas, NumPy, SciPy and Matplotlib.

## Visual evidence
- `../figures/efficient_frontier.png`
- `../figures/portfolio_weights.png`
- `../figures/correlation_heatmap.png`

## Key outputs
The project reports portfolio-level expected return, annualized volatility, Sharpe ratio and asset weights. Numerical results are provided in the CSV files under `../outputs/`.

## Scope and limitations
The analysis is based on 60 monthly observations from January 2014 to December 2018 and uses a 3% assumed annual risk-free rate. The original data vendor and redistribution licence were not identified in the source workbook; raw market data is not included. Results are historical and sample-dependent, not investment recommendations.

## Individual contribution
The source materials establish that the work was completed in the context of FINS2624 iLab portfolio analysis. Do not describe this as an independent professional mandate or claim a real-money portfolio was managed.
