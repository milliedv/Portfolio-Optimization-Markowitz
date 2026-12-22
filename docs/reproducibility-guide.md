# Reproducibility Guide

## 1. Environment

Use Python 3.10 or later. From the repository root, create and activate a virtual environment, then install the packages:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Prepare the input

The public repository does not contain the original raw observations because the original data vendor and redistribution licence were not documented. Obtain appropriately licensed monthly return data and save it as `data/monthly_returns.csv`. The file must have a `Date` column and five decimal-return columns named `ABBV-US`, `EMN-US`, `HBI-US`, `INTU-US` and `SIVB-US`. See `data/monthly_returns_template.csv` for the required structure.

## 3. Run the analysis

```bash
python src/analyze_portfolio.py
```

The script validates the input, estimates annualized arithmetic mean returns and sample covariance, solves the long-only GMVP and Maximum Sharpe optimization problems, and includes an equal-weight benchmark.

## 4. Generated artifacts

- `outputs/portfolio_comparison.csv` — annualized return, volatility and Sharpe ratio for the three portfolios.
- `outputs/portfolio_weights.csv` — asset weights for each portfolio.
- `outputs/asset_summary_statistics.csv` — annualized asset-level mean returns and volatility.
- `outputs/correlation_matrix.csv` — monthly return correlation matrix.
- `outputs/efficient_frontier.csv` — long-only efficient frontier coordinates and weights.
- `figures/` — efficient frontier, allocation and correlation visualizations.

## 5. Model specification

All portfolios are fully invested and long-only: weights sum to one and each weight lies between zero and one. The annualization factor is 12, and the annual risk-free rate used for the Sharpe ratio is assumed to be 3%. These assumptions should be kept consistent when reproducing the published result files.
