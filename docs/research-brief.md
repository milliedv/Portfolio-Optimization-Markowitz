# Research Brief — Portfolio Optimization

## Abstract
This project applies a mean–variance framework to five monthly return series over January 2014–December 2018. It estimates annualized expected returns and covariance, constructs the efficient frontier under long-only fully invested constraints, and compares equal-weight, global minimum-variance and maximum-Sharpe allocations. The maximum-Sharpe portfolio uses an assumed 3% annual risk-free rate.

## Data and scope
The supplied workbook contains 60 monthly observations for ABBV-US, EMN-US, HBI-US, INTU-US and SIVB-US. The original data vendor, download date, adjusted-price/return methodology and redistribution rights are not stated in the workbook. Raw data is therefore omitted from this public project package.

## Methods
Monthly arithmetic mean returns and sample covariance are annualized by multiplying by 12. Portfolio return is `w'μ`; portfolio volatility is `sqrt(w'Σw)`. The GMVP minimizes variance. The maximum-Sharpe portfolio maximizes `(w'μ − 0.03) / sqrt(w'Σw)`. All optimized weights are constrained to [0,1] and sum to 1.

## Selected results
The computed comparison is available in `../outputs/portfolio_comparison.csv`; portfolio allocations are in `../outputs/portfolio_weights.csv`. These figures are generated from the supplied workbook, not independently verified against a licensed source dataset.

## Limitations
Results are sensitive to the short five-year sample, estimated means/covariances, annualization convention, 3% risk-free assumption and long-only constraints. Mean–variance optimization can produce unstable weights when expected returns and covariances are estimated with error. Historical results are not predictive and should not be interpreted as investment advice.

## Academic integrity and provenance
This is a reconstruction of the user's supplied FINS2624 iLab workbook and reflective writing. The project does not claim the original workbook calculations or data provenance have been independently audited. Confirm course publication rules and data licensing before public release of any raw inputs or assignment material.
