# Portfolio Optimization — Long-only Markowitz Analysis

**Academic project | FINS2624 iLab | Quantitative Finance**

## Overview

This project applies the Markowitz mean–variance framework to five assets using 60 monthly return observations from January 2014 to December 2018. It constructs a long-only efficient frontier and compares three fully invested portfolios: the Global Minimum Variance Portfolio (GMVP), the Maximum Sharpe Portfolio and an equal-weight benchmark.

## Research design

- **Investment universe:** ABBV-US, EMN-US, HBI-US, INTU-US and SIVB-US.
- **Sample:** 60 monthly observations, January 2014–December 2018.
- **Constraint:** portfolio weights sum to 100%; each asset weight is between 0% and 100%.
- **Risk-free rate:** assumed annual rate of 3% for Sharpe-ratio calculation.

## Main findings

| Portfolio | Expected annual return | Annual volatility | Sharpe ratio |
|---|---:|---:|---:|
| Global Minimum Variance | 12.52% | 14.57% | 0.653 |
| Maximum Sharpe | 21.19% | 17.16% | 1.060 |
| Equal-weight benchmark | 11.92% | 16.74% | 0.533 |

The long-only GMVP has the lowest estimated volatility among the three portfolios. The Maximum Sharpe Portfolio has the highest estimated Sharpe ratio and expected return in this historical sample. The equal-weight benchmark provides a simple reference allocation.

## Portfolio weights

| Asset | GMVP | Maximum Sharpe | Equal weight |
|---|---:|---:|---:|
| ABBV-US | 10.90% | 18.61% | 20.00% |
| EMN-US | 20.74% | 0.00% | 20.00% |
| HBI-US | 21.66% | 0.00% | 20.00% |
| INTU-US | 46.70% | 81.39% | 20.00% |
| SIVB-US | 0.00% | 0.00% | 20.00% |

## Visualizations

### Long-only efficient frontier
![Long-only efficient frontier](figures/efficient_frontier.png)

### Portfolio allocations
![Portfolio allocations](figures/portfolio_weights.png)

### Monthly return correlations
![Correlation heatmap](figures/correlation_heatmap.png)

## Methodology

Monthly arithmetic mean returns and the sample covariance matrix are annualized by multiplying by 12. Portfolio expected return is `w'μ`, annualized volatility is `sqrt(w'Σw)`, and the Sharpe ratio is `(portfolio return − 3%) / portfolio volatility`.

The GMVP minimizes portfolio variance subject to full investment and long-only bounds. The Maximum Sharpe Portfolio maximizes the Sharpe ratio under the same constraints. The equal-weight benchmark assigns 20% to each asset. Optimization is performed using SciPy's Sequential Least Squares Programming (SLSQP) routine.

## Reproducibility and data provenance

The source workbook does not identify the original data vendor, download date, return-adjustment methodology or redistribution licence. Raw observations are therefore not included in this public repository. To reproduce the analysis, obtain appropriately licensed data and save it locally as `data/monthly_returns.csv` using `data/monthly_returns_template.csv`, then run:

```bash
pip install -r requirements.txt
python src/analyze_portfolio.py
```

The published result CSVs and figures were regenerated from the user-provided workbook. Confirm course publication rules and data licensing before publishing raw observations or assignment materials.

## Limitations

The analysis uses a relatively short five-year sample. Expected returns and covariances are estimated from the same historical period, and optimized weights may be sensitive to estimation error. The risk-free rate is an assumption rather than a verified historical series. Transaction costs, taxes, liquidity constraints and rebalancing are not modelled. Historical estimates are not forecasts or investment advice.

This project is an academic reconstruction of a FINS2624 iLab exercise and should not be interpreted as a professional investment-management mandate.
