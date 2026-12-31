# Week 2 — Financial Features and Technical Indicators

## 1. Objective

Week 2 extends the Week 1 SPY and QQQ price analysis by turning adjusted closing prices into reusable daily features. The goals are to validate and align the input data, implement common rolling indicators in a shared module, and visualize a sample of the resulting features.

The analysis calculates daily simple returns, 20- and 50-day simple moving averages (SMA), a 20-day exponential moving average (EMA), a 14-day Wilder relative strength index (RSI), and 20-day annualized rolling volatility.

## 2. Data and Methodology

### 2.1 Data Source and Period

Daily market data are retrieved with `yfinance` for SPY and QQQ. The script requests observations from January 1, 2020, through January 1, 2026; the end date is exclusive in the data request. Prices use `auto_adjust=True`, so the `Close` values are adjusted for distributions and splits.

The resulting aligned dataset contains 1,508 trading-day observations, from January 2, 2020, through December 31, 2025. The same valid dates are used for both tickers.

### 2.2 Data Validation

The shared `validate_prices` function checks that the price table is non-empty, has a date-time index with unique ascending dates, has unique ticker columns, and contains no infinite or non-positive prices. Rows with a missing price for either ticker are dropped so that comparisons use common observations.

### 2.3 Feature Definitions

Daily simple returns are calculated for each ticker as:

$$
R_t = \frac{P_t}{P_{t-1}} - 1
$$

where $P_t$ is the adjusted closing price on day $t$.

The simple moving average over a window of $n$ trading days is:

$$
\operatorname{SMA}_{n,t} = \frac{1}{n}\sum_{i=0}^{n-1} P_{t-i}
$$

The implementation requires a complete window before returning an SMA value. The EMA uses a span of 20, is seeded at the first price, and likewise waits for 20 observations before displaying a value.

The 14-day RSI uses Wilder smoothing, initialized with the simple average of the first 14 gains and losses and recursively updated thereafter. RSI is bounded between 0 and 100; the chart marks 30 and 70 as reference levels.

Rolling volatility is the sample standard deviation of the most recent 20 daily simple returns, annualized using 252 trading days:

$$
\sigma_{20,t} =
\operatorname{SD}(R_{t-19}, \ldots, R_t)\sqrt{252}
$$

## 3. Results

### 3.1 Latest Indicator Readings

The table summarizes the generated features on the final available date, December 31, 2025. Prices and moving averages are in adjusted-price units; volatility is annualized.

| Ticker | Adjusted Close | SMA 20 | SMA 50 | EMA 20 | RSI 14 | 20-day Volatility |
|---|---:|---:|---:|---:|---:|---:|
| SPY | 674.44 | 675.17 | 669.40 | 674.59 | 51.53 | 8.93% |
| QQQ | 611.16 | 615.34 | 612.53 | 613.88 | 48.26 | 13.23% |

On this date, both RSI readings are between the chart's 30 and 70 reference levels. SPY's close is slightly below its 20-day SMA and EMA but above its 50-day SMA. QQQ's close is below all three displayed moving averages. These are point-in-time descriptions of the generated features, not trading recommendations or evidence of future direction.

### 3.2 SPY Indicator Chart

![SPY adjusted close, moving averages, RSI, and rolling volatility](week02_indicators.png)

**Figure 1.** SPY adjusted closing price with 20-day SMA, 50-day SMA, and 20-day EMA (top); 14-day Wilder RSI with 30 and 70 reference levels (middle); and 20-day annualized rolling volatility (bottom).

The chart illustrates how the moving averages smooth price changes over different windows, while RSI and rolling volatility describe separate aspects of recent price behavior. The chart is limited to SPY; the CSV output contains features for both SPY and QQQ.

### 3.3 Feature Availability

The initial values in the feature columns are intentionally missing during each indicator's warm-up period:

| Feature | Initial missing observations per ticker | Reason |
|---|---:|---|
| Daily return | 1 | No preceding price is available for the first observation |
| SMA 20 | 19 | A complete 20-price window is required |
| SMA 50 | 49 | A complete 50-price window is required |
| EMA 20 | 19 | The implementation waits for 20 observations |
| RSI 14 | 14 | The initial 14 price changes are needed for the Wilder seed |
| 20-day volatility | 20 | A complete 20-return window is needed; the first return is missing |

These expected warm-up values are preserved as missing values rather than filled with artificial data.

## 4. Implementation and Outputs

Reusable data validation and indicator calculations are implemented in `src/quantlab/indicators.py`. The Week 2 analysis script calls those functions to build a feature table for each ticker and writes:

- `week02_features.csv` — daily prices and calculated features for SPY and QQQ.
- `week02_indicators.png` — the three-panel SPY indicator chart shown above.

The analysis also prints the latest feature rows and missing-value counts, making the generated results easier to inspect.

## 5. Limitations

1. **Descriptive indicators only.** Moving averages, RSI, and volatility summarize historical prices; this analysis does not define or backtest a trading strategy.
2. **Single visualization.** The chart shows SPY only, although the CSV includes both ETFs.
3. **Historical data and revisions.** Results depend on the data returned by Yahoo Finance and may change if the provider revises its history.
4. **No execution assumptions.** The analysis does not model transaction costs, slippage, taxes, liquidity, or tradable execution prices.
5. **Warm-up observations.** Early rows lack some features by design because each rolling calculation requires sufficient prior data.

## 6. Conclusion

Week 2 builds on the Week 1 data workflow by adding input validation and reusable feature calculations for SPY and QQQ. The generated dataset covers 1,508 common trading dates from 2020 through 2025 and includes daily returns, moving averages, RSI, and annualized rolling volatility.

On December 31, 2025, the 20-day annualized volatility was 8.93% for SPY and 13.23% for QQQ; the corresponding RSI readings were 51.53 and 48.26. These readings describe the selected date and should not be interpreted as forecasts. The feature table and chart establish reusable building blocks for later strategy research and evaluation.

## 7. Next Steps

The next stage can use these features to define explicit strategy rules, then evaluate them with transparent assumptions, transaction costs, and out-of-sample testing. Any resulting strategy should be compared with appropriate benchmarks and assessed using both return and risk metrics.

---

**Project:** QuantLab  
**Module:** Week 2 — Financial Features and Technical Indicators  
**Implementation:** Python, pandas, NumPy, Matplotlib, and `yfinance`  
**Data Source:** Yahoo Finance via `yfinance`  
**Purpose:** Educational and research use only; not financial advice.