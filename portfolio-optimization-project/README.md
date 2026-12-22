# Portfolio Optimization: Risk–Return Analysis and Efficient Frontier

**Project type:** Academic portfolio-management / quantitative finance case study  
**Course context:** FINS2624 iLab workbook (user-provided)  
**Tools:** Python, pandas, NumPy, SciPy, Matplotlib

## Project overview
This project reconstructs a five-asset, monthly-return portfolio analysis using a Markowitz mean–variance framework. It compares an equal-weight portfolio, a long-only global minimum-variance portfolio (GMVP), and a long-only maximum-Sharpe portfolio under an assumed annual risk-free rate of 3%.

The calculations in `outputs/` and figures in `figures/` were generated from the 60 monthly observations (January 2014–December 2018) in the supplied workbook. The raw return series is intentionally **not included** in this public package because the original market-data provider, licence and redistribution permission were not documented in the supplied materials.

## Research questions
1. How does diversification affect portfolio volatility?
2. How do asset covariances influence portfolio risk?
3. How do the GMVP and maximum-Sharpe portfolios differ in their risk–return profiles?

## Methodology
- Monthly arithmetic mean returns are annualized by multiplying by 12.
- Sample covariance of monthly returns is annualized by multiplying by 12.
- Portfolio expected return: `w' μ`.
- Portfolio volatility: `sqrt(w' Σ w)`.
- Sharpe ratio: `(portfolio return − 3% risk-free rate) / portfolio volatility`.
- Long-only fully invested constraint: weights sum to 1 and each weight is between 0 and 1.
- GMVP minimizes portfolio variance.
- Maximum-Sharpe portfolio maximizes the Sharpe ratio.
- Efficient frontier points minimize variance for a sequence of target expected returns.

## Important interpretation limits
- The input workbook contains five monthly return series labelled ABBV-US, EMN-US, HBI-US, INTU-US and SIVB-US, covering January 2014–December 2018 (60 observations).
- The source workbook does not identify the original data vendor, download date, return-adjustment methodology or redistribution licence. These details must be confirmed before publishing raw data.
- The results are historical, sample-dependent estimates—not forecasts or investment recommendations.
- Arithmetic annualization is used; compounded annual returns may differ.
- The 3% annual risk-free rate is an assumption carried over from the workbook's optimal-risky-portfolio section, not a verified contemporaneous rate series.
- The long-only constraint is imposed for this reconstruction. Confirm it against the original assignment instructions if the original model used different constraints.
- The SIVB-US series is a historical ticker label; this analysis does not imply that the security remains currently investable.
- This is an academic reconstruction of a supplied workbook, not a live portfolio recommendation.

## Reproduce
1. Create a Python environment and install `requirements.txt`.
2. Obtain permission to use the original monthly return data and save a CSV matching `data/monthly_returns_template.csv` as `data/monthly_returns.csv`.
3. Run `python src/analyze_portfolio.py`.
4. Outputs and figures will be regenerated in `outputs/` and `figures/`.

The raw input file is excluded from this repository. Do not upload the original workbook or market data until source and redistribution rights are confirmed.

## Repository structure
- `data/`: input schema template only; add licensed data locally.
- `src/`: reproducible analysis script.
- `outputs/`: summary statistics, weights, correlation matrix and frontier data generated from the supplied workbook.
- `figures/`: visualizations generated from the supplied workbook.
- `docs/`: research brief and website-ready case study.
