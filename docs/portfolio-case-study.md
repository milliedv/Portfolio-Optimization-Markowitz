# Portfolio Optimization — Website Case Study

**Focus:** Quantitative finance · Investment management · Portfolio construction

## Overview

This project applies the Markowitz mean–variance framework to a five-asset portfolio. Using 60 monthly return observations from January 2014 to December 2018, it examines the trade-off between expected return and portfolio risk under a fully invested, long-only constraint.

## Research questions

1. How does diversification affect portfolio volatility?
2. How do asset return correlations influence portfolio risk?
3. How do the minimum-variance and maximum-Sharpe allocations compare with an equal-weight benchmark?

## Data and methodology

The dataset contains monthly returns for ABBV-US, EMN-US, HBI-US, INTU-US and SIVB-US. Monthly arithmetic mean returns and the sample covariance matrix are annualized by multiplying by 12. The annual risk-free rate is assumed to be 3%.

All portfolio weights are constrained to the interval [0, 1] and sum to 1. The Global Minimum Variance Portfolio minimizes portfolio variance. The Maximum Sharpe Portfolio maximizes excess return per unit of volatility. An equal-weight allocation is included as a benchmark.

## Selected findings

- **Global Minimum Variance:** expected annual return of 12.52%, annual volatility of 14.57% and Sharpe ratio of 0.653.
- **Maximum Sharpe:** expected annual return of 21.19%, annual volatility of 17.16% and Sharpe ratio of 1.060.
- **Equal-weight benchmark:** expected annual return of 11.92%, annual volatility of 16.74% and Sharpe ratio of 0.533.

The GMVP produces the lowest estimated volatility among the three portfolios. The Maximum Sharpe Portfolio delivers the highest estimated Sharpe ratio in the sample, with a concentrated allocation to INTU-US. These are historical in-sample estimates, not evidence of future performance.

## Tools and skills

Python, pandas, NumPy, SciPy, Matplotlib, Excel, mean–variance optimization, covariance analysis, efficient frontier construction, portfolio risk measurement and quantitative interpretation.

## Limitations and integrity

The analysis is based on 60 monthly observations and an assumed 3% risk-free rate. Portfolio weights and risk-return estimates are sensitive to the sample and estimation error. Transaction costs, taxes, liquidity and rebalancing are not modelled. The original data vendor and redistribution licence are not documented, so raw observations are excluded. This is an academic reconstruction of a FINS2624 iLab exercise, not investment advice.
