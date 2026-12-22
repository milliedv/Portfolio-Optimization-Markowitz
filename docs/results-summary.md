# Results Summary — Long-only Markowitz Portfolio

All results use 60 monthly observations from January 2014 to December 2018. Monthly arithmetic mean returns and the sample covariance matrix are annualized by multiplying by 12. The assumed annual risk-free rate is 3%.

## Portfolio comparison

| Portfolio | Expected annual return | Annual volatility | Sharpe ratio |
|---|---:|---:|---:|
| Global Minimum Variance | 12.5177% | 14.5739% | 0.6531 |
| Maximum Sharpe | 21.1945% | 17.1594% | 1.0603 |
| Equal-weight benchmark | 11.9173% | 16.7368% | 0.5328 |

## Portfolio weights

| Asset | GMVP | Maximum Sharpe | Equal weight |
|---|---:|---:|---:|
| ABBV-US | 10.9013% | 18.6082% | 20.0000% |
| EMN-US | 20.7359% | 0.0000% | 20.0000% |
| HBI-US | 21.6604% | 0.0000% | 20.0000% |
| INTU-US | 46.7023% | 81.3918% | 20.0000% |
| SIVB-US | 0.0000% | 0.0000% | 20.0000% |

## Interpretation

The GMVP minimizes estimated portfolio variance and has the lowest annualized volatility among the three allocations. The Maximum Sharpe Portfolio has the highest estimated excess return per unit of volatility. Its allocation is concentrated in ABBV-US and INTU-US, with zero weights in EMN-US, HBI-US and SIVB-US under the sample estimates and constraints. The equal-weight benchmark has a lower Sharpe ratio than both optimized portfolios in this sample.

## Method and constraints

Each portfolio is fully invested, with weights constrained to [0, 1]. No short-selling or leverage is permitted. Expected return is `w'μ`, volatility is `sqrt(w'Σw)`, and Sharpe ratio is `(portfolio return − 0.03) / portfolio volatility`. The GMVP minimizes variance; the Maximum Sharpe Portfolio maximizes the Sharpe ratio.

## Limitations

- The sample contains only 60 monthly observations.
- Expected returns and covariance are estimated from the same historical sample.
- The 3% risk-free rate is an assumption, not a verified contemporaneous rate series.
- Transaction costs, taxes, liquidity constraints and rebalancing are not modelled.
- Optimized weights may be sensitive to estimation error and sample selection.
- Raw data is excluded because the original source and redistribution rights are undocumented.

The results are historical in-sample estimates and are not forecasts or investment advice.
