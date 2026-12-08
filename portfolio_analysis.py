
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------------ SETTINGS

TICKERS = ["NVDA", "JPM", "CAT", "AMZN"] #London listed end in .L 
WEIGHTS = None           # None = equal weight, or e.g. [0.4, 0.2, 0.2, 0.2]
BENCHMARK = "^GSPC"       # S&P 500 index (For FTSE 100 use "^FTSE" and for Nasdaq use "^IXIC")
START = "2021-01-01"
END = None                # None = today
RISK_FREE_RATE = 0.04     # annual, e.g. 4%. Update to a current UK rate.
TRADING_DAYS = 252
# ---------------------------------------------------------------------------


def load_prices(tickers, start, end):
    """Download adjusted closing prices. Returns a DataFrame, one column per ticker."""
    import yfinance as yf
    data = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
    prices = data["Close"]
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
    return prices.dropna(how="all").ffill().dropna()


def annualised_return(daily_returns):
    """Geometric (compound) annualised return."""
    growth = (1 + daily_returns).prod()
    years = len(daily_returns) / TRADING_DAYS
    return growth ** (1 / years) - 1


def annualised_volatility(daily_returns):
    return daily_returns.std() * np.sqrt(TRADING_DAYS)


def sharpe_ratio(daily_returns, risk_free=RISK_FREE_RATE):
    """Return earned per unit of risk, above the risk-free rate."""
    return (annualised_return(daily_returns) - risk_free) / annualised_volatility(daily_returns)


def max_drawdown(daily_returns):
    """Largest peak-to-trough fall in cumulative value (a negative number)."""
    cumulative = (1 + daily_returns).cumprod()
    running_peak = cumulative.cummax()
    return (cumulative / running_peak - 1).min()


def beta(portfolio_returns, benchmark_returns):
    """Sensitivity of the portfolio to the benchmark: cov(p, m) / var(m)."""
    cov = np.cov(portfolio_returns, benchmark_returns)[0, 1]
    return cov / benchmark_returns.var()


def summarise(name, returns, benchmark_returns=None):
    row = {
        "Annualised return": annualised_return(returns),
        "Annualised volatility": annualised_volatility(returns),
        "Sharpe ratio": sharpe_ratio(returns),
        "Max drawdown": max_drawdown(returns),
    }
    if benchmark_returns is not None:
        row["Beta vs benchmark"] = beta(returns, benchmark_returns)
    return pd.Series(row, name=name)


def main(prices=None, bench_prices=None):
    if prices is None:
        prices = load_prices(TICKERS, START, END)
        bench_prices = load_prices([BENCHMARK], START, END).iloc[:, 0]

    # Align dates so portfolio and benchmark cover the same days
    common = prices.index.intersection(bench_prices.index)
    prices, bench_prices = prices.loc[common], bench_prices.loc[common]

    returns = prices.pct_change().dropna()
    bench_returns = bench_prices.pct_change().dropna()

    n = returns.shape[1]
    weights = np.array(WEIGHTS) if WEIGHTS else np.repeat(1 / n, n)
    assert abs(weights.sum() - 1) < 1e-9, "Weights must sum to 1"

    # Daily rebalanced portfolio (simple assumption; note it in your write-up)
    port_returns = returns.dot(weights)

    # ---- Statistics table
    table = pd.concat(
        [summarise(c, returns[c], bench_returns) for c in returns.columns]
        + [summarise("PORTFOLIO", port_returns, bench_returns),
           summarise("BENCHMARK", bench_returns)],
        axis=1,
    ).T
    pd.options.display.float_format = "{:.3f}".format
    print("\nRisk and return summary\n", table)

    print("\nCorrelation matrix (diversification check)\n", returns.corr())

    # ---- Charts
    cum_port = (1 + port_returns).cumprod() * 100
    cum_bench = (1 + bench_returns).cumprod() * 100

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].plot(cum_port, label="Portfolio")
    axes[0].plot(cum_bench, label=f"Benchmark ({BENCHMARK})")
    axes[0].set_title("Growth of 100 invested")
    axes[0].set_ylabel("Value")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    drawdown = cum_port / cum_port.cummax() - 1
    axes[1].fill_between(drawdown.index, drawdown, color="tab:red", alpha=0.4)
    axes[1].set_title("Portfolio drawdown")
    axes[1].set_ylabel("Fall from peak")
    axes[1].grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("portfolio_chart.png", dpi=150)
    table.to_csv("portfolio_summary.csv")
    print("\nSaved portfolio_chart.png and portfolio_summary.csv")


if __name__ == "__main__":
    main()
