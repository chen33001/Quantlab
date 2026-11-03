# Week 1 — Exploratory Analysis of SPY and QQQ

## 1. Objective

The objective of this study is to establish a basic quantitative research workflow using historical financial market data and Python.

Two widely traded exchange-traded funds (ETFs), SPY and QQQ, are selected to investigate their historical performance and risk characteristics.

The analysis focuses on:

- Retrieving and processing historical ETF price data.
- Calculating daily simple returns and logarithmic returns.
- Measuring cumulative returns and annualized volatility.
- Visualizing normalized historical price movements.
- Comparing the risk and return characteristics of SPY and QQQ.

This study serves as the foundation for developing and evaluating systematic trading strategies in subsequent stages of the QuantLab project.

## 2. Data and Methodology

### 2.1 Data Sources

Historical daily market data are retrieved using the Python `yfinance` library.

The following ETFs are analyzed:

| Ticker | ETF | Benchmark |
|---|---|---|
| SPY | SPDR S&P 500 ETF Trust | S&P 500 Index |
| QQQ | Invesco QQQ Trust | Nasdaq-100 Index |

The intended analysis period is January 1, 2020, through December 31, 2025, subject to confirmation against the Python configuration.

Dividend- and split-adjusted daily closing prices are used to approximate historical total returns.

Observations with missing prices are removed to maintain a consistent comparison between the two ETFs.


### 2.2 Simple Returns

Daily simple returns are calculated as:

$$
R_t = \frac{P_t}{P_{t-1}} - 1
$$

where:

- $P_t$ is the adjusted closing price at time $t$.
- $P_{t-1}$ is the adjusted closing price on the preceding trading day.

### 2.3 Logarithmic Returns

Daily logarithmic returns are calculated as:

$$
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
$$

Logarithmic returns are useful in financial time-series
analysis because they are additive across consecutive periods.

### 2.4 Cumulative Returns

Cumulative returns are calculated using:

$$
R_{\mathrm{cum}} = \prod_{t=1}^{T}(1+R_t)-1
$$

This calculation accounts for the compounding effect
of daily returns.

### 2.5 Annualized Volatility

Daily return volatility is estimated using the sample
standard deviation of daily simple returns.

Annualized volatility is approximated as:

$$
\sigma_{\mathrm{annual}} =
\sigma_{\mathrm{daily}}\sqrt{252}
$$

where 252 represents the approximate number of
trading days in a year.

### 2.6 Price Normalization

To compare historical price movements across ETFs
with different nominal prices, adjusted closing prices
are normalized to a starting value of 100:

$$
P_t^{\mathrm{norm}} = \frac{P_t}{P_0}\times100
$$

This allows both ETFs to be compared using
a common initial value.


## 3. Results

### 3.1 Performance Comparison

The calculated cumulative returns and annualized volatilities are summarized below.

| Metric | SPY | QQQ |
|---|---:|---:|
| Cumulative Return | 129.06% | 194.52% |
| Annualized Volatility | 20.75% | 25.31% |

*Values are rounded from the QuantLab Week 1 metrics output.*

### 3.2 Historical Price Performance

![Normalized historical prices of SPY and QQQ](week01_prices.png)

**Figure 1.** Historical adjusted closing prices of SPY and QQQ, normalized to an initial value of 100.

Both ETFs generated positive cumulative returns over the analyzed period.

QQQ achieved a higher cumulative return than SPY, indicating stronger historical growth over the selected observation window.

However, QQQ also exhibited greater annualized volatility.

### 3.3 Risk and Return Characteristics

The results demonstrate a trade-off between realized historical returns and volatility.

QQQ achieved a cumulative return approximately 65.46 percentage points higher than SPY.

At the same time, QQQ's annualized volatility was approximately 4.56 percentage points higher.

This indicates that the stronger historical performance of QQQ was accompanied by greater daily return variability.

## 4. Discussion

### 4.1 Why Did QQQ Outperform SPY?

QQQ tracks the Nasdaq-100 Index, which has substantial exposure to large growth-oriented and technology-related companies.

SPY tracks the S&P 500 Index, offering broader exposure across major sectors of the US equity market.

Differences in index composition, sector weights, and market conditions may explain part of the observed performance gap.

However, this descriptive analysis does not establish a causal explanation for QQQ's outperformance.

A more comprehensive investigation would require sector-level attribution and analysis of changing market conditions.

### 4.2 Does a Higher Return Imply a Better Investment?

Not necessarily.

Although QQQ achieved higher cumulative returns, it also exhibited higher annualized volatility.

Cumulative returns alone are insufficient to determine whether an investment or trading strategy is superior.

Additional risk-adjusted performance metrics should be considered, including:

- Sharpe Ratio
- Sortino Ratio
- Maximum Drawdown
- Compound Annual Growth Rate (CAGR)
- Calmar Ratio

These metrics will be introduced in subsequent stages of the QuantLab project.

### 4.3 Sensitivity to the Observation Period

Historical performance comparisons depend on the selected start and end dates.

For example, a study covering a strong technology-sector expansion may favor QQQ, while a different market environment could produce a different result.

Consequently, the findings should not be generalized to all historical periods or used as a guarantee of future performance.

Future experiments should compare multiple market environments and incorporate out-of-sample evaluation.

## 5. Limitations

Several limitations should be considered when interpreting the findings.

**1. Historical Data**

The analysis relies exclusively on historical market observations. Past performance does not guarantee future results.

**2. Limited Asset Universe**

Only two ETFs are analyzed, restricting the generalizability of the conclusions.

**3. Price Adjustment**

Dividend- and split-adjusted prices are useful for approximating historical investment returns but do not represent directly executable market prices.

**4. Transaction Costs**

Trading commissions, bid-ask spreads, slippage, and taxes are not included.

**5. Limited Risk Metrics**

The current analysis focuses on cumulative returns and volatility without evaluating downside risk, drawdowns, or risk-adjusted returns.

**6. Data Source and Reproducibility**

Historical data retrieved through third-party services may be revised or corrected. Data retrieval dates, package versions, and preprocessing decisions should be recorded to improve reproducibility.

## 6. Conclusion

This study established the initial financial data analysis workflow for the QuantLab project.

Using Python, historical adjusted closing prices of SPY and QQQ were retrieved, processed, and evaluated using basic financial performance metrics.

The results showed that QQQ achieved higher cumulative returns than SPY during the selected period, but also exhibited greater annualized volatility.

These findings illustrate why investment performance should be evaluated using both return and risk measures.

The study also provides a foundation for implementing systematic trading strategies, backtesting engines, and more advanced risk-adjusted performance analyses.

## 7. Next Steps

In Week 2, the QuantLab project will extend this analysis by introducing:

1. Financial time-series preprocessing and data validation.
2. Rolling statistics and moving averages.
3. Technical indicators, including SMA, EMA, and RSI.
4. Return distributions, correlations, and exploratory analysis.
5. Reusable Python modules for financial feature engineering.

These developments will support the implementation of the first systematic trading strategy in Week 4.

---

**Project:** QuantLab  
**Module:** Week 1 — Financial Market Fundamentals  
**Implementation:** Python 3.11, Conda, VS Code  
**Data Source:** Yahoo Finance via `yfinance`  
**Purpose:** Educational and research use only; not financial advice.