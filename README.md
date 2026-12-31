# QuantLab

An end-to-end quantitative trading research project.

## Objectives

- Learn quantitative trading fundamentals
- Analyze historical ETF prices
- Develop and backtest trading strategies
- Evaluate risk and performance
- Explore machine learning models

## Week 1

- SPY and QQQ historical data analysis
- Simple and log returns
- Annualized volatility
- Normalized price visualization

## Week 2

- Validate and align adjusted SPY and QQQ price data
- Calculate daily returns, 20- and 50-day SMAs, 20-day EMA, 14-day Wilder RSI, and 20-day annualized rolling volatility
- Save the feature table to `reports/week02_features.csv`
- Generate a SPY indicator chart at `reports/week02_indicators.png`
- Run the analysis from the repository root with `python -m src.quantlab.week2_analysis`

## Week 3

- Analyze SPY and QQQ daily return distributions, correlation, and autocorrelation
- Run Augmented Dickey-Fuller tests on log prices and log returns, plus illustrative mean-return t-tests
- Save descriptive statistics, correlation, autocorrelation, and ADF results under `reports/`
- Generate the four-panel statistical visualization at `reports/week03_statistics.png`
- Run the analysis from the repository root with `python -m src.quantlab.week3_analysis`

## Disclaimer

Educational and research purposes only.
Not financial advice.