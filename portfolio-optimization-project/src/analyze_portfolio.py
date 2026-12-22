from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "monthly_returns.csv"
OUT = ROOT / "outputs"
FIG = ROOT / "figures"
RF = 0.03

def main():
    if not DATA.exists():
        raise FileNotFoundError("Add licensed monthly data at data/monthly_returns.csv using monthly_returns_template.csv.")
    df = pd.read_csv(DATA, parse_dates=["Date"]).set_index("Date").sort_index()
    assets = list(df.columns)
    if len(assets) != 5 or df.isna().any().any():
        raise ValueError("Expected five asset return columns and no missing values.")
    mu = df.mean().to_numpy() * 12
    cov = df.cov().to_numpy() * 12
    n = len(assets)
    w0 = np.repeat(1/n, n)
    constraints = [{"type": "eq", "fun": lambda w: np.sum(w)-1}]
    bounds = [(0, 1)] * n
    stats = lambda w: (float(w @ mu), float(np.sqrt(w @ cov @ w)))
    gmvp = minimize(lambda w: w @ cov @ w, w0, method="SLSQP", bounds=bounds, constraints=constraints)
    maxsh = minimize(lambda w: -((stats(w)[0]-RF)/stats(w)[1]), w0, method="SLSQP", bounds=bounds, constraints=constraints)
    if not gmvp.success or not maxsh.success:
        raise RuntimeError("Optimization did not converge.")
    rows, weight_rows = [], []
    for label, w in [("Equal Weight", w0), ("Global Minimum Variance", gmvp.x), ("Maximum Sharpe (rf=3%)", maxsh.x)]:
        ret, vol = stats(w)
        rows.append({"Portfolio": label, "Expected annual return": ret, "Annual volatility": vol, "Sharpe ratio": (ret-RF)/vol})
        weight_rows.append({"Portfolio": label, **dict(zip(assets, w))})
    OUT.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT/"portfolio_comparison.csv", index=False)
    pd.DataFrame(weight_rows).to_csv(OUT/"portfolio_weights.csv", index=False)
    pd.DataFrame({"Asset": assets, "Annualized arithmetic mean return": mu,
                  "Annualized volatility": np.sqrt(np.diag(cov))}).to_csv(OUT/"asset_summary_statistics.csv", index=False)
    corr = df.corr()
    corr.to_csv(OUT/"correlation_matrix.csv")
    # Allocation chart
    alloc = pd.DataFrame({"Equal weight": w0, "GMVP": gmvp.x, "Maximum Sharpe": maxsh.x}, index=assets)
    ax = alloc.plot(kind="bar", figsize=(8, 5), width=0.8)
    ax.set_ylabel("Portfolio weight")
    ax.set_title("Optimized portfolio allocations")
    ax.grid(axis="y", alpha=.25)
    plt.tight_layout(); plt.savefig(FIG/"portfolio_weights.png", dpi=180); plt.close()
    # Correlation heatmap
    plt.figure(figsize=(7, 5))
    im = plt.imshow(corr.values, vmin=-1, vmax=1)
    plt.xticks(range(len(assets)), assets, rotation=35, ha="right")
    plt.yticks(range(len(assets)), assets)
    plt.title("Monthly return correlation matrix")
    plt.colorbar(im, label="Correlation")
    plt.tight_layout(); plt.savefig(FIG/"correlation_heatmap.png", dpi=180); plt.close()
    targets = np.linspace(mu.min(), mu.max(), 80)
    frontier = []
    for target in targets:
        res = minimize(lambda w: w@cov@w, w0, method="SLSQP", bounds=bounds,
                       constraints=constraints+[{"type":"eq","fun":lambda w,t=target: w@mu-t}])
        if res.success:
            frontier.append({"Target annual return": target, "Annual volatility": np.sqrt(res.x@cov@res.x)})
    pd.DataFrame(frontier).to_csv(OUT/"efficient_frontier.csv", index=False)
    f = pd.DataFrame(frontier)
    plt.figure(figsize=(8,5)); plt.plot(f["Annual volatility"]*100, f["Target annual return"]*100)
    for label, w in [("Equal weight", w0), ("GMVP", gmvp.x), ("Maximum Sharpe", maxsh.x)]:
        ret, vol = stats(w); plt.scatter(vol*100, ret*100, label=label)
    plt.xlabel("Annualized volatility (%)"); plt.ylabel("Expected annual return (%)")
    plt.title("Long-only mean–variance efficient frontier"); plt.legend(); plt.grid(alpha=.25); plt.tight_layout()
    plt.savefig(FIG/"efficient_frontier.png", dpi=180); plt.close()

if __name__ == "__main__":
    main()
