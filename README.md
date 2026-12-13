## Portfolio Analysis

A Python script I wrote to look at how a small portfolio of shares performs compared with the S&P 500. I'm studying Economics with International Finance and Banking at Nottingham Trent, and I wanted to try out some of the ideas from my course on real data.

## What it does

- Downloads share prices from Yahoo Finance
- Works out daily returns for each share and for the portfolio
- Compares the portfolio with the S&P 500, or a benchmark of your choice
- Calculates return, volatility, Sharpe ratio, maximum drawdown and beta
- Shows how closely the shares move together (correlation)
- Saves a chart and a summary table

## The portfolio

Shares: [your tickers]
Weights: [equal weight, or your weights]
Benchmark: S&P 500
Period: [start date] to [end date]

## Results

![Chart](portfolio_chart.png)

What I found:

- [e.g. The portfolio returned X% a year compared with Y% for the S&P 500]
- [e.g. NVDA was the most volatile share, and had the biggest fall from its peak]
- [e.g. NVDA and MSFT moved together the most]

The full numbers are in `portfolio_summary.csv`.

## How to run it

Install the libraries:

```
pip install yfinance pandas numpy matplotlib
```

Change the tickers and dates at the top of `portfolio_analysis.py`, then run:

```
python portfolio_analysis.py
```

It saves `portfolio_chart.png` and `portfolio_summary.csv` in the same folder.

## Limitations

- It only uses past data, so it says nothing certain about the future
- It assumes the portfolio is rebalanced every day
- It ignores trading costs and tax
- I used one fixed risk-free rate for the whole period
- It's a small number of shares, so it's only a rough picture

## Next steps

- Try monthly rebalancing
- Compare different weightings

This is a university project for learning, not investment advice.
