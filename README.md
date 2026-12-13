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

Shares: Nvidia, JP Morgan, Caterpillar and Amazon

Weights: equal weight (0.25 each)

Benchmark: S&P 500

Period: 01/01/2021 to Today

## Results

![Chart](portfolio_chart.png)

What I found:

- **Strong risk-adjusted outperformance:** The portfolio returned 27.5% a year against 11.5% for the S&P 500. Its Sharpe ratio was 0.88, almost double the benchmark's 0.45. An investment of 100 grew to roughly 420, while the same amount in the index reached about 190.
- **Higher market risk, driven mainly by NVDA:** The portfolio's beta was 1.41 and its maximum drawdown was -38.9%, compared with -25.4% for the benchmark. Most of the worst fall came in the 2022 sell-off. NVDA added the most return (47.0% a year) and the most risk (beta 2.21, drawdown -66.3%). AMZN gave the weakest risk-adjusted return, with a Sharpe ratio of 0.12.
- **Diversification reduced risk:** Pairwise correlations between the four stocks were moderate, between 0.27 and 0.51. As a result, portfolio volatility (26.6%) was lower than that of AMZN, CAT or NVDA on its own, and the portfolio's drawdown was much smaller than any of those three (-52% to -66%).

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


