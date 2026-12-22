"""Long-only Markowitz portfolio optimization for the five-asset case study."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "monthly_returns.csv"
OUT = ROOT / "outputs"
FIG = ROOT / "figures"
RISK_FREE_RATE = 0.03
PERIODS_PER_YEAR = 12
N_FRONTIER_POINTS = 100


def portfolio_stats(weights, mean_returns, covariance):
    ret = float(weights @ mean_returns)
    vol = float(np.sqrt(weights @ covariance @ weights))
    return ret, vol, (ret - RISK_FREE_RATE) / vol


def optimize_portfolios(mean_returns, covariance):
    n = len(mean_returns)
    initial = np.repeat(1.0 / n, n)
    constraints = [{"type": "eq", "fun": lambda w: np.sum(w) - 1.0}]
    bounds = [(0.0, 1.0)] * n
    options = {"maxiter": 5000, "ftol": 1e-13}
    gmvp = minimize(
        lambda w: float(w @ covariance @ w), initial,
        method="SLSQP", bounds=bounds, constraints=constraints, options=options,
    )
    tangency = minimize(
        lambda w: -portfolio_stats(w, mean_returns, covariance)[2], initial,
        method="SLSQP", bounds=bounds, constraints=constraints, options=options,
    )
    if not gmvp.success:
        raise RuntimeError(f"GMVP optimization failed: {gmvp.message}")
    if not tangency.success:
        raise RuntimeError(f"Maximum-Sharpe optimization failed: {tangency.message}")
    gmvp_w, tangency_w = gmvp.x.copy(), tangency.x.copy()
    gmvp_w[np.abs(gmvp_w) < 1e-8] = 0.0
    tangency_w[np.abs(tangency_w) < 1e-8] = 0.0
    gmvp_w /= gmvp_w.sum()
    tangency_w /= tangency_w.sum()
    return gmvp_w, tangency_w


def build_frontier(mean_returns, covariance, minimum_return):
    n = len(mean_returns)
    initial = np.repeat(1.0 / n, n)
    bounds = [(0.0, 1.0)] * n
    budget = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
    highest_return = float(np.max(mean_returns))
    rows = []
    for target in np.linspace(minimum_return, highest_return, N_FRONTIER_POINTS):
        constraints = [budget, {"type": "eq", "fun": lambda w, t=target: float(w @ mean_returns - t)}]
        result = minimize(
            lambda w: float(w @ covariance @ w), initial, method="SLSQP",
            bounds=bounds, constraints=constraints,
            options={"maxiter": 5000, "ftol": 1e-12},
        )
        if result.success:
            ret, vol, _ = portfolio_stats(result.x, mean_returns, covariance)
            rows.append({"Expected annual return": ret, "Annual volatility": vol,
                         **{f"Weight_{i+1}": x for i, x in enumerate(result.x)}})
    if len(rows) < 2:
        raise RuntimeError("Efficient frontier could not be generated reliably.")
    return pd.DataFrame(rows)


def main():
    if not DATA.exists():
        raise FileNotFoundError(
            "Input data is not bundled. Add licensed monthly returns to data/monthly_returns.csv "
            "using data/monthly_returns_template.csv."
        )
    df = pd.read_csv(DATA, parse_dates=["Date"]).set_index("Date").sort_index()
    if df.empty or df.shape[1] != 5 or df.isna().any().any():
        raise ValueError("Expected five complete monthly-return series.")
    values = df.to_numpy(dtype=float)
    if not np.isfinite(values).all() or (values <= -1).any():
        raise ValueError("Returns must be finite decimal returns greater than -100%.")

    assets = list(df.columns)
    mean_returns = df.mean().to_numpy() * PERIODS_PER_YEAR
    covariance = df.cov().to_numpy() * PERIODS_PER_YEAR
    gmvp_w, max_sharpe_w = optimize_portfolios(mean_returns, covariance)
    equal_w = np.repeat(1 / len(assets), len(assets))

    portfolios = [
        ("Global Minimum Variance", gmvp_w),
        ("Maximum Sharpe", max_sharpe_w),
        ("Equal-weight Benchmark", equal_w),
    ]
    comparison, allocations = [], []
    for name, weights in portfolios:
        ret, vol, sharpe = portfolio_stats(weights, mean_returns, covariance)
        comparison.append({"Portfolio": name, "Expected annual return": ret,
                           "Annual volatility": vol, "Sharpe ratio": sharpe})
        allocations.append({"Portfolio": name, **dict(zip(assets, weights))})

    frontier = build_frontier(mean_returns, covariance,
                              portfolio_stats(gmvp_w, mean_returns, covariance)[0])
    OUT.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    pd.DataFrame(comparison).to_csv(OUT / "portfolio_comparison.csv", index=False)
    pd.DataFrame(allocations).to_csv(OUT / "portfolio_weights.csv", index=False)
    pd.DataFrame({"Asset": assets,
                  "Annualized arithmetic mean return": mean_returns,
                  "Annualized volatility": np.sqrt(np.diag(covariance))}).to_csv(
                      OUT / "asset_summary_statistics.csv", index=False)
    df.corr().to_csv(OUT / "correlation_matrix.csv")
    frontier.to_csv(OUT / "efficient_frontier.csv", index=False)

    plt.figure(figsize=(8.5, 5.5))
    plt.plot(frontier["Annual volatility"] * 100,
             frontier["Expected annual return"] * 100,
             label="Long-only efficient frontier")
    for name, weights in portfolios:
        ret, vol, _ = portfolio_stats(weights, mean_returns, covariance)
        plt.scatter(vol * 100, ret * 100, s=60, label=name)
    plt.xlabel("Annualized volatility (%)")
    plt.ylabel("Expected annual return (%)")
    plt.title("Long-only Markowitz efficient frontier")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(FIG / "efficient_frontier.png", dpi=180)
    plt.close()

    weights_df = pd.DataFrame(allocations).set_index("Portfolio")[assets].T
    ax = weights_df.plot(kind="bar", figsize=(9, 5.5), width=0.78)
    ax.set_ylabel("Portfolio weight")
    ax.set_title("Long-only portfolio allocations")
    ax.set_ylim(0, 1)
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(FIG / "portfolio_weights.png", dpi=180)
    plt.close()

    corr = df.corr()
    plt.figure(figsize=(7, 5.5))
    im = plt.imshow(corr.values, vmin=-1, vmax=1)
    plt.xticks(range(len(assets)), assets, rotation=35, ha="right")
    plt.yticks(range(len(assets)), assets)
    plt.title("Monthly return correlation matrix")
    plt.colorbar(im, label="Correlation")
    plt.tight_layout()
    plt.savefig(FIG / "correlation_heatmap.png", dpi=180)
    plt.close()


if __name__ == "__main__":
    main()
